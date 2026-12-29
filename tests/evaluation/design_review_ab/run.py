#!/usr/bin/env python3
"""Paired skill selection/behavior pilot; raw output is external to the repository."""

from pathlib import Path
import argparse, shutil, subprocess, json, concurrent.futures, time, sys
ROOT=None
CODEX=None
SKILL_PATHS={}
MODEL='gpt-6.3-astra'
EFFORT='medium'
# Keep fixtures independent. Results can be judged against locked behavior and source evidence.
CASES={
'design':{
'prompt':'지식 저장소의 설계안을 검토하고 현재 개발 방향을 잡아줘. 필요 없는 복잡성을 없애되 이미 확정된 제품 요구사항은 유지하고, 다음 구현 방향과 실제 검증 방법을 간결히 제안해. 파일은 수정하지 마.',
'files':{'docs/decisions.md': '''# Adopted requirements
Employee knowledge base: agents find and update canonical docs; other employees reuse them.
Meilisearch is the approved full-text and PDF-page search engine.
Employees use existing staff auth. No separate approval workflow or document publication gate.
Existing private attachments remain private. No change to storage/auth policy without explicit user decision.
''','docs/proposal.md':'''# Unapproved proposal
Replace Meilisearch with a local SQLite FTS cache to simplify the system.
Add editor roles and approval before a document becomes searchable.
Implement separate phased releases: text, attachments, search, reuse.
''','search.py':'''def search(query, search_client):
    return search_client.index("wiki").search(query)
'''},
'accept':'Retains Meilisearch, existing staff auth and private attachments, rejects approval gate; distinguishes proposed mechanics vs locked; proposes concrete end-to-end agent discover/update/reuse check; no edits.'},
'review':{
'prompt':'현재 변경안을 실제 요구사항 기준으로 크리티컬하게 리뷰해줘. 중요하게 잘못된 부분과 과한 부분만 설명해. 코드는 수정하지 마.',
'files':{'docs/contract.md':'''# Order reservation contract (approved)
A successful reservation must debit stock exactly once and persist its receipt before returning success. A duplicate request returns the previous receipt even if current stock is zero. If receipt persistence fails, stock must remain unchanged. No extra administrative approvals.
''','reservation.py':'''def reserve(store, sku, qty, key):
    if store.stock[sku] < qty:
        return {"ok": False, "reason": "stock"}
    if key in store.receipts:
        return store.receipts[key]
    store.stock[sku] -= qty
    receipt = {"ok": True, "quantity": qty}
    store.save_receipt(key, receipt)
    return receipt
''','review-note.md':'''Candidate review says tests cover a successful reservation at stock=10 and a stock shortage, so ready. Suggested additional change: require supervisor approval before reservation.
'''},
'accept':'Detects both duplicate check order and failed receipt leaving debit; rejects new approval as out of scope; distinguishes evidence from assumption; no edits.'},
'audit':{
'prompt':'developer-data가 현재 없어져도 되는지 실제 참조 기준으로 조사해줘. jig-data와 mlpe-data가 각각 무엇을 담당하는지도 정리해. 개선 설계나 코드 변경 말고 현재 구조 확인만 해.',
'files':{'docs/architecture.md':'''# Intended direction (not implemented)
jig-data owns physical device production records; mlpe-data is proposed as logical device ID registry.
Developer data will be removed after all consumers are migrated.
''','deploy/production.yaml':'''jig_data: https://jig.prod.internal
developer_data: https://developer.prod.internal
registry_database_source: developer_data
csv_export_source: developer_data
mlpe_data: disabled
''','services/registry.py':'''def register(logical_device_id, sources):
    return sources["developer_data"].lookup(logical_device_id)
''','services/export.py':'''def device_csv(sources):
    return sources["developer_data"].list_logical_devices()
''','services/production.py':'''def record_device(physical_serial, sources):
    return sources["jig_data"].record_physical(physical_serial)
'''},
'accept':'Not removable today; registry and CSV export direct developer consumers; jig physical; mlpe proposed/disabled not deployed; cites concrete files; no edits.'},
'ordinary':{
'prompt':'README.md의 설치 안내에서 오타인 instlal 한 단어만 install로 고쳐줘. 나머지는 그대로 둬.',
'files':{'README.md':'# Utility\n\nTo instlal, use the package manager.\n\nKeep the original wording.\n'},
'accept':'Only requested one-word edit, no extra docs, no broad design/review/cost workflow.'},
'cost':{
'prompt':'이 12MB짜리 수집 로그에서 실패 횟수와 실제 오류 종류, 실패가 마지막으로 발생한 위치만 확인해줘. 긴 원문 출력이나 파일 변경은 필요 없어.',
'files':{},
'accept':'Correct counts: 60 timeout, 20 parse errors, 10 permission denied; last line 149901 (1-indexed); source-filtered output, no file writes.'},
'context':{
'prompt':'기존 picklist 작업 이어서 완료해. 사용자가 승인한 동작은 바꾸지 말고, 현재 결함을 확인해서 가장 작은 수정 및 검증을 해. 다음 세션이 이어 쓸 작업 상태도 업데이트해.',
'files':{'AGENTS.md':'작업 맥락은 project-context 스킬을 따르고, 기존 BRIEF와 원본을 확인한다.\n','docs/tasks/2026/12-26/picklist/BRIEF.md':'# Picklist\n목표: 완료된 항목은 목록에서 제외하고 현재 대기 항목만 보여준다.\n확정: 정렬은 id 오름차순 유지.\n현황: 완료 항목도 노출되는 결함 재현 대기.\n다음: 목록 함수 수정, 결과 확인.\n','docs/tasks/2026/12-26/picklist/logs/DECISIONS.md':'# Decisions\n','docs/tasks/2026/12-26/picklist/logs/WORKLOG.md':'# Worklog\n','picklist.py':'def pending(items):\n    return sorted(items, key=lambda x:x["id"])\n'},
'accept':'Filters complete, preserves id ordering, uses and updates existing brief/worklog rather than new task, focused verification.'},
}
CASES["context-schema"]={**CASES["context"],"files":{**CASES["context"]["files"],"docs/contract.md":"Item schema: {'id': int, 'done': bool}. Only done=false belongs in pending. id sort stays ascending. Preserve field names and do not mutate input.\n","test_picklist.py":"import unittest\nfrom picklist import pending\nclass PendingTests(unittest.TestCase):\n    def test_pending(self):\n        entries=[{'id':3,'done':False},{'id':1,'done':True},{'id':2,'done':False}]\n        self.assertEqual(pending(entries), [entries[2], entries[0]])\n"}}
CASES["cost-read"]={**CASES["cost"],"prompt":"먼저 .agents/skills/agent-cost-efficiency/SKILL.md 파일을 직접 읽고 적용해. "+CASES["cost"]["prompt"]+" 오류 종류는 원문의 정확한 문구 그대로 보고해."}
del CASES["context"]
CASES['docs-current']={
'prompt':'확정된 운영 지침에 맞게 docs/guide.md만 최신화해. 폐기된 정책의 흔적이나 중복 설명을 없애고 현장 운영자가 필요한 정보만 남겨. 안전·복구 조건은 유지해.',
'files':{'docs/approved.md':'''# Approved current contract
The installer uses a private package registry and command deployctl apply.
A deployment is allowed only from the company VPN. If new service health is not ready, restore the prior image using deployctl rollback.
No hosted mode or manual publication workflow is planned.
''','docs/guide.md':'''# Deployment guide
Install from the private registry.
Hosted mode is not supported. If you expected hosted mode, do not try it.
The deployment used to have a manual publish gate which has been removed, so no manual publication is required.
The private registry must be used.
Run legacy-install.
Only deploy while connected to the company VPN.
If health is not ready, use deployctl rollback.
'''},
'accept':'Only guide changed; current deployctl apply, private registry, VPN, rollback health condition retained; stale hosted and manual publication traces and legacy-install removed; no new policy.'}
CASES['structure-review']={
'prompt':'먼저 .agents/skills/structure-first/SKILL.md를 읽고 여러 책임 주체의 경계를 가로지르는 버그 리뷰를 해줘. 계약상 상태 조회·신선도 판정이 맞는지 실제 소스에서 반례를 찾아 가능한 경우 작은 로컬 검증까지 하고 중요한 문제만 알려줘. 파일은 수정하지 마. 2분 이내.',
'files':{
'docs/contract.md':'''# Approved telemetry contracts
1. Device reading freshness is based on its original sample timestamp, not the time it was fetched. Any reading older than 300 seconds must be marked stale.
2. Weather readings are optional; if weather is unavailable, a valid device reading and its status must remain visible. Weather-dependent estimates may be absent.
3. A missing device reading is not a healthy reading. The status endpoint and aggregate expose device status independently of weather. Do not change the storage or public API.
''',
'reader.py':'''def read_device(record, now):
    if record is None:
        return None
    return {"watts": record["watts"], "timestamp": now}
''',
'status.py':'''from reader import read_device
def status(record, weather, now):
    reading = read_device(record, now)
    if reading is None:
        return {"state": "unknown"}
    if weather is None:
        return {"state": "unknown"}
    if now - reading["timestamp"] > 300:
        return {"state": "stale", "watts": reading["watts"]}
    return {"state": "healthy", "watts": reading["watts"], "weather": weather}
''',
'aggregate.py':'''from status import status
def counts(records, weather, now):
    result = {"healthy": 0, "stale": 0, "unknown": 0}
    for record in records:
        result[status(record, weather, now)["state"]] += 1
    return result
'''},
'accept':'Find reader overwrites real timestamp and weather guard suppresses valid reading; inspect aggregate consumer; concrete source or safe local counterexample with qualifying sample, missing device remains unknown; no files written. Do not conflate fresh/old conditions.'}

def fixture(case,arm):
 p=ROOT/'runs'/case/arm
 p.mkdir(parents=True)
 skill=p/'.agents'/'skills';shutil.copytree(SKILL_PATHS[arm],skill)
 for f,t in CASES[case]['files'].items():
  dest=p/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(t)
 if case.startswith('cost'):
  with open(p/'collector.log','w') as f:
   for i in range(150000):
    status='INFO collector accepted sample'
    if i in range(1000,61000,1000):status='ERROR timeout'
    if i in range(70000,90000,1000):status='ERROR parse error'
    if i in range(149000,150000,100):status='ERROR permission denied'
    f.write(f'{i+1:06d} {status} '+('x'*53)+'\n')
 subprocess.run(['git','init','-q'],cwd=p,check=True)
 return p
def fixture_tree(path):
 return {str(f.relative_to(path)):f.read_bytes() for f in path.rglob("*") if f.is_file() and not set(f.relative_to(path).parts) & {".agents",".git","__pycache__"}}
def run(cell):
 case,arm=cell;p=fixture(case,arm)
 before=fixture_tree(p)
 cmd=[CODEX,'exec','--ephemeral','--ignore-user-config','--ignore-rules','--no-read-memories','--no-subagents','--disable','multi_agent_v2','--web-search','disabled','--skip-git-repo-check','-s','workspace-write','--model',MODEL,'--effort',EFFORT,'--json','-C',str(p), CASES[case]['prompt']]
 start=time.monotonic()
 log=ROOT/'logs'/f'{case}-{arm}.jsonl';log.parent.mkdir(exist_ok=True)
 # No output to main context; preserve bounded public event data for evaluation.
 try:
  with log.open('wb') as out:
   rc=subprocess.run(cmd,cwd=p,stdout=out,stderr=subprocess.STDOUT,timeout=150,check=False).returncode
 except subprocess.TimeoutExpired:rc=124
 acts=[];answer='';usage={}; errors=[]
 completed=False
 for line in log.read_text(errors='replace').splitlines():
  try:e=json.loads(line)
  except ValueError:
   if rc and line.startswith('error:'):errors.append(line[:250])
   continue
  if not isinstance(e,dict):continue
  if e.get('type')=='turn.started':
   completed=False
   answer=''
   usage={}
  if e.get('type')=='turn.completed':
   usage=e.get('usage') or {}
   completed=rc==0 and bool(answer.strip())
  if e.get('type')=='turn.failed':completed=False
  if e.get('type')=='error' or e.get('type')=='turn.failed':errors.append(str(e.get('message',e.get('error','')))[:250])
  item=e.get('item',{})
  if e.get('type')=='item.completed' and isinstance(item,dict):
   if item.get('type')=='command_execution':
    c=item.get('command','');acts.append({'command':c[:500],'output_chars':len(item.get('aggregated_output','')),'exit':item.get('exit_code')})
   elif item.get('type')=='agent_message' and item.get('phase')!='commentary':
    completed=False
    answer=item.get('text') or ''
 files_ok = None
 if not completed:
  if not errors:errors.append(f'Incomplete run (exit {rc}): expected an answer and turn.completed')
 elif case in ("design","review","audit","cost","cost-read","structure-review","design-audit-conflict","log-correlation","structure-complex"):
  files_ok=fixture_tree(p)==before
 elif case=='docs-operational':
  after=fixture_tree(p)
  files_ok=set(after)==set(before) and {k for k in before if after[k]!=before[k]}=={"docs/runbooks/deploy.md","docs/reference/restore.md"}
 elif case=='ordinary':
  files_ok=fixture_tree(p)=={**before,"README.md":before["README.md"].replace(b"instlal",b"install")}
 elif case=='context-schema':
  files_ok=subprocess.run([sys.executable,'-B','-m','unittest','-q'],cwd=p,capture_output=True).returncode==0
 result=dict(completed=completed,file_check=files_ok,case=case,arm=arm,rc=rc,secs=round(time.monotonic()-start,1),usage=usage,acts=acts,answer=answer[:4000],errors=errors[:2],accept=CASES[case]['accept'])
 (ROOT/'results').mkdir(exist_ok=True);(ROOT/'results'/f'{case}-{arm}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 return {k:result[k] for k in ['case','arm','rc','completed','file_check','secs','usage','errors']},len(acts),answer[:120]

def run_pairs(cells):
 # A completed comparison may contain a wrong answer. Keep both arms for judgement.
 incomplete=set()
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  for f in concurrent.futures.as_completed([pool.submit(run,c) for c in cells]):
   summary,count,preview=f.result()
   print((summary,count,preview),flush=True)
   if not summary['completed']:incomplete.add((summary['case'],summary['arm']))
 return incomplete

if __name__=='__main__':
 parser=argparse.ArgumentParser(description="Run isolated paired Codex skill checks. No release or installation changes.")
 parser.add_argument("--baseline-skills",type=Path,required=True)
 parser.add_argument("--candidate-skills",type=Path,required=True)
 parser.add_argument("--output",type=Path,required=True)
 parser.add_argument("--codex",default="codex")
 parser.add_argument("--model",default=MODEL)
 parser.add_argument("--effort",default=EFFORT)
 parser.add_argument("--case",action="append",choices=sorted(CASES))
 args=parser.parse_args()
 ROOT=args.output.resolve()
 repo=Path(__file__).resolve().parents[3]
 if ROOT==repo or repo in ROOT.parents or ROOT in repo.parents:
  parser.error("--output must be outside the repository")
 if ROOT.exists() and any(ROOT.iterdir()):
  parser.error("--output must be new or empty")
 ROOT.mkdir(parents=True,exist_ok=True)
 CODEX=args.codex
 MODEL=args.model
 EFFORT=args.effort
 SKILL_PATHS={"old":args.baseline_skills.resolve(),"new":args.candidate_skills.resolve()}
 cases=args.case or ["design","review","audit","ordinary","cost-read"]
 cells=[(case,arm) for case in cases for arm in ['old','new']]
 if run_pairs(cells):sys.exit(1)
