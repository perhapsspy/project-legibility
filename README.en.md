<p align="center">
  <img src="plugins/project-legibility/assets/icon.svg" width="96" alt="Project Legibility icon">
</p>

# Project Legibility

[한국어](README.md)

**Projects that stay changeable at agent speed.**

Project Legibility is a skills plugin that helps Codex and Claude Code understand a project, make appropriate changes, and carry work forward. It keeps project structure, decision rationale, and working context clear as changes accumulate.

## Install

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

## Use

Start a new task after installation and request feature work, bug fixes, reviews, refactoring, or documentation cleanup as usual. The agent selects the skills appropriate to the task. To select one explicitly, use `$project-legibility:<skill-name>` in Codex or `/project-legibility:<skill-name>` in Claude Code.

For projects that continue across sessions, you can add an instruction like the following to `AGENTS.md`:

```md
- For work that spans sessions or agents, use project-legibility:project-context.
```

When using `CLAUDE.md` in Claude Code, import shared instructions with `@AGENTS.md`.

## Included skills

| Skill | Role |
|---|---|
| [structure-first](https://github.com/perhapsspy/structure-first) | Keep changing code flows, responsibilities, and boundaries understandable and verifiable. |
| [design-review](https://github.com/perhapsspy/design-review) | Choose consequential design directions and review outcomes against their purpose. |
| [source-audit](https://github.com/perhapsspy/source-audit) | Investigate authoritative sources, direct consumers, and discrepancies in actual behavior. |
| [test-design](https://github.com/perhapsspy/test-design) | Design and refine tests to reliably catch meaningful regressions. |
| [interactive-state-flow](https://github.com/perhapsspy/interactive-state-flow) | Maintain responsiveness and consistent state in interactive flows. |
| [project-context](https://github.com/perhapsspy/project-context) | Preserve objectives, decisions, and verification state so work can continue in the repository. |
| [project-tracking](https://github.com/perhapsspy/project-tracking) | Keep existing issue trackers aligned with actual work and verified outcomes. |
| [project-context-migration](https://github.com/perhapsspy/project-context/tree/main/skills/project-context-migration) | Consolidate scattered working context into the project-context structure. |
| [tighten-docs](https://github.com/perhapsspy/tighten-docs) | Draft and refine documentation for accurate reader understanding and use. |
| [agents-md-editor](https://github.com/perhapsspy/agents-md-editor) | Keep always-read agent instructions small and durable. |
| [agent-cost-efficiency](https://github.com/perhapsspy/agent-cost-efficiency) | Reduce avoidable agent costs while preserving required quality and verification. |

See the source repositories for individual usage and the [product contract](docs/PRODUCT.en.md) for composition and skill selection.

## Update and remove

Use the plugin management features of your client to update or remove the plugin. Start a new task after updating to use refreshed skills.

## Development

Skills are maintained in their source repositories. Project Legibility pins verified commits and publishes them together for both clients.

- [Assembly architecture](docs/ARCHITECTURE.en.md)
- [Release runbook](docs/runbooks/release.md)
- [Changelog](CHANGELOG.en.md)

## License

[MIT](LICENSE)
