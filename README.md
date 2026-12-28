<p align="center">
  <img src="plugins/project-legibility/assets/icon.svg" width="96" alt="Project Legibility 아이콘">
</p>

# Project Legibility

[English](README.en.md)

**에이전트의 속도에서도 계속 고칠 수 있는 프로젝트.**

Project Legibility는 Codex와 Claude Code가 프로젝트를 이해하고, 적절한 변경을 만들고, 이후 작업까지 이어갈 수 있도록 돕는 스킬 플러그인입니다. 변경이 쌓여도 프로젝트의 구조와 판단 근거, 작업 맥락을 명료하게 유지합니다.

## 설치

### Codex

```bash
codex plugin marketplace add perhapsspy/codex-plugins
codex plugin add project-legibility@perhapsspy
```

### Claude Code

```bash
claude plugin marketplace add perhapsspy/codex-plugins
claude plugin install project-legibility@perhapsspy
```

## 사용

설치 후 새 작업에서 평소처럼 기능 구현, 버그 수정, 검토, 리팩터링, 문서 정리 등을 요청하면 됩니다. 에이전트는 작업에 필요한 스킬을 선택합니다. 직접 선택하려면 Codex에서 `$project-legibility:<스킬명>`, Claude Code에서 `/project-legibility:<스킬명>` 형식으로 호출합니다.

여러 세션에서 작업을 이어가는 프로젝트라면 `AGENTS.md`에 다음과 같은 지침을 추가할 수 있습니다.

```md
- 여러 세션이나 에이전트가 참여하는 작업에는 project-legibility:project-context를 사용한다.
```

Claude Code에서 `CLAUDE.md`를 사용하는 경우 `@AGENTS.md`로 공통 지침을 가져올 수 있습니다.

## 포함된 스킬

| 스킬 | 역할 |
|---|---|
| [structure-first](https://github.com/perhapsspy/structure-first) | 변경되는 코드의 흐름, 책임과 경계를 이해하고 검증하기 쉽게 정리합니다. |
| [design-review](https://github.com/perhapsspy/design-review) | 중요한 설계 방향을 정하고 결과가 목적에 부합하는지 검토합니다. |
| [source-audit](https://github.com/perhapsspy/source-audit) | 현재 정본과 직접 소비자, 실제 동작의 차이를 조사합니다. |
| [test-design](https://github.com/perhapsspy/test-design) | 유의미한 회귀를 신뢰성 있게 검증하도록 테스트를 설계하고 정리합니다. |
| [interactive-state-flow](https://github.com/perhapsspy/interactive-state-flow) | 상호작용의 응답성과 상태의 일관성을 유지합니다. |
| [project-context](https://github.com/perhapsspy/project-context) | 작업 목표, 결정과 검증 상태를 저장소에 남겨 작업을 이어갑니다. |
| [project-tracking](https://github.com/perhapsspy/project-tracking) | 기존 이슈 트래커를 실제 작업과 검증 결과에 맞춰 유지합니다. |
| [project-context-migration](https://github.com/perhapsspy/project-context/tree/main/skills/project-context-migration) | 흩어진 작업 맥락을 project-context 구조로 정리합니다. |
| [tighten-docs](https://github.com/perhapsspy/tighten-docs) | 독자가 내용을 명확히 이해하고 활용하도록 문서를 작성하고 정리합니다. |
| [agents-md-editor](https://github.com/perhapsspy/agents-md-editor) | 에이전트가 항상 읽는 지침을 작고 오래 유효하게 유지합니다. |
| [agent-cost-efficiency](https://github.com/perhapsspy/agent-cost-efficiency) | 필요한 품질과 검증을 유지하며 불필요한 에이전트 비용을 줄입니다. |

각 스킬의 자세한 사용법은 원본 저장소에서, 전체 구성과 선택 원칙은 [제품 계약](docs/PRODUCT.md)에서 확인할 수 있습니다.

## 업데이트와 제거

각 클라이언트의 플러그인 관리 기능으로 갱신하거나 제거합니다. 갱신 후 새 작업에서 최신 스킬을 사용합니다.

## 개발

개별 스킬은 원본 저장소에서 관리하며, Project Legibility는 검증된 커밋을 고정해 두 클라이언트에 함께 배포합니다.

- [조립 구조](docs/ARCHITECTURE.md)
- [릴리스 런북](docs/runbooks/release.md)
- [변경 이력](CHANGELOG.md)

## 라이선스

[MIT](LICENSE)
