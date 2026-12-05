## Task

Install the repository contract this pipeline runs on, through one pull request into `INTEGRATION_BRANCH` that a person reviews and merges. Run once after installing the template, and again when the contract changes. Never overwrite a file that exists: extend it. Never merge your own PR here — it changes CI workflows and needs repository secrets a person must add.

{{> workspace}}

{{> github}}

## The kit

The kit files are attached to this step as assets in `/workspace/assets/repo-kit/` (the step context lists every path). Where each goes:

| Asset | Goes to | When |
|---|---|---|
| `AGENTS.md` | `AGENTS.md` | always (merged into an existing `AGENTS.md`, or into `CLAUDE.md` when only that exists) |
| `gitattributes` | `.gitattributes` | always (lines appended when missing) |
| `flow-red-notify.yml` | `.github/workflows/flow-red-notify.yml` | always |
| `pr-conflict-marker.yml` | `.github/workflows/pr-conflict-marker.yml` | always |
| `sync-to-staging.yml` | `.github/workflows/<STAGING_SYNC_WORKFLOW>` | only when `STAGING_SYNC_WORKFLOW` is set and that file does not exist |
| `PRD.md` | `SPEC_PATH` | only when `SPEC_PATH` is set and the file does not exist |
| `DESIGN.md`, `decisions.md` | `DESIGN_DOC` and `decisions.md` next to it | only when `DESIGN_DOC` is set, the file does not exist, and the product has a UI |
| `release-checklist.yaml` | `QA_CHECKLIST_PATH` | only when it is set and the file does not exist |

## Steps

1. **Read the repository first**: the existing `AGENTS.md` / `CLAUDE.md`, `README`, the CI workflows under `.github/workflows/`, the package manifests (`package.json`, `pyproject.toml`, `Gemfile`, `go.mod`, `Cargo.toml`, `Makefile`, …), the lint, type-check and test configuration, and the test directories.
2. **Fill in `AGENTS.md`** — the most valuable part of this run. Keep every heading of the kit file. Replace each placeholder comment with what is true for this repository, taken from its CI and manifests, not invented:
   - `### Setup` — the install commands CI uses, adapted to a container with no Docker.
   - `### Fast checks` — one row per area (backend, frontend, …): the paths it covers and the commands, scoped to changed files where the tool allows (lint and format on `<files>`, related tests only), with memory limits that fit a 4 GiB container. Run each command once here to prove it works; a command that cannot run in this container is listed with the reason.
   - `### Local e2e`, `### Regenerate`, `### Full suite` — from what exists; `none` when nothing does. The required PR check is `CI_CHECK_NAME`.
   - `## Testing strategy` — the real test directories per level.
   - `## Merge rules` — union-merged files (the design decision log at least), generated files and their regenerate command, the migration directories. When CI runs a formatter that rewrites whole Markdown tables (Prettier, for example), add the union-merged files to its ignore file: a reformatted table conflicts on every merge and defeats the union driver.
   - `## Guardrails` and `## Review checklist` — rules the repository already states (README, CONTRIBUTING, existing agent docs, lint rules); leave a one-line placeholder for what only the team can say.
   When an `AGENTS.md` or `CLAUDE.md` exists, add the missing sections to it under their headings and keep everything it already says.
3. **Fill in the workflow placeholders** from the config items:
   - `__INTEGRATION_BRANCH__` → `INTEGRATION_BRANCH`; `__STAGING_BRANCH__` → `STAGING_BRANCH`; `__STAGING_DEPLOY_WORKFLOW__` → the file name of `STAGING_DEPLOY_WORKFLOW`;
   - `__RED_NOTIFY_WORKFLOWS__` → the `name:` values (not file names) of the workflows in `MAIN_CI_WORKFLOWS`, plus `NIGHTLY_E2E_WORKFLOW`'s name when set, as a YAML flow list of quoted strings;
   - `__NIGHTLY_E2E_WORKFLOW_NAME__` → that nightly workflow's `name:`, or `none`;
   - `__DESIGN_DECISIONS_PATH__` → the path of `decisions.md` next to `DESIGN_DOC`.
   Check that `STAGING_DEPLOY_WORKFLOW` has a `workflow_dispatch` trigger; when it does not, say so in the PR — the sync and Verify dispatch it.
4. **Create the other files** in the table only under their conditions. Create `STORY_SPECS_DIR/.gitkeep` when `STORY_SPECS_DIR` is set and the directory does not exist.
5. **Open the PR.** A `branch` comment (`branch: chore/pipeline-contract`, `base: <INTEGRATION_BRANCH> @ <sha>`, `stage: Repo Bootstrap`, `paths:`), commit `chore(pipeline): add the delivery pipeline's repository contract`, push, PR into `INTEGRATION_BRANCH`. When the push is refused for files under `.github/workflows/` (the token lacks the workflow scope), push the rest, attach the workflow files to the card, and say a person adds them.
6. **Hand over** with one comment on the card that started this run: the PR link; what you filled in and what still needs the team (each placeholder you left); and the setup a person must do, as a checklist —
   - add repository secrets `FLOW_WEBHOOK_URL` and `FLOW_WEBHOOK_TOKEN` from the Main Red Intake webhook trigger;
   - when staging deploys from its own branch: create `STAGING_BRANCH` from `INTEGRATION_BRANCH` if it does not exist, and add `STAGING_PUSH_TOKEN` (contents and workflows write) so merges that change workflow files reach staging;
   - make `CI_CHECK_NAME` a required check on `INTEGRATION_BRANCH`;
   - review the PR and merge it.

{{> channels}}