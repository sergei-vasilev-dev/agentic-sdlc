# Repository contract

The pipeline knows nothing about your stack. Everything it needs to know, it reads from files in the repository. Repo Bootstrap installs them through one PR; the copies in [`repo-kit/`](../repo-kit) are the same files.

## Required

### `AGENTS.md`

Every step reads it first (`CLAUDE.md` when there is no `AGENTS.md`). Agents find sections by their headings, so keep the headings:

| Heading | Used by | Content |
|---|---|---|
| `## Commands` → `### Setup` | Implementation, Repo Bootstrap | install in a fresh container with no Docker |
| `### Fast checks` | Implementation | per area: paths → commands on the changed files, within memory limits; run before every push |
| `### Local e2e` | Implementation | how to run a few browser specs locally, and what each exit code means; or `none` |
| `### Regenerate` | Implementation, Land | generated files and the command that regenerates them on a merge result |
| `### Full suite` | reference | what CI runs; the required PR check |
| `## Testing strategy` | Tech Design, Implementation, Code Review | which test level proves what |
| `## Merge rules` | Planner, Implementation, Land | union-merged files, generated files, migration directories |
| `## Guardrails` | Code Review (blocking) | rules a change must never break |
| `## Review checklist` | Code Review (blocking) | stack-specific blocking findings |
| `## UI rules` | Tech Design, Design | where the design rules and shared components live |

The container has about 4 GiB of memory and one out-of-memory kill ends the session: fast checks scope to changed files, run one at a time, and never lint the whole repository.

Parallelism is decided by files. The Planner releases two stories together only when they edit no file in common, so a repository with one shared test file, one routes file or one stylesheet that every story touches runs one story at a time. Split such files by module or feature and the pipeline widens on its own.

### CI workflows

- A required PR check named `CI_CHECK_NAME`.
- One or more workflows whose push runs on the integration branch decide whether main is green (`MAIN_CI_WORKFLOWS`).
- A staging deploy workflow (`STAGING_DEPLOY_WORKFLOW`) with a `workflow_dispatch` trigger.
- `flow-red-notify.yml` — calls the Main Red Intake webhook (`FLOW_WEBHOOK_URL`, `FLOW_WEBHOOK_TOKEN`) on `main_red` and `nightly_red`.
- `pr-conflict-marker.yml` — posts a failing `merge-conflict` check on a PR that no longer merges, because GitHub starts no CI on it and the gate would otherwise wait for nothing.
- `sync-to-staging.yml` — when staging deploys from its own branch: merges the integration branch into it, refuses when staging holds content main lacks, and dispatches the deploy when its push did not start one.

## Optional, recommended

| File | Config item | Format |
|---|---|---|
| `docs/product/PRD.md` | `SPEC_PATH` | requirements with stable ids (`FR-n`, `NFR-n`), out-of-scope list; amended only by Scope Change |
| `docs/planning/epics.md` | `PLANNING_DIR` | stories `E.S` with Given/When/Then criteria, `Realises`, `Depends on`, `Gated by`, `Data source`, `Screens` |
| `docs/planning/story-dependency-graph.md` | `PLANNING_DIR` | a fenced `csv` block `story,depends_on,cross_epic`, one row per edge; waves, critical path, keystones |
| `docs/planning/sprint-status.yaml` | `PLANNING_DIR` | `last_updated` and `development_status:` with `epic-N` and `<E>-<S>-<slug>` keys; values `backlog` or `done`; written only by Verify |
| `docs/planning/open-questions.md` | `PLANNING_DIR` | a register `Q-n` with status, the stories it gates, and the answer |
| `docs/design/DESIGN.md` | `DESIGN_DOC` | Tokens, Layouts, Components, Patterns, Copy and formats, Accessibility, Known defects, Screens by route |
| `docs/design/decisions.md` | next to `DESIGN_DOC` | one decision per line, newest first; `merge=union` |
| `docs/stories/<key>.md` | `STORY_SPECS_DIR` | the story's `tech_design`, committed by Implementation |
| `docs/qa/release-checklist.yaml` | `QA_CHECKLIST_PATH` | `roles:` (login and password config item names, sign-in path, landing path) and `cases:` (id, title, suite, lane, serial, role, priority, precondition, steps, expected, data) |

Without a plan, set `PLANNING_DIR` to `unset`: the board is the plan, and dependencies are written on cards as `Waits on #N`.

## Who writes what

- Story branches never touch `sprint-status.yaml`. In-flight state lives on the board; only Verify writes `done`, on the integration branch, after acceptance.
- Only Scope Change edits the spec, the epics and the graph.
- Generated files are never resolved by hand: they are regenerated on the merge result.
- Union-merged files are appended to, one line per entry, never edited in place.
