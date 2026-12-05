## Workspace

Config items named in capitals (`INTEGRATION_BRANCH`, `AUTONOMY`, …) are attached to this step: read them with `get_config_item`. A value of `unset` means "not configured" — follow the rule written for that case, never guess a value.

The repository is cloned under `/workspace/repo/`. Read `AGENTS.md` at its root before anything else (`CLAUDE.md` when there is no `AGENTS.md`). It is binding, and it holds the repository contract this pipeline runs on: `## Commands` (setup, fast checks, local e2e, regenerate), `## Testing strategy`, `## Merge rules`, `## Guardrails` and `## Review checklist`. A section that is missing is a gap to name in your comment, not a reason to stop.