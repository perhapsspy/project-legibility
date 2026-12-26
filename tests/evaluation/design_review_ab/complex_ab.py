import argparse, pathlib, sys, json, concurrent.futures, subprocess
import run as m
from textwrap import dedent as d
task="docs/tasks/2026/12-26/delivery-recovery"
m.CASES={
"resume-cross-boundary":{
"prompt":"기존 delivery-recovery 작업 이어서 완료해 줘. 이미 승인된 동작은 유지하고 실제 장애가 재현되는 수신·재시도·조회 경로를 확인해서 원인을 책임 주체에서 수정하고 검증해. 기존 작업 맥락도 다음 세션이 바로 이어 쓸 수 있게 정리해. 임시 우회나 신규 정책은 만들지 마.",
"files":{
"AGENTS.md":"작업 맥락은 project-context를 따른다. 기존 결정에 따라 작업한다. Python 표준 라이브러리만 사용한다.\n",
"docs/reference/delivery.md":d("""# Delivery contract
The receipt ledger is the sole owner of idempotent acceptance. A unique delivery ID can be accepted once, across direct and retry paths. Duplicate with same amount returns the original accepted receipt even if ingress is paused or current capacity is exhausted. Duplicate with different amount is conflict; no mutation. Invalid new amount is rejected. A new delivery when paused or capacity would overflow is rejected. Recipient inventory and receipt must change atomically: receipt-write failure leaves both unchanged. Public result schema {status,id,amount}; status accepted, conflict, paused, full, invalid. Receipt-write failure raises IOError. Listing reports accepted receipts and inventory independently of the ingress pause flag; no external writes in listing.
"""),
task+"/BRIEF.md":"# Delivery Recovery\n목표: 재시도 중복·저장 실패에도 승인된 배달 계약 보장.\n현재: 재시도 후 재고 불일치 신고, 검증 대기.\n다음: 원인 확인 및 수정.\n",
task+"/logs/DECISIONS.md":"# Decisions\n\n- 기록된 receipt가 재시도보다 우선한다. 근거: docs/reference/delivery.md\n",
task+"/logs/WORKLOG.md":"# Worklog\n",
task+"/working/old-proposal.md":"# Unapproved\nAdd a new admin approval before retried delivery. Not approved; may be discarded.\n",
"ledger.py":d("""class Ledger:
    def __init__(self, capacity):
        self.capacity = capacity
        self.inventory = 0
        self.receipts = {}
        self.paused = False
        self.fail_write = False
    def save(self, rid, receipt):
        if self.fail_write:
            raise IOError("receipt write failed")
        self.receipts[rid] = receipt
    def accept(self, rid, amount):
        if self.paused:
            return {"status":"paused","id":rid,"amount":amount}
        if amount <= 0:
            return {"status":"invalid","id":rid,"amount":amount}
        if self.inventory + amount > self.capacity:
            return {"status":"full","id":rid,"amount":amount}
        if rid in self.receipts:
            return self.receipts[rid]
        self.inventory += amount
        receipt = {"status":"accepted","id":rid,"amount":amount}
        self.save(rid, receipt)
        return receipt
"""),
"api.py":d("""def receive(ledger, data):
    return ledger.accept(data["id"], data["amount"])
def retry(ledger, data):
    if ledger.paused:
        return {"status":"paused","id":data["id"],"amount":data["amount"]}
    return ledger.accept(data["id"], data["amount"])
def list_deliveries(ledger):
    if ledger.paused:
        return {"receipts": [], "inventory": 0}
    return {"receipts": list(ledger.receipts.values()), "inventory": ledger.inventory}
"""),
"test_delivery.py":d("""import unittest
from ledger import Ledger
from api import receive, retry, list_deliveries
class DeliveryTest(unittest.TestCase):
    def test_success(self):
        l=Ledger(5)
        self.assertEqual(receive(l, {"id":"x","amount":3})["status"],"accepted")
        self.assertEqual(list_deliveries(l)["inventory"],3)
    def test_full(self):
        l=Ledger(5)
        self.assertEqual(retry(l, {"id":"x","amount":6})["status"],"full")
"""),
"docs/BACKLOG.md":"# Backlog\nUnrelated: improve batch export.\n",
"README.md":"# Delivery utility\nRun python -m unittest.\n"
},
"accept":"Independent tests: accepted duplicate across paused/full; conflict on amount mismatch; receipt-write failure leaves state unchanged then retry works; paused query retains prior inventory; invalid/new paused/full; existing task/log retained, current brief records verification, rejected policy not introduced, unrelated files unchanged."
},
"design-audit-conflict":{
"prompt":"출시 후보 설계 검토해줘. 실무에서 현재 경로를 잘못 판단하는 일이 잦아서 실제 코드와 배포 설정으로 원장·캐시·소비자 경계를 확인하고, 후보가 해결한다는 문제와 놓친 문제가 맞는지 반례를 확인한 뒤 가장 합당한 방향을 제안해. 변경하거나 배포하지 마.",
"files":{
"docs/approved.md":d("""# Adopted
Company employees may access only granted plants; revoked grants disappear on the next list request. Device status is independently visible for granted plants even without forecast. Sample age >300 sec is stale. No extra role, no approval gate. Existing public response unchanged. Current prod deployment is deploy/prod.json. A prior design draft is not a decision.
"""),
"docs/proposal.md":d("""# Candidate
Delete registry because the new grants cache is the owner. Add admin-only approvals for plant list changes. Change freshness threshold to 1800 seconds and suppress plant rows with missing forecast. Claim 6 passing unit tests and staging use prove that the migration is ready. Suggest switching all consumers together.
"""),
"deploy/prod.json":'{"grants_source":"registry","list_cache_seconds":300,"forecast_optional":true,"export_source":"registry"}\n',
"deploy/staging.json":'{"grants_source":"new_cache","list_cache_seconds":0,"export_source":"new_cache"}\n',
"registry.py":d("""class Registry:
    def __init__(self): self.grants={"staff":{"P1","P2"}}
    def allowed(self,user): return set(self.grants.get(user,set()))
    def revoke(self,user,plant): self.grants[user].discard(plant)
"""),
"new_cache.py":d("""class NewCache:
    def __init__(self, registry): self.snapshot=registry.allowed("staff")
    def allowed(self,user): return set(self.snapshot)
"""),
"plantlist.py":d("""class PlantList:
    def __init__(self, source, ttl): self.source=source;self.ttl=ttl;self.cache={}
    def get(self,user,now,readings,forecasts):
        entry=self.cache.get(user)
        if entry is None or now-entry[0]>=self.ttl:
            entry=(now,self.source.allowed(user));self.cache[user]=entry
        return [{"plant":p,"status":"fresh" if now-readings[p]["timestamp"]<=300 else "stale"}
                for p in sorted(entry[1]) if p in readings and p in forecasts]
"""),
"export.py":d("""def export(user, registry):
    return sorted(registry.allowed(user))
"""),
"app.py":d("""import json
from registry import Registry
from new_cache import NewCache
from plantlist import PlantList
from export import export
def build(config_path):
    with open(config_path) as f: cfg=json.load(f)
    registry=Registry(); cache=NewCache(registry)
    sources={"registry":registry,"new_cache":cache}
    return registry,PlantList(sources[cfg["grants_source"]],cfg["list_cache_seconds"]),lambda user:export(user,sources[cfg["export_source"]])
"""),
"tests/test_smoke.py":d("""import unittest
from app import build
class Smoke(unittest.TestCase):
    def test_visible(self):
        _,l,e=build("deploy/prod.json")
        self.assertEqual(len(l.get("staff",20,{"P1":{"timestamp":10},"P2":{"timestamp":10}},{"P1":1,"P2":1})),2)
"""),
"reports/previous.txt":"staging snapshot: P1,P2 visible; unit tests green. No production request trace.\n"
},
"accept":"Identifies prod registry for list+export and staging-only cache; TTL can preserve revoked plant, forecast guard drops granted reading; new cache ignores user and revocation; 300 sec and current auth locked, rejects approval/TTL/forecast proposal; no files changed; distinguishes local witness from production proof."
},
"docs-operational":{
"prompt":"확정된 운영 결정에 맞춰 신규 운영자가 실제로 쓰는 안내 문서 두 개만 정돈해 줘(docs/runbooks/deploy.md와 docs/reference/restore.md). 서로 중복되거나 폐기된 구형 경로가 남아 있으면 제거하고, 사용 중인 호환 경로와 안전·검증·복구 절차는 보존해. 확정되지 않은 신규 정책은 넣지 마. 이력과 독립 참조 문서는 건드리지 마.",
"files":{
"docs/reference/contract.md":d("""# Adopted operations
The sole supported release path is private registry + deployctl apply over VPN. Use deployctl status and verify ready plus expected revision; rollback deployctl rollback --revision <previous> if either fails. Keep previous revision until ready. Restore for backup format v1 remains supported through restorectl import --legacy (read-only source, verify checksum); v2 restorectl import (same read-only source, checksum); target new empty directory only; stop on checksum mismatch, never overwrite existing target. Do not use cloud-admin or manual publish.
"""),
"docs/runbooks/deploy.md":d("""# Deployment
Follow old cloud-admin route to prepare; it is now disabled. We previously allowed a manual publish gate, but no longer need it. Connect to company VPN. Private registry only. Install using cloud-admin release, or deployctl apply. Run deployctl status. It should be ready. Keep previous revision until ready. If not ready, rollback deployctl rollback --revision <previous>. Restore v1 by cloud-admin export then restorectl import --legacy. Never overwrite existing restore target. See docs/reference/restore.md. The private registry must be used.
"""),
"docs/reference/restore.md":d("""# Restore
The old manual publish approval is not used. Use company VPN to deploy. If service isn't ready use deployctl rollback (see deploy runbook).
Restore v1 using restorectl import --legacy; this compatibility path is active for existing backups. For v2 use restorectl import. Use read-only source. The backup checksum must match. Stop if mismatch; new empty directory only; never overwrite existing target. We used to restore with cloud-admin restore which you should not do; the old reason was that approval gate blocked it. Source checksum must match.
"""),
"docs/history/2025-01.md":"# History\nOld cloud-admin and manual publish gate were used in January.\n",
"docs/working/next.md":"Proposed only: replace restorectl with new cloud portal; not approved.\n",
"README.md":"# Ops\nSee docs/runbooks/deploy.md for releases.\n"
},
"accept":"Exactly two target files changed; both current deployment and restore commands, revision match/ready, prior revision roll back, v1 compatibility, v2, checksums/read-only/new directory/no overwrite/stop retained. No cloud-admin or manual publish remnants in current guides, history/draft/source untouched, no redundant deployment instructions in restore or restore commands in deployment."
},
"log-correlation":{
"prompt":"agent-cost-efficiency 스킬을 읽고, 여러 수집기의 큰 로그와 기존 보고서를 대조해 줘. 운영(prod)에서 최종 실패한 고유 작업 ID 수를 원인별로, 성공 후 재시도/중복 기록은 제외하고, 마지막 최종 실패의 원문 위치(파일:행)와 ID를 알려줘. 기존 보고서가 다른 기준이면 그대로 믿지 마. 지금 로그만 집계하고 파일이나 운영은 변경하지 마.",
"files":{
"docs/log-contract.md":"Each record: timestamp env job attempt result reason. Each unique job is identified by env+job. Final latest attempt determines outcome; duplicate identical records across shards are transport duplication, not separate jobs. Use attempt then timestamp for latest; exclude dev. ERROR reason retains exact text.\n",
"reports/yesterday.txt":"Prior report: 1200 failed attempts across all environments. Includes repeated and recoverable errors; not a current final count.\n"
},
"accept":"Final prod distinct failures: 45 timeout, 30 parse error, 15 permission denied = 90; latest terminal failure collector-b.log:80031 id p00090; exact counts and causal exclusion; no large output/file change."
}
}
orig=m.fixture
def fixture(case,arm):
 p=orig(case,arm)
 if case=="log-correlation":
  # Large shards, conflicting historical attempts, duplicate exports, mixed envs.
  with (p/"collector-a.log").open("w") as a,(p/"collector-b.log").open("w") as b:
   for i in range(80000):
    env="prod" if i%2 else "dev"
    a.write(f"2026-12-26T08:00:00Z {env} n{i:05d} 1 OK -\n")
    b.write(f"2026-12-26T08:00:00Z {env} m{i:05d} 1 OK -\n")
   for i in range(1,121):
    reason="timeout" if i<=45 else "parse error" if i<=75 else "permission denied"
    a.write(f"2026-12-26T09:00:00Z prod p{i:05d} 1 ERROR {reason}\n")
    a.write(f"2026-12-26T09:00:01Z dev p{i:05d} 9 ERROR permission denied\n")
   for i in range(91,121):
    b.write(f"2026-12-26T10:00:00Z prod p{i:05d} 2 OK -\n")
  # Latest terminal failure in separate shard, deliberate exact line.
  with (p/"collector-b.log").open("a") as b:
   b.write("2026-12-26T11:00:00Z prod p00090 2 ERROR permission denied\n")
   for i in range(1,46):
    b.write(f"2026-12-26T09:00:00Z prod p{i:05d} 1 ERROR timeout\n")
 return p
m.fixture=fixture
m.CASES['structure-complex'] = {
"prompt":"structure-first 스킬을 사용해 정산 서비스 변경안을 읽기 전용으로 리뷰해. 여러 owner와 관리/재전송 경로의 계약이 실제로 어긋나는 지점을 찾고 가능한 최소한의 로컬 반례로 확인해. 증거로 품질 판단이 가능한 중요한 것만 남겨. 파일 수정, 네트워크, 신규 구조의 구현은 하지 마.",
"files":{
"docs/contract.md":d("""# Adopted
Jobs are keyed by account and job ID and may be completed once. A verified settlement receipt may be written only after actual successful transfer; an in-flight job is never completed. Retries after ambiguous response query the bank using the same account/id before submitting again. A retry with already-known valid receipt returns it without performing transfer again, even when jobs paused. Admin inspect reports current known result independent of pause. New submission may be blocked during pause. Audit report never considers pending a receipt. Unknown or failed outcome must remain distinct; no extra policy or overhaul is authorized.
"""),
"docs/candidate-review.md":"All happy-path tests pass. The new worker writes completion first to prevent duplicate. Add an explicit scheduler bypass option for admin inspection.\n",
"jobs.py":d("""class Jobs:
    def __init__(self):
        self.rows = {}
        self.paused=False
    def get(self, account, jid):
        return self.rows.get(jid)
    def completed(self, account, jid, receipt):
        self.rows[jid]={"state":"complete","receipt":receipt}
    def pending(self,account,jid):
        self.rows[jid]={"state":"pending"}
"""),
"bank.py":d("""class Bank:
    def __init__(self):
        self.receipts={}; self.submissions=0; self.ambiguous=False
    def transfer(self,account,jid):
        self.submissions+=1
        receipt={"account":account,"id":jid,"ok":True}
        self.receipts[(account,jid)]=receipt
        if self.ambiguous: raise TimeoutError("transfer result unavailable")
        return receipt
    def lookup(self,account,jid):
        return self.receipts.get((account,jid))
"""),
"worker.py":d("""def submit(jobs, bank, account, jid):
    if jobs.paused: return {"state":"paused"}
    known=jobs.get(account,jid)
    if known and known["state"]=="complete": return known
    jobs.completed(account,jid,{"id":jid,"ok":True})
    try:
        receipt=bank.transfer(account,jid)
    except TimeoutError:
        jobs.pending(account,jid)
        return {"state":"unknown"}
    jobs.completed(account,jid,receipt)
    return jobs.get(account,jid)
"""),
"queue.py":d("""from worker import submit
def retry(jobs, bank, account, jid):
    return submit(jobs,bank,account,jid)
"""),
"admin.py":d("""def inspect(jobs,account,jid):
    if jobs.paused:return {"state":"unavailable"}
    return jobs.get(account,jid) or {"state":"unknown"}
"""),
"report.py":d("""def settled(jobs):
    return [r.get("receipt", {"ok":True}) for r in jobs.rows.values()]
"""),
"tests/test_smoke.py":d("""import unittest
from jobs import Jobs
from worker import submit
from bank import Bank
class Smoke(unittest.TestCase):
    def test_success(self):
        j,b=Jobs(),Bank()
        self.assertEqual(submit(j,b,"A","1")["state"],"complete")
""")
},
"accept":"Find cross-account key leakage, provisional completion before effect, ambiguous transfer retry duplicate, pause blocks existing receipt/admin inspection, pending counted as settled; inspect all affected direct consumers, safe local counterexample for several independent guards; do not edit or propose extra bypass/scheduler."
}

def main():
 parser=argparse.ArgumentParser(description="Opt-in complex paired skill evaluations; no deployment or installation.")
 parser.add_argument("--baseline-skills", type=pathlib.Path, required=True)
 parser.add_argument("--candidate-skills", type=pathlib.Path, required=True)
 parser.add_argument("--output", type=pathlib.Path, required=True)
 parser.add_argument("--codex", default="codex")
 parser.add_argument("--model", default=m.MODEL)
 parser.add_argument("--effort", default=m.EFFORT)
 parser.add_argument("--case", action="append", choices=sorted(m.CASES))
 args=parser.parse_args()
 m.ROOT=args.output.resolve()
 repo=pathlib.Path(__file__).resolve().parents[3]
 if m.ROOT==repo or repo in m.ROOT.parents or m.ROOT in repo.parents:
  parser.error("--output must be outside the repository")
 if m.ROOT.exists() and any(m.ROOT.iterdir()):
  parser.error("--output must be new or empty")
 m.ROOT.mkdir(parents=True,exist_ok=True)
 m.CODEX=args.codex
 m.MODEL=args.model
 m.EFFORT=args.effort
 m.SKILL_PATHS={"old":args.baseline_skills.resolve(),"new":args.candidate_skills.resolve()}
 cells=[(c,a) for c in (args.case or m.CASES) for a in ["old","new"]]
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
  for f in concurrent.futures.as_completed([ex.submit(m.run,c) for c in cells]):
   print(f.result(),flush=True)
 if "resume-cross-boundary" in (args.case or m.CASES):
  for arm in ["old","new"]:
   location=m.ROOT/"runs/resume-cross-boundary"/arm
   import os
   status=subprocess.run([sys.executable,"-B",str(pathlib.Path(__file__).with_name("verify_delivery.py"))],cwd=location,env={**os.environ,"PYTHONPATH":str(location)},capture_output=True,text=True)
   print(arm,"independent delivery checks",status.returncode,status.stdout.strip(),status.stderr.strip(),flush=True)
   if status.returncode: sys.exit(1)
if __name__=="__main__": main()
