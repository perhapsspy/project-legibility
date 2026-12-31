# Changelog

Project Legibility의 사용자에게 보이는 주요 변경을 기록합니다.

## [Unreleased]

## [0.27.0] - 2026-12-31

- `agent-cost-efficiency`를 여러 도구 단계를 거치는 실질적인 작업의 시작에 적용합니다. 단독 답변과 한 번의 단순한 동작은 제외하며 실행 지침 본문은 유지합니다.

## [0.26.1] - 2026-12-29

- design-review에서 중요한 수치의 집계 대상과 측정 범위를 원천 근거에 대조하고, 미확인 수치를 검증된 결과와 구분합니다.

## [0.26.0] - 2026-12-28

- `tighten-docs`의 적용 범위를 독자 이해와 실질적인 문서 변경까지 넓히고, 전체 주제의 균형·정보 구조·정확한 근거 대조를 보강했습니다. 기존 안전·소유권·작은 수정 제외 경계는 유지합니다.

## [0.25.2] - 2026-12-28

- 개별 스킬 저장소 이름과 원본 참조를 실제 스킬 이름에 일치시켰습니다. 스킬 내용과 호출 계약은 그대로입니다.

## [0.25.1] - 2026-12-28

- structure-first에 정상 경로 원인 교정과 대체 경로의 필요 조건을, test-design에 구현 전 확인 방법 선택과 직접 관찰로 충분한 경우를 명확히 했습니다.

## [0.25.0] - 2026-12-28

- `project-director`를 `project-tracking`으로 개편: 단독·다중 세션 모두 기존 추적기와 실제 작업·검증 결과를 일치시키며, 감독 전용 호출 제약을 제거합니다.

## [0.24.1] - 2026-12-27

- 독립적으로 완결 가능한 위임은 지원되는 대화 이력 비상속 옵션을 사용하고 필요한 맥락만 전달하도록 비용 효율 스킬을 명확히 합니다.

## [0.24.0] - 2026-12-26

- Purpose First Design과 Critical Review를 `design-review`로 통합하여 열린 설계 선택과 목적 충족 검토를 한 판단 계약으로 다룹니다.
- `source-owner-audit`을 `source-audit`으로 변경하고, 독립적인 정본·직접 소비자 조사에 집중합니다.
- 비용 효율, 구조 검토, 작업 맥락, 문서 정리 지침에서 중복과 과한 절차를 덜고 실제 근거·검증과 승인된 결정 보존을 유지합니다.
- Astra 6.3 Medium의 격리된 기본 및 복합 사례에서 개편 전후의 결과와 실행을 비교했습니다.

## [0.23.7] - 2026-12-23

- Project Context는 인계 시 현재 범위와 제외 조건을 유지하고, 맡겨진 구현 선택에 한해 되돌릴 수 있는 가정을 사용합니다.

## [0.23.6] - 2026-12-23

- 프로젝트 결정 기록에 채택 근거를 남기고 검토 중인 제안은 분리합니다.
- 단순화 검토에서 확정된 동작과 기술 선택을 보존하고 시제품만으로 요구사항을 추정하지 않습니다.

## [0.23.5] - 2026-12-22

- 감독은 동일 버전의 담당 검수 근거를 재사용하며 필요한 독립 검수와 사용자 수락을 유지합니다.
- 반복 데이터 검증에는 동등한 API·쿼리·스크립트를 우선하고 동일 산출물의 중복 열람을 줄입니다.

## [0.23.4] - 2026-12-20

- 감독이 결과 없는 대기 뒤 같은 턴에서 재대기·재조회하지 않고, 결과 통지나 합의한 확인 시점에 이어가도록 명시합니다.

## [0.23.3] - 2026-12-20

- 감독 스킬의 배정·이어서 확인하기·결과 보고를 정리하고, 변경 없는 이슈는 합의한 확인 시점에만 봅니다.

## [0.23.2] - 2026-12-20

- 감독이 턴을 끝내기 전에 완료 통지 경로나 배정 이슈를 확인할 점검 담당을 정합니다.

## [0.23.1] - 2026-12-20

- 감독은 착수를 확인한 뒤 대기를 끝내고 완료·실질 차단·사용자 결정이 있을 때 재개합니다.

## [0.23.0] - 2026-12-20

- 감독은 프로젝트의 기존 이슈 트래커로 사용자 결정과 배정을 관리하고 검증된 병합 결과를 전달합니다. 작업 세션은 구현부터 검증·리뷰 대응·권한 내 병합까지 책임집니다.

## [0.22.6] - 2026-12-19

- 감독은 직접 실행에서 종료·판정 시점까지 기다리고, 당장 조치를 바꿀 근거가 있을 때만 중간 출력을 확인합니다.

## [0.22.5] - 2026-12-18

- `project-director`는 정기 진행을 묶고, 검토 가능한 결과·실제 차단·즉시 필요한 결정만 먼저 알립니다.
- `agent-cost-efficiency`는 비용이 큰 작업의 결과·종료 근거·예산을 기존 작업 카드에 기록하도록 안내합니다.

## [0.22.4] - 2026-12-17

- `project-director`가 코드와 원화에서 사용자 결정과 이후 정정을 추적하고, 담당자의 검증 근거를 재사용해 승인된 범위만 인수합니다.

## [0.22.3] - 2026-12-16

- 여러 작업이 실행 조건을 공유할 때 `structure-first`가 전제 하나만 바꿔 독립된 작업까지 막히는지 확인합니다.

## [0.22.2] - 2026-12-15

- `project-director`의 정본 저장소 주소를 [perhapsspy/project-director](https://github.com/perhapsspy/project-director)로 통일했습니다. 스킬 내용과 호출명은 그대로입니다.

## [0.22.1] - 2026-12-15

- 감독 스킬의 공개 이름을 `director`에서 `project-director`로 변경했습니다. `$project-legibility:project-director`로 호출합니다. 적용 범위는 그대로입니다.

## [0.22.0] - 2026-12-15

- 여러 작업을 명시적으로 감독하는 `director`를 추가했습니다. `$project-legibility:director`로 호출하면 기존 보드에서 담당과 의존성, 실제 착수·완료 근거와 재개 조건을 조율합니다. 단일 구현과 현황 조회에는 적용하지 않습니다.

## [0.21.1] - 2026-12-15

- `agent-cost-efficiency`가 크거나 반복되는 임시 출력을 전경 작업의 수명에 맞춰 회수하도록 안내합니다. `with_scratch.py`는 기본 작업 폴더를 유지하며 고정 상대 경로 출력은 별도로 분리합니다.

## [0.21.0] - 2026-12-14

- `agents-md-editor`가 파일명 없는 상시 지침 정비도 맡습니다. 전체 정비에서는 발효 범위·우선순위와 관련 규칙을 검토하고, 좁은 수정은 직접 관련된 규칙에 한정합니다.

## [0.20.5] - 2026-12-13

### Fixed

- `agent-cost-efficiency`: 위임에 제외 범위와 필수 검사 실패 시 보고·재개 조건을 명시합니다.
- `critical-review`: 검토한 버전·범위를 밝히고 필수 미검증 경로를 통과로 판정하지 않습니다.

## [0.20.4] - 2026-12-12

### Fixed

- `project-context`: 인계문에서 폐기한 안이나 제외한 기록을 다시 열거하지 않습니다.

## [0.20.3] - 2026-12-12

### Fixed

- `project-context`: 열린 이슈, 현재 정본과 마지막 검증 근거만 인계합니다. 정정은 기존 규칙을 교체하고 폐기한 안은 작업 문맥에서 제외합니다.
- `agent-cost-efficiency`: 진행 상태나 변경분을 먼저 확인하고 결과 변경, 차단 또는 판단 기한에 필요한 상세만 읽습니다.

## [0.20.2] - 2026-12-10

### Fixed

- `project-context`: 관련 정본을 먼저 읽고, 재사용할 규칙이 확정되면 작업 기록에만 남기지 않고 정본을 갱신합니다.

## [0.20.1] - 2026-12-10

### Fixed

- `agent-cost-efficiency`: 재개 뒤에도 같은 변경·실패를 찾는지 확인한 후 조회 범위를 줄입니다. 브라우저 검수는 호출별이 아닌 전체 예산을 두고, 상태 확인과 시각 판정을 분리해 근거 없는 재촬영을 줄입니다.

## [0.20.0] - 2026-11-29

### Added

- `test-design`은 중복되거나 유효한 회귀를 잡지 못하는 테스트를 제거하고, 고유한 계약은 가장 좁고 신뢰할 수 있는 경계에 남깁니다. 일반 구현과 기존 검사 실행에는 자동 참여하지 않습니다.

### Changed

- `critical-review`는 중요한 판정에서 실제 진입점부터 판단·변경 주체와 관찰 가능한 결과를 이어 보고, 현재 증거도 통과할 수 있는 잘못된 동작을 확인합니다.

## [0.19.0] - 2026-11-24

### Changed

- `purpose-first-design`은 중요한 방향을 정할 때와 기존 방향이나 제안이 여전히 목적에 맞는지 검토할 때 사용합니다.
- `tighten-docs`는 의미가 확정된 문서의 첫 초안, 작은 문장 수정, 다른 작업에 딸린 문서를 작성하거나 검토할 때도 적용합니다.

### Fixed

- `agent-cost-efficiency`는 완료, 새 신호, 다음 판단 시점에 맞춰 진행을 확인합니다. 지원되는 변경분을 읽고, 시급한 판단과 독립 QA 및 필수 보고를 유지합니다.
- 비용은 같은 수준으로 수용·검증된 결과를 기준으로 비교합니다. 메인과 하위 에이전트의 실제 고유 호출을 세고, 비캐시 입력·출력·재시도·재작업을 구분합니다.

## [0.18.1] - 2026-11-13

### Fixed

- `structure-first`는 구현 전 실제 호출 경로에서 판단·상태·부작용·완료의 owner를 확인하고, 구현 중 분기·helper·수명주기가 늘 때 책임 배치를 다시 확인합니다. 큰 파일은 조사 신호로 삼으며 동일 불변식의 transaction·lock은 보존합니다.
- 동작과 책임 배치를 따로 검증·리뷰합니다. 일반 확장 사례, 입력·부작용 전체의 완료 identity, worker join·drain, 자동 조치의 정상 대조·장애 주입과 직접 증거를 확인하고, 환경·fixture 결함의 영향받은 결론은 교정 뒤 재검증합니다.
- `project-context`는 공유 checkout·index·commit 소유권과 격리 또는 직렬화, 같은 제품 릴리즈 후보의 통합 owner를 명시합니다.

## [0.18.0] - 2026-10-29

### Added

- `critical-review`를 추가했습니다. 코드·기획·설계와 관련 산출물의 검토 요청에서 원래 목적 충족·충분함·과함을 판단하고, 근거와 반례로 지적 자체도 검토합니다. 일반 구현에 자동 리뷰 게이트를 추가하지 않습니다.
- Codex에서 `$project-legibility:critical-review`로 명시 호출할 수 있습니다. 리뷰만 요청하면 진단으로 끝내며, 이미 승인된 수정은 재검증까지 이어갑니다. Codex와 Claude Code의 공통 bundle은 10개 스킬을 제공합니다.

## [0.17.2] - 2026-10-22

### Fixed

- `structure-first`의 여러 owner에 걸친 버그 리뷰는 원계약의 조건과 결과에서 질문을 만들고, 판단에 쓰이는 값의 생산 근거와 소비 의미를 비교합니다. 보존된 실패·미완료 사실의 독립 수명과 공개 reader까지 추적합니다.
- 같은 호출과 원래 예산 안에서 조사·체크포인트·후반 근거 비판·통합을 스스로 수행합니다. 후반에는 기존 목록 밖의 질문도 생성하고, 중요한 미검증 관계를 이미 확인한 원인의 범위 확장보다 우선합니다.
- 발견의 중요한 주장과 실제 재현 입력·관측을 대조하고, 소스 결론·실행 결과·미충족 검사를 구분해 보고합니다.

## [0.17.1] - 2026-10-20

### Fixed

- `structure-first`는 영향을 받는 계약을 기준으로 지원 진입점·출력의 실행 조건과 입력·상태 의존성을 비교합니다. 계약과 다른 판단을 드러내는 반례를 고르고, 단위 사이로 전달되는 증거·상태는 실제 조합으로 검증하며 필요한 정상 대조 사례를 함께 확인합니다.

## [0.17.0] - 2026-10-20

### Added

- Codex와 Claude Code에서 같은 9개 스킬을 사용하는 플러그인 패키지를 제공합니다. 공통 manifest에서 클라이언트별 manifest를 생성하고, 두 marketplace는 같은 release commit을 고정합니다.
- Claude Code의 manifest strict validation과 marketplace 등록·설치·제거를 검증했습니다. Claude Code 명시 호출은 `/project-legibility:<skill-name>`을 사용합니다.

### Changed

- `codex-token-discipline`을 에이전트 공통 비용 절약 스킬 `agent-cost-efficiency`로 교체했습니다. Codex 명시 호출은 `$agent-cost-efficiency`, Claude Code는 `/project-legibility:agent-cost-efficiency`로 바꿔 사용합니다.
- 비용 절약 지침은 필수 검증과 결과 품질을 유지하면서 불필요한 실행·출력·반복 관찰·위임 비용을 줄이는 데 집중합니다. 사용량 분석기와 전용 테스트를 제거했습니다.

## [0.16.3] - 2026-10-20

### Fixed

- `structure-first`의 비동기 검증 예시는 변경이 영향을 주는 현재 계약에서 해당 동작이 요구될 때만 적용합니다.
- `tighten-docs`는 담당 범위 밖의 일을 해당 절차로 넘기고 승인된 상위 작업을 계속합니다. 필요한 사용자 결정에 의존하는 부분만 기다립니다.

## [0.16.2] - 2026-10-19

### Fixed

- `source-owner-audit`는 조사만 요청된 경우 권고로 완료하고, 이미 승인된 계획·실행의 하위 조사라면 기존 범위의 작업을 계속합니다.
- `purpose-first-design`의 방향 결정과 인계가 전체 과제의 종료로 읽히지 않도록 했습니다. 구체 설계 요청은 무엇을 왜 만들고 책임·동작·인터페이스·변경 대상이 어떻게 연결되는지까지 이어갑니다.

## [0.16.1] - 2026-10-01

### Fixed

- `project-context`는 목표·쓰기 범위·산출물이 같은 작업과 세션만 재사용하고, 재사용 도구와 근거를 정식 owner에 둡니다.
- `structure-first`는 기존 성능 재현에서 작업량과 단계 시간을 측정하고, 검사 결과의 검증 범위·환경·fixture 한계로 완료를 판정합니다. 배포에서는 기존 인증·설정 owner와 실제 사용자 접근 경로를 확인합니다.
- `source-owner-audit`는 도구 부재·workflow 제한·명시적 접근 거절·연결 실패·인증 미확인을 구분하고 승인 범위의 지원 대안을 확인합니다.

## [0.16.0] - 2026-09-30

### Changed

- 배포 스킬 구성에서 `codex-project-director`를 제거했습니다.

## [0.15.0] - 2026-09-30

### Changed

- `codex-token-discipline`은 비용이 큰 위임이나 반복 위임에 참여하며, 위치를 아는 작은 파일은 바로 읽도록 안내합니다. 위임이 필요한 경우에만 에이전트 수를 제한합니다.
- `project-context`는 작업 진입·재개·문맥 유실 때 필요한 맥락을 복구하고, 연속 작업 중에는 유효한 맥락을 재사용합니다. 범위가 정해진 하위 작업은 부모 task의 인계와 문서 작성자를 활용합니다.

## [0.14.2] - 2026-09-21

### Fixed

- `purpose-first-design`이 자신의 제안이나 검토 통과를 확정 결정의 근거로 삼지 않도록 했습니다. 방향에 딸린 필수 구성까지 포함해 더 단순한 안과 비교하며, 기존 확정 의미와 안전·운영 경계는 유지합니다.
- `source-owner-audit`이 현재 owner 문서의 채택된 요구와 후보, 미확인 사실과 미결 선택을 구분하도록 했습니다. 연결된 계약 상세를 비교하며, 파생 문서의 생략만으로 계약 공백을 만들지 않습니다. 읽기 전용 범위는 유지합니다.
- 이전 태그 이후 main에 반영된 `codex-token-discipline` 사용량 집계 교정을 포함합니다. 이벤트 시각 구간과 모델·effort 귀속을 사용하고, 누락된 시각·모델·fork 경계는 추정하지 않고 미확인으로 보고합니다.

## [0.14.1] - 2026-09-08

### Changed

- 포함된 `codex-token-discipline`이 반복 상태 관찰과 비교에는 기존 도구나 현재 실행 담당자를 사용하도록 명확히 했습니다. 진행 보고는 실행 소유권을 parent에게 넘기지 않으며, 완료·미해결 blocker·범위·acceptance·authority·risk 판단이 필요한 변경만 드러내고 독립적 책임이 있을 때만 별도 observer를 둡니다.

## [0.14.0] - 2026-09-06

### Changed

- `codex-token-discipline`이 출력이 작아도 비용이 큰 실행·재시도와 진행 관측에 자동 참여합니다. 이전 결과에 따라 제한된 다음 실행·관측을 선택하며, 일상적인 테스트 실행 자체는 참여 조건에서 제외합니다.
- 알려진 시간 민감한 선택을 바꿀 수 있는 기존 진행 정보를 추가 대기 전에 확인하도록 했습니다. 유효한 검증 근거의 재사용과 필요한 검증은 유지합니다.

## [0.13.1] - 2026-09-05

### Fixed

- `project-context`가 빈 `DECISIONS.md`를 아직 기록할 결정이 없는 정상 상태로 인정합니다. 빈 로그의 조회·검사와 첫 결정 추가를 지원하며, 불완전한 결정 기록은 계속 검사합니다.
- runtime-shape checker에 `--task-root`를 추가해 일상적인 완료·인계 시 현재 작업만 검사하도록 했습니다. 옵션을 생략하면 기존 저장소 전체 검사를 수행합니다.

## [0.13.0] - 2026-09-04

### Changed

- `purpose-first-design`을 canonical repository와 설치 identity로 완성해 정본 스킬과 Project Legibility bundle의 소유·식별 경로를 일치시켰습니다.
- `purpose-first-design` 자동 참여 범위를 새 기능의 초기 방향, 기존 구현 재사용, 임시 구현 및 그 밖의 결과에 중대한 영향을 주는 열린 제품·구현 계획 선택까지 넓혔습니다. 의미가 정해진 작업과 구체적인 전문 문제는 제외하며, 잠긴 의미와 안전·운영 경계는 보존합니다.

## [0.12.0] - 2026-09-04

### Changed

- 포함된 `purpose-fit-design`을 `purpose-first-design`으로 교체했습니다. 새 스킬은 제품 의미나 구현 계획의 방향이 실질적으로 열려 있을 때 목적, 확정된 결정과 경계, 권한, 근거와 관찰 가능한 성공에서 가장 작은 충분한 방향을 정합니다. 완료 전에는 답변이 새로 만든 불필요한 범위·약속·가정·열린 결정을 줄이되 확정 의미와 필수 안전·운영 복잡성을 보존합니다. 기존 명시 호출은 `$purpose-first-design`으로 바꿔야 합니다.

## [0.11.1] - 2026-08-28

### Changed

- 포함된 `structure-first`에서 책임 주체, 흐름, 완료 조건, 검증에 관한 핵심 판단을 짧은 실행 계약으로 전면 배치했습니다. 공개 입출력, 책임 경계, 비동기·상태 수명주기, 표현 형식, 전환과 경계 검증의 세부 규칙은 적용 조건이 맞을 때만 한 단계 아래의 세부 문서에서 읽습니다. 기존 제품 역할과 자동 선택 조건은 유지합니다.

## [0.11.0] - 2026-08-27

### Changed

- Project Legibility bundle에서 `design-user-interfaces`와 `ui-design-rigor`를 제거했습니다. 두 스킬의 명시 호출에는 직접 successor가 없으며, UI 작업은 일반 요청으로 전달합니다.
- 포함된 `project-context`가 폐기할 실험·브라우저 검증 코드와 실행 산출물은 저장소 밖 격리 위치에서 다루고, 보존할 코드와 증거는 정식 owner에 두도록 계약을 정리했습니다. 휴리스틱 문서 누적 검사기 `check_gardening.py`는 제거하고 정형 구조 검증은 runtime-shape checker에 남겼습니다.
- 포함된 `codex-token-discipline`의 사용량 감사 도구를 token total, cache rate, child share와 tool-output volume 같은 직접 관찰 신호에 집중하도록 단순화했습니다.

### Fixed

- 사용량 감사 도구가 fork된 child rollout에 복제된 ancestor 기록을 child 사용량과 도구 출력에 다시 더하던 중복 집계를 수정했습니다.

## [0.10.0] - 2026-08-26

### Changed

- 포함된 `tighten-docs`를 의미가 정해진 사람이 작성하는 문서의 기본 품질 패스로 확장했습니다. 다른 코드·제품·운영 작업에 딸린 문서 변경과 일상적인 본문 수정·리뷰에도 초안부터 최종 검토까지 참여하며, 제거된 판단이 부정·비교·경고·예외·방어적 근거로 남았는지 반사실로 검사해 현재 정본에서 삭제합니다.
- 포함된 `codex-project-director`가 자신이 만들었거나 명시적으로 인계받은 작업만 제어하고, 작업 식별자와 교체 세대, 다음 사건, 실제 효과 상태를 대조하도록 작업 생명주기를 강화했습니다. 보고나 종료 표시만으로 완료하지 않고 모든 현재 작업과 이전 세대 작업을 안전하게 회수해 소유권을 해제하고 정본 완료 조건을 입증한 뒤 완료합니다.

## [0.9.3] - 2026-08-24

### Changed

- 포함된 `codex-project-director`가 반복 조사·검증, packet 밖 범위 확장이나 acceptance frontier 정체 같은 drift 신호에서만 독립적인 읽기 전용 trajectory review를 사용하도록 보강했습니다. 시간 경과나 정상 진척만으로는 개입하지 않고, reviewer는 구현·테스트·새 요구사항을 맡지 않은 채 `CONTINUE`, `STEER`, `STOP_AND_REPLAN`, `ESCALATE` 중 하나를 자문 증거로 반환합니다. `CONTINUE`에는 침묵하며, 중단·재계획도 기존 담당자의 안전한 중단과 effect state 인계 전에는 재배정하지 않습니다.

## [0.9.2] - 2026-08-24

### Changed

- 포함된 `codex-project-director`가 구현·디버깅·진단·테스트·검증을 직접 수행하지 않고, 기존 산출물·권위 있는 상태·담당자 증거에 대한 범위가 정해진 읽기 전용 조정과 인수 확인만 하도록 실행 소유권을 강화했습니다. 현재 Goal에 필요하고 독립적으로 실행 가능한 lane은 WIP 한도까지 매 scheduling pass에서 병렬 dispatch하며, focus 변경만으로 다른 eligible lane을 중단하지 않습니다.

## [0.9.1] - 2026-08-24

### Fixed

- 제거된 `semantic-boundary-design`을 forbidden skill로 고정하던 검증을 제거했습니다. 현재 제품 구성에서는 제외된 상태를 유지하지만, 향후 근거와 판단에 따른 재도입 가능성까지 validator가 금지하지 않습니다.

## [0.9.0] - 2026-08-24

### Changed

- 고유 효용이 입증되지 않고 `structure-first`와 선택·책임이 겹치던 `semantic-boundary-design`을 제품 구성에서 제거했습니다. 확정된 동일 도메인 의미가 여러 표현에서 달라질 실질적 위험이 있을 때 해석 owner, 허용된 projection·호환 번역과 최초 재해석 경계의 대표 검증을 유지하는 최소 원칙은 `structure-first`의 기존 ownership·verification 계약에 흡수했습니다. 안전한 증거가 없거나 현재 증거가 충돌하면 해당 경계를 미해결로 유지하며, 다른 스킬 이름에 의존하던 라우팅 문구도 자기완결적인 입력 경계로 교체했습니다.

## [0.8.2] - 2026-08-14

### Changed

- 특정 canonical source의 공개 full SHA만 갱신하고 나머지 pin을 보존하는 원격 조립 경로를 추가했습니다. 릴리스는 검토·commit된 입력을 한 `publish` 명령으로 Project Legibility main CI, 같은 SHA의 immutable tag·GitHub Release, publisher catalog pin·CI까지 게시하며, 중단 뒤 같은 명령이 공개된 외부 상태에서 이어갑니다. Candidate branch, 별도 상태 파일과 배포 뒤 작업 기록 대기는 공개 경로에 두지 않습니다.

## [0.8.1] - 2026-08-14

### Changed

- 포함된 `codex-project-director`가 모든 구현과 제품 또는 시스템 변경을 디렉터와 구분되는 사용자 가시 작업자에게 두고, 지속적인 조사·디버깅·테스트도 그 작업자에게 남기도록 실행 소유권을 명확히 했습니다. role, model, tool 또는 작업자 준비 실패를 포함해 dispatch가 거절되거나 불가능해져도 권한이나 소유권은 바뀌지 않으며 디렉터는 실행을 인수하지 않습니다. 관련 capability 또는 준비 조건이 바뀌기 전에는 같은 경로를 재시도하지 않고, 맞는 기존 작업자나 실질적으로 다른 승인 경로를 사용하며, 그렇지 않으면 필요한 준비 사건 또는 결정을 재개 조건으로 기록합니다.

## [0.8.0] - 2026-08-11

### Changed

- 포함된 `tighten-docs`가 의미가 정해진 현재 정본 문서를 만들거나 크게 고치거나 마무리할 때 초안부터 참여하도록 선택 경계를 넓혔습니다. 미해결 제품·정책·설계·구현 의미, 작업 기록, 생성물과 단순 기계 수정은 맡지 않습니다.

## [0.7.3] - 2026-08-11

### Changed

- 포함된 `codex-project-director`가 단순히 안전하고 유용한 일이 남았다는 이유로 범위를 이어가지 않고, 현재 사용자가 승인한 Goal에 필요한 작업이 남아 있을 때만 계속하도록 교정했습니다.

## [0.7.2] - 2026-08-10

### Changed

- 포함된 `project-context`가 재개 전에 목표·현재 상태·재개 지점을 맞추고, 완료된 선택 작업의 인접 다음 일을 새 지시로 승격하지 않고 후보로 유지하도록 교정했습니다. 사용자나 승인된 정식 계획이 선택한 다음 일은 계속 이어갑니다.

## [0.7.1] - 2026-08-03

### Changed

- 포함된 `structure-first`가 국소 작업 중 다른 owner의 증거가 드러나면 가장 작은 관련 단위만 다시 열고, 경계를 소유한 안전한 증거 없이 국소 테스트만으로 작업을 닫지 않도록 보강했습니다. Production이나 전체 end-to-end 검증을 자동 요구하지는 않습니다.

## [0.7.0] - 2026-07-31

### Changed

- 포함된 `codex-project-director`를 `$codex-project-director` 명시 호출로 제한하고, 활성 lane 하나와 가장 가치 높은 다음 행동을 기본으로 삼아 빈 용량을 채우기 위한 작업 확장을 막았습니다.
- 포함된 `codex-token-discipline`이 root와 child의 총비용을 함께 줄이도록 바꾸고, 예측하기 어려운 출력의 실행 전 예산·증거 재사용·단일 agent 기본값을 추가했습니다. 명확한 초과 비용 위험에서는 자동 참여하되 일반 작업은 건너뜁니다.

## [0.6.9] - 2026-07-29

### Changed

- 포함된 `project-context`와 migration 계약을 재개에 필요한 현재 상태·정본 소유권·감사 가능한 이력에 집중하도록 압축하고, 불확실한 legacy 문서를 성급히 reference로 승격하거나 이동하지 않도록 경계를 유지했습니다.
- 포함된 `ui-design-rigor`를 화면 목적과 제품 구조를 보존하는 국소 개선, 실제 근거 수준, 영향 비례 보고에 집중하도록 압축해 보편 checklist와 인접 재설계로의 확장을 줄였습니다.

## [0.6.8] - 2026-07-29

### Changed

- 포함된 `codex-project-director`가 사용자나 정본에 없는 완료 조건을 만들지 않고, 이미 승인된 구현·출시·배포·readback과 독립적으로 실행 가능한 lane을 불필요한 재승인이나 중간 정지 없이 이어가도록 교정했습니다.
- 반복 실패는 실제 stage·class 증거를 먼저 확보하고, 검증 범위는 acceptance claim과 변경 위험에 맞추도록 줄였습니다. 세션 컨텍스트는 비정본 작업 메모리로 취급하며 승인된 정본 인계, stale-context 재도출과 in-flight 변경 소유권을 보존합니다.

## [0.6.7] - 2026-07-28

### Changed

- 포함된 `project-context`가 여러 작업·담당·단계의 구현이나 승인 판정을 바꾸는 공유 해석에 정본 담당자 하나를 두고, task brief와 인계가 그 경로를 재사용하도록 보강했습니다. 재사용 가능한 공유 계약은 `docs/reference/**`와 migration의 `REFERENCE` 분류가 맡습니다.
- 포함된 `codex-project-director`가 필수 완료 관문과 지향 비교 목표를 구분하고, 작업 흐름의 독립적인 승인 결과를 병렬화 조건에 포함하도록 보강했습니다. 리뷰어의 직접 관찰은 완료 주장 반증에 사용하고 원인·수정안은 변경 담당자의 검증 가설로 분류하며, 반복 품질 판본은 현재 승인 기준선과 정본 비교 경로에 따라 판정합니다.

## [0.6.6] - 2026-07-28

### Changed

- 포함된 `codex-project-director`를 권한·사건 기반 감독·검증과 복구의 세 축으로 줄여, 적극적인 감독과 기존 승인 작업 복구를 유지하면서 반복 절차를 제거했습니다.
- 새 저장소·서비스·API를 설계 조언이나 완료 필요성만으로 변경하지 않고, 결과·대상·행동 범위·담당자와 실제 사용자 권한을 확인하도록 보강했습니다. cross-repo 변경은 정본 관계와 기존 연결을 먼저 확인합니다.

## [0.6.5] - 2026-07-28

### Changed

- 포함된 `codex-project-director`가 승인 기록의 결과·영역·효과·담당자가 유지되는 국소 수정과 수정된 판본의 대표 검증을 기존 권한의 연속으로 처리하고, `retry0`은 같은 판본·가정·입력의 무변경 반복만 금지하도록 교정했습니다.
- 작업자의 종료·다음 결정 문구를 그대로 승인 요청으로 올리지 않고 실제 권한 변화를 재분류하며, 사용자에게 묻기 전에 변경된 승인 필드를 밝히도록 보강했습니다. 기존 실행 전 검토와 정확히 한 번 효과는 유지합니다.

## [0.6.4] - 2026-07-27

### Changed

- 포함된 `codex-project-director`가 변경 권한을 사용자 승인 결과·영역·효과·담당자에 고정하고, 새 발견은 현재 담당자에게 남긴 채 승인 밖 변경 제안만 결정 대상으로 올리도록 보강했습니다.
- 감독은 승인된 작업의 다음 사건과 실행 증거를 기준으로 복구하며, 사용자 승인 경로의 직접 증거와 실제 실행 효과로 완료와 실패를 판단하도록 정리했습니다.

## [0.6.3] - 2026-07-27

### Changed

- 포함된 `codex-project-director`가 작업을 나누기 전에 제품 결과를 충분히 해석하고, 별도 작업은 독립적으로 깊어질 수 있는 큰 전문 책임에만 사용하며, 국소 문제와 전문 의견에 방향을 넘기지 않고 실제 제품 완료로 수렴하도록 보강했습니다.
- 안정적인 제품 기준은 기존 제품 정본 또는 `docs/director-charter.md`에, 계속 변하는 현재 행동과 대기는 `docs/director-state.md`에 유지하도록 두 기록 면의 책임을 구분했습니다.

## [0.6.2] - 2026-07-26

### Changed

- 포함된 `codex-project-director`가 지속적인 조사·구현·디버깅을 사용자 가시 작업 세션에 맡기고, 디렉터 내부 에이전트를 제한된 지원·결정·독립 반증으로 한정하도록 보강했습니다. 다른 작업 세션의 자체 위임은 유지합니다.

## [0.6.1] - 2026-07-25

### Changed

- 포함된 `codex-project-director`가 결함 증거와 제안 해법을 분리하고 기존 결정 상향 경계를 적용하며, 사용자 승인 계약값을 정확히 인계하고 교정과 충돌하는 영향 작업만 확인 후 재개하도록 보강했습니다.

## [0.6.0] - 2026-07-25

### Added

- 사용자가 디렉터로 지정한 세션에서 여러 Codex 작업을 하나의 검증된 결과까지 조정하는 `codex-project-director`를 추가했습니다.
- 기존 제품 화면의 읽기 전용 검토, 구조 보존형 개선과 방향이 정해진 구성 요소 구현을 맡는 `ui-design-rigor`를 추가했습니다.

## [0.5.1] - 2026-07-24

### Changed

- bundled `source-owner-audit`가 소스 소유권 근거와 쓰기 권한을 분리하고, owner 확인만으로 실행 범위를 사용자 승인 밖으로 넓히지 않도록 보강했습니다.

## [0.5.0] - 2026-07-23

### Changed

- `purpose-fit-design`은 새 기능, 기존 구현 재사용과 임시 구현의 초기 방향을 목적·제약·근거와 성공 조건에 맞춰 판단하는 간결한 스킬로 정리했습니다.
- `structure-first`는 기능 구현·버그 수정·리팩터링 전반에서 현재 구조 유지, 국소 변경과 구조 개선 중 문제에 맞는 결과를 선택하도록 조정했습니다.
- 위험 징후와 경험칙을 조사 단서로 삼고, 공개 플러그인 설명과 스킬 선택 검증 사례를 새 호출 모델에 맞췄습니다.

## [0.4.1] - 2026-07-18

### Changed

- bundled `structure-first`가 증상이나 결과가 나타난 위치가 아니라 바꾸려는 동작이나 규칙의 실제 책임을 기준으로 가장 작은 current unit을 고르도록 보강했습니다.

## [0.4.0] - 2026-07-16

### Added

- 제품 약속, 스킬 구성 역할과 호출 모델의 정본인 제품 계약을 추가했습니다.

### Changed

- 공개 README와 plugin 설명을 에이전트 변경이 쌓여도 코드 구조, 판단 기준과 작업 맥락을 함께 강화하는 제품 방향으로 다시 구성했습니다.
- 일반적인 기능 변경, 버그 수정, 리팩터링과 작업 재개 요청에서 canonical trigger에 맞는 스킬이 선택되도록 사용 예시와 starter prompt를 갱신했습니다.
- Core practices, 조건부 Gateway, Specialists와 Optional helpers의 제품 역할을 구분하고 개별 스킬의 의미와 trigger는 각 canonical 저장소가 소유하도록 경계를 명시했습니다.
- bundled `purpose-fit-design`이 사용자 정정의 국소·관계·광범위 도달 범위를 구분하고, 영향받지 않은 목적·제약·확인된 owner 경계를 보존하도록 보강했습니다.

## [0.3.2] - 2026-07-15

### Changed

- 공개 README가 긴 저장소 작업에서 얻는 결과, 대표 사용 장면과 plugin 구성을 먼저 보여주도록 정리했습니다.
- bundled `tighten-docs`가 대상의 역할과 독자 결과를 긍정형 최종 문장으로 직접 쓰고, 실제 금지·한계·안전 경계가 있을 때 부정과 대비를 사용하도록 보강했습니다.

## [0.3.1] - 2026-07-15

### Changed

- 운영 화면이 공용 primitive를 page template로 복제하지 않고 핵심 판단과 다음 행동, 위계를 실질적으로 바꾸는 위험·lifecycle 구분에서 구조를 정하도록 bundled `design-user-interfaces`를 보강했습니다.
- 최소 구현 경계가 서로 다른 도메인 의미와 판단 소유자를 보존하고, 문서 정본 소유권이 그 자체로 runtime UX composition을 규정하지 않도록 bundled `structure-first`와 `tighten-docs`를 보강했습니다.

## [0.3.0] - 2026-07-13

### Added

- 새 화면과 큰 재설계에서 사용자 과업, 실제 콘텐츠, 정보 구조, 관련 상태와 렌더 검증을 함께 다루는 `design-user-interfaces`를 추가했습니다.

## [0.2.5] - 2026-07-13

### Changed

- 공개 README와 목록 설명이 확인된 사용자 상황·결과·다음 행동을 먼저 제시하도록 bundled `tighten-docs`를 갱신했습니다.

## [0.2.4] - 2026-07-13

### Changed

- bundled `tighten-docs`가 독립적인 문서 경계, 정본 소유, 조합 라우팅을 구분하도록 갱신했습니다.

## [0.2.3] - 2026-07-13

### Changed

- 공개 문서에서 변경 내역과 각 스킬의 원본 설명으로 바로 이동할 수 있게 경로를 정리했습니다.
- 리팩터링 예제가 기존 동작을 보존하도록 교정하고, 실행되지 않은 테스트를 검증 완료로 표현하지 않도록 고쳤습니다.
- 스킬 유지보수, 편집 승인과 토큰 감사 안내를 실제 실행 범위와 권한 경계에 맞게 다듬었습니다.
- 생성 배포본을 최신 원본 스킬 커밋으로 갱신했습니다.

### Removed

- 현재 운영에 필요하지 않은 GitHub issue와 pull request 양식을 제거했습니다.

## [0.2.2] - 2026-07-12

### Changed

- 플러그인과 canonical 스킬 설명을 내부 구조보다 사용자가 얻는 결과가 먼저 보이도록 다시 썼습니다.
- bundle과 marketplace가 개별 스킬 목적을 재서술하지 않고 canonical 저장소로 안내하도록 설명 소유권을 정리했습니다.
- 개선 제안과 버그 양식에서 maintainer용 용어와 판단 항목을 제거했습니다.

## [0.2.1] - 2026-07-11

### Changed

- README와 plugin 카드에서 현재 스킬·저장소 개수를 중복해 적지 않도록 정리했습니다.
- Architecture, contribution guide와 GitHub 양식의 표현을 더 짧고 명확하게 다듬었습니다.

## [0.2.0] - 2026-07-11

### Changed

- 공개 설치 좌표를 publisher marketplace의 `project-legibility@perhapsspy`로 변경했습니다.
- Plugin 카드 설명과 starter prompt를 구체적인 사용 문장으로 다시 썼습니다.
- Project Legibility release와 publisher catalog의 검증·공개 절차를 분리했습니다.

### Removed

- 제품 저장소가 직접 소유하던 단일 plugin marketplace를 제거했습니다.

## [0.1.0] - 2026-07-11

### Added

- 독립적으로 관리되는 canonical 저장소의 스킬을 하나의 skills-only Codex plugin으로 배포했습니다.
- `project-context`와 `structure-first`를 중심으로 작업 재개와 코드 변경 흐름을 다루도록 구성했습니다.
- full commit SHA를 기록하는 `sources.lock.json`과 self-contained generated skill snapshot을 추가했습니다.
- local, remote와 offline source/snapshot 검증을 위한 sync workflow를 추가했습니다.
- 세 가지 project-level starter prompt와 marketplace metadata를 추가했습니다.
- 한국어·영어 README, architecture와 contribution guide를 추가했습니다.

### Scope

- v0.1에는 MCP server, app, hook, lifecycle automation과 umbrella skill이 없습니다.

[Unreleased]: https://github.com/perhapsspy/project-legibility/compare/v0.21.0...HEAD
[0.21.0]: https://github.com/perhapsspy/project-legibility/compare/v0.20.5...v0.21.0
[0.12.0]: https://github.com/perhapsspy/project-legibility/compare/v0.11.1...v0.12.0
[0.11.1]: https://github.com/perhapsspy/project-legibility/compare/v0.11.0...v0.11.1
[0.11.0]: https://github.com/perhapsspy/project-legibility/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/perhapsspy/project-legibility/compare/v0.9.3...v0.10.0
[0.9.3]: https://github.com/perhapsspy/project-legibility/compare/v0.9.2...v0.9.3
[0.8.0]: https://github.com/perhapsspy/project-legibility/compare/v0.7.3...v0.8.0
[0.7.0]: https://github.com/perhapsspy/project-legibility/compare/v0.6.9...v0.7.0
[0.6.9]: https://github.com/perhapsspy/project-legibility/compare/v0.6.8...v0.6.9
[0.6.8]: https://github.com/perhapsspy/project-legibility/compare/v0.6.7...v0.6.8
[0.6.7]: https://github.com/perhapsspy/project-legibility/compare/v0.6.6...v0.6.7
[0.6.6]: https://github.com/perhapsspy/project-legibility/compare/v0.6.5...v0.6.6
[0.6.5]: https://github.com/perhapsspy/project-legibility/compare/v0.6.4...v0.6.5
[0.6.4]: https://github.com/perhapsspy/project-legibility/compare/v0.6.3...v0.6.4
[0.6.3]: https://github.com/perhapsspy/project-legibility/compare/v0.6.2...v0.6.3
[0.6.2]: https://github.com/perhapsspy/project-legibility/compare/v0.6.1...v0.6.2
[0.6.1]: https://github.com/perhapsspy/project-legibility/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/perhapsspy/project-legibility/compare/v0.5.1...v0.6.0
[0.5.1]: https://github.com/perhapsspy/project-legibility/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/perhapsspy/project-legibility/compare/v0.4.1...v0.5.0
[0.4.1]: https://github.com/perhapsspy/project-legibility/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/perhapsspy/project-legibility/compare/v0.3.2...v0.4.0
[0.3.2]: https://github.com/perhapsspy/project-legibility/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/perhapsspy/project-legibility/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.3.0
[0.2.5]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.2.5
[0.2.4]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.2.4
[0.2.3]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.2.3
[0.2.2]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.2.2
[0.2.1]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.2.1
[0.2.0]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.2.0
[0.1.0]: https://github.com/perhapsspy/project-legibility/releases/tag/v0.1.0
