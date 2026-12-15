<p align="center">
  <img src="plugins/project-legibility/assets/icon.svg" width="96" alt="Project Legibility icon">
</p>

# Project Legibility

[한국어](README.md)

**Projects that stay changeable at agent speed.**

Project Legibility is a skills plugin that helps Codex and Claude Code strengthen project structure, decision criteria, and working context while changing the code.

- **Code:** Keep primary flows and responsibilities legible as changes accumulate.
- **Decisions:** Keep behavior aligned with user purpose and design criteria by making ownership of meaning explicit.
- **Context:** Carry rationale, verification state, and next actions across sessions and agents.

## Install

### Codex

```bash
codex plugin marketplace add perhapsspy/codex-plugins
codex plugin add project-legibility@perhapsspy
```

Start a new task after installation. Codex selects skills that match the problem expressed in the request.

### Claude Code

```bash
claude plugin marketplace add perhapsspy/codex-plugins
claude plugin install project-legibility@perhapsspy
```

Both clients use the same skills. In Claude Code, an explicit invocation is `/project-legibility:project-context`. During local development, `/reload-plugins` loads saved changes.

Check the installation with `claude plugin details project-legibility`. For local development, load the package from the repository root with `claude --plugin-dir ./plugins/project-legibility`.

## Ask for the work as usual

### Change a feature

```text
Implement this feature and verify that existing behavior still works.
```

### Fix a bug

```text
Find out why this bug happens and fix it.
```

### Refactor code

```text
Restructure this code so it is easier to read and change.
```

### Resume interrupted work

```text
Find the work in progress in this repository and continue it.
```

Ask for feature work, bug fixes, refactoring, design, UI, documentation cleanup, and long-running work as usual. Project Legibility brings the code structure, decision criteria, and working context each task needs.

## Set up a long-running repository

For a repository that will continue across sessions or agents, add this line to `AGENTS.md`:

```md
- For work that spans sessions or agents, use `project-legibility:project-context` to keep the current objective, decisions, verification state, and next actions in the repository.
```

If Claude Code already loads a `CLAUDE.md`, import the shared instructions there with `@AGENTS.md`. Otherwise, supported current Claude Code versions can load `AGENTS.md` directly; confirm it appears in `/memory`.

After that, ask for work normally. `project-context` keeps the current objective, decision rationale, verification state, and next action available in the repository.

## Included skills

Two core practices are joined by purpose-first direction setting, specialists for specific project problems, and separate operational or adoption helpers. See the [skill composition model](docs/PRODUCT.en.md) for their roles and selection, and the linked source repositories for detailed usage.

### Core practices

- [`structure-first`](https://github.com/perhapsspy/structure-first): Keep code changes that reshape flow, state, responsibility, composition, or boundary contracts readable and verifiable, with settled meaning and translation boundaries owned once across representations.
- [`project-context`](https://github.com/perhapsspy/project-context): Preserve the objectives, decisions, current state, and next actions of long-running work in the repository across sessions and agents.

### Purpose-first direction

- [`purpose-first-design`](https://github.com/perhapsspy/purpose-first-design): Choose a materially open product or implementation direction, or reassess whether an existing direction still serves its purpose. Preserve locked boundaries and reduce unnecessary scope or commitments introduced by the answer.

### Outcome review

- [`critical-review`](https://github.com/perhapsspy/critical-review): When asked to review code, plans, designs, or related artifacts, assess purpose fulfillment, sufficiency, and excess using evidence and counterexamples, and challenge the findings themselves.

In Codex, invoke it explicitly with `$project-legibility:critical-review Check whether this code fulfills the original requirements`.

### Specialists for specific problems

- [`source-owner-audit`](https://github.com/perhapsspy/source-owner-audit): Read current evidence to determine what to follow, what differs, and which decisions remain open.
- [`interactive-state-flow`](https://github.com/perhapsspy/interactive-state-flow): Keep complex interactions responsive, with the latest user intent governing state as asynchronous results arrive.
- [`tighten-docs`](https://github.com/perhapsspy/tighten-docs): Apply a quality pass from first draft through final review to settled human-authored documentation, clarifying current guidance and reader routes while removing traces of rejected decisions.
- [`agents-md-editor`](https://github.com/perhapsspy/agents-md-editor): Keep always-read files such as `AGENTS.md` small, durable, and actionable as startup instructions.

### Optional operational and adoption helpers

- [`project-supervision`](https://github.com/perhapsspy/project-supervision) — In development builds, explicitly invoke `$project-legibility:project-supervision` in Codex to coordinate multiple tasks on one board, verify starts and outcomes, and identify when blocked work can resume.
- [`agent-cost-efficiency`](https://github.com/perhapsspy/agent-cost-efficiency): Reduce avoidable reading, output, execution, observation, and delegation cost while preserving required verification and result quality.
- [`project-context-migration`](https://github.com/perhapsspy/project-context): Audit an existing repository with scattered working context and move only the necessary material into the `project-context` structure.

## Update and remove

The Codex app manages updates for installed plugins. Published versions arrive through the app's plugin update lifecycle; start a new task after the update to use the refreshed skills.

```bash
# Remove the plugin
codex plugin remove project-legibility@perhapsspy
```

To remove the marketplace registration as well, remove every installed perhapsspy plugin first and then run `codex plugin marketplace remove perhapsspy`.

## Development

Each skill is maintained in the repository linked above, while this repository pins the commits released together. See [PRODUCT](docs/PRODUCT.en.md) for product composition, [Architecture](docs/ARCHITECTURE.en.md) for assembly, and the [CHANGELOG](CHANGELOG.en.md) for public release history.

Edit shared plugin metadata in `plugins/project-legibility/plugin.json`, then run `python3 scripts/sync_plugin_metadata.py write`. The `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json` files are generated. `python3 scripts/validate_bundle.py` checks that both match the common identity, version, and shared skill directory.

For Codex, install the generated bundle before publication by running these commands from the repository root:

```bash
codex plugin marketplace add .
codex plugin add project-legibility@project-legibility-local
```

This local marketplace uses `plugins/project-legibility` as its source. If the published plugin is also installed, disable `project-legibility@perhapsspy` in Codex's plugin settings and keep only the local installation enabled to avoid duplicates. Reverse their enabled states to return to the published installation. The public source pin and release remain separate.

## License

[MIT](LICENSE)
