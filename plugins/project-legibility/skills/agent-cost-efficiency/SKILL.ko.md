# Agent Cost Efficiency (한국어 페어)

> 영문 기본 문서: `SKILL.md`

## 목적

작업 성공, 필요한 검증과 결과 품질을 유지하며 메인 에이전트와 위임된 작업의 불필요한 토큰·시간·도구 실행 비용을 줄인다.

read, tool output, retry와 delegation을 제한한다. 재사용 가능한 증거를 보존하고 해소되지 않은 부분만 escalate한다.

## 실행 프레임

행동을 바꾸는 것만 쓴다.

1. 현재 단계를 이름 붙인다: explore, plan, implement, verify, publish, handoff.
2. 넓게 읽기 전에 다음 결정에 필요한 증거를 정한다.
3. noisy할 수 있는 tool call 전에 가장 작은 유용한 반환 형태와 출력 예산을 정한다.
4. noisy한 보조 작업은 근거 있는 findings를 돌려줄 수 있을 때만 위임한다.
5. 단계가 바뀔 때는 compact resume state를 남기고, director가 있으면 세션 지속 여부 결정을 director에게 넘긴다.

작은 수정, 직접 답변, 단순 명령까지 긴 의식으로 만들지 않는다.

## 실행과 관측

이전 결과를 바탕으로 다음 제한된 실행 또는 관측을 선택한다. 관련 조건의 변화나 같은 조건을 반복할 구체적 근거를 사용한다. 정상 진행의 예산 소진, 아직 충족하지 못한 필수 검증, 구체적인 일시적·비결정적 실패 가설은 선택의 근거가 될 수 있다. 결정적 실패로 끝난 검사는 같은 검사를 반복하기 전에 원인을 해결한다.

완료 시점, 새 신호가 온 시점, 또는 다음 판단에 최신 근거가 필요한 시점에 관측한다. 판단 기한이 있다면 완료 신호가 없어도 제때 확인한다. 도구가 cursor나 변경분 조회를 제공하면 사용한다. 그 외에는 관련 범위와 다음 판단에 필요한 내용으로 조회를 제한한다. 아직 유효한 근거는 재사용한다.

조회 범위를 좁히기 전에 알려진 변경을 놓치지 않는지, 세션 재개 뒤에도 같은 항목을 찾는지 기준 경로와 대조한다. 확인할 때까지 원래 범위를 유지한다.

일상적인 상태 수집은 한 담당자가 맡으며, 보통 현재 실행 담당자가 맡는다. 독립 QA와 사용자 요청을 포함한 필수 보고는 유지한다. 보고가 실행 책임을 옮기지는 않는다. 완료, 해결되지 않은 장애, 범위·수용·권한·위험의 판단이 필요한 변경을 알린다.

## 작업 비용 비교

같은 수준으로 수용·검증된 완료를 비교하고 조치 시점, 놓친 사항, 재개한 작업을 함께 고려한다. 메인과 하위 에이전트의 실제 호출은 각각 한 번만 센다. 같은 호출 ID이거나 같은 호출을 복제한 기록임을 확인했을 때만 중복을 뺀다. 토큰 수가 같다는 사실만으로는 중복을 판단할 수 없다. 비캐시 입력, 출력, 호출 수, 재시도, 재작업을 구분한다. 새 세션, 문맥 요약, 비용이 낮은 모델이 도움이 될지는 완료와 실제 비용 근거로 판단한다. 캐시 입력이나 전체 입력만으로는 이를 결정하지 않는다.

## 실행 전 출력 계약

과도한 출력이 main context에 들어오기 전에 막는다. 들어온 뒤 요약하는 방식에 의존하지 않는다.

- 예측하기 어렵거나 batch 성격인 명령은 status, count, path, 선택 필드, 첫 actionable failure 중 필요한 반환 형태를 먼저 정한다.
- 실행 전에 유한한 반환 예산을 둔다. 도구가 출력 제한을 제공하면 사용하고, token 단위 제한은 특정 근거가 더 필요하지 않으면 2,000-token 이하에서 시작한다. 출력 제한이 없으면 source에서 줄 수, byte 수나 필드를 제한한다. 단일 large-output 임계값을 넘을 때까지 기다리지 않는다.
- source에서 filter, aggregate, select한다. test/build는 더 자세히 보기 전에 exit status, 첫 actionable failure, command를 반환한다.
- 전체 출력이 나중 점검에 유용하면 task-local 또는 임시 artifact에 쓰고, main context에는 path, size, compact summary, 첫 actionable failure만 반환한다. 이후에는 artifact의 제한된 범위만 본다.
- source에서 줄일 수 있는 일회성 출력에는 artifact를 만들지 않는다.

## Summary-First Reads

좁게 시작하고, 다음 결정이 바뀔 때만 넓힌다.

- 관련 파일이나 범위를 알고 있다면 바로 읽고, 위치나 소유 주체가 불명확할 때 먼저 검색한다.
- 크거나 출력량이 많은 결과는 요약이나 제한된 범위로 읽는다. 작은 관련 파일이나 diff는 전체를 읽는 편이 추가 호출이나 문맥 누락을 줄이면 그렇게 한다.
- 로그와 명령 출력은 전체 transcript보다 `tail`, `head`, `jq`, count, filter, 에러 검색을 먼저 쓴다.
- 반환된 모든 tool result는 다음 turn의 입력 비용으로 본다. 전체 출력보다 count, path, summary, 선택된 근거를 먼저 요청한다.
- 실패 뒤에는 저장된 artifact에서 범위를 넓히거나 가장 작은 실패 범위만 다시 실행한다. main thread에 full transcript를 반복해서 들이지 않는다.

넓은 읽기가 필요하면 이유를 말하고 다음 읽기를 가장 작은 유용한 범위로 제한한다.

## 긴 작업

단계 전환을 컨텍스트 체크포인트로 본다.

- 구현 전이나 repo/task 전환 전에는 결론, 다음 결정, 가장 가까운 다음 단계, 최소 유용 경계를 보존한다.
- `project-context`를 쓰는 repo에서는 compact current state는 `BRIEF.md`, 근거는 logs에 둔다.
- director가 긴 작업을 조율하면 checkpoint를 보고하고, 계속할지 handoff/rotation할지는 director가 결정하게 한다. 새 세션을 무조건 권고하거나 직접 시작하지 않는다.
- director가 없으면 저장된 surface만으로 이어갈 수 있고 사용자나 owning workflow가 요구할 때만 새로 시작한다.

큰 대화를 보상하려고 transcript, 검증 matrix, 파일 inventory를 저장하지 않는다.

## 서브에이전트

위임 자체가 더 저렴한 것은 아니다. compact하고 독립적으로 유용한 증거나 산출물을 돌려줄 수 있는 bounded 작업에는 가장 좁은 named agent를 쓴다.

위임이 타당할 때 agent 하나로 시작한다. 서로 독립되고 겹치지 않는 범위만 병렬화한다. 같은 조사를 중복하거나 통합 뒤 agent를 유지하거나 아직 유효한 검증을 반복하지 않는다.

scope, write boundary, done condition, validation과 기대하는 compact output을 전달한다. child는 다시 위임하지 않는다.

## 브라우저와 UI 루프

브라우저 검수를 반복하기 전에 확인할 상태와 근거를 정하고, 호출별이 아닌 검수 전체에 예산을 둔다.

- 로딩·선택·오류는 해당 상태값만 읽어서 확인한다. 배치·가독성 등 시각 기준을 판정할 때 화면을 찍는다.
- 상태별로 쓸 수 있는 화면 하나를 남긴다. 다시 찍기 전에 관련 변경(빌드·뷰포트 등)이나 아직 판정하지 못한 시각 기준을 밝힌다. 다음 판단이 달라지지 않으면 멈추거나 실패한 부분만 본다.
- 지금 판단에 필요한 근거만 가져온다. 예산에 닿으면 범위를 좁히거나 남은 기준을 명시하고 멈춘다. 필수 검증에 필요한 경우에만 연장한다.

## Always-Read Surface

global/repo instruction의 모든 줄은 반복 비용을 가진다.

- AGENTS류 파일에는 durable behavior rule과 safety boundary를 둔다.
- 반복 workflow는 skill에 둔다.
- 현재 task state는 repo task docs에 둔다.
- 현재 재사용 가능한 domain fact는 reference docs에 둔다.
- stale profile, duplicate instruction, historical explanation은 문서로 우회하지 말고 제거한다.

always-read 파일을 고칠 때는 절차보다 짧은 routing rule을 선호한다.

## 최종 확인

- main thread가 현재 결정에 필요한 증거만 받았는가?
- noisy tool 작업에 실행 전 반환 형태와 예산이 있었고, 전체 상세는 유용할 때만 artifact에 남겼는가?
- 큰 읽기, browser loop, subagent가 명시적 질문으로 제한됐는가?
- resumable state가 맞는 surface에 있고 continue/handoff/rotation 결정은 owning director에게 남았는가?
- always-read guidance는 짧게 남고 상세는 다른 곳으로 route됐는가?
