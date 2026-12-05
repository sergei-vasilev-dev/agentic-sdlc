# Agentic SDLC

**A trunk-based delivery pipeline for [Aixle Flow](https://flow.aixle.com), run by agents, gated by CI, verified in a real browser.**

Put a card in Backlog. Agents write the tech design, draw the missing screens, implement with tests, wait for CI without holding a machine, review the diff adversarially, merge on green, deploy, and walk every acceptance criterion on staging with a screenshot behind each. People step in for four things only: a legal or security call, a credential, an irreversible action, and a stuck pipeline.

Install it from the Flow template catalog as **`sergei-vasilev-dev/agentic-sdlc`**, then follow [SETUP](catalog/SETUP.md).

```mermaid
flowchart LR
    B[Backlog] -->|Planner releases<br/>independent cards| TD[Tech Design]
    TD -->|missing screens| D[Design]
    TD -->|nothing to draw| I[Implementation]
    D --> DR([Design Review<br/>human])
    DR -->|design_approved| I
    I -->|PR + CI gate| CI[CI check]
    CI -->|green| CR[Code Review]
    CI -->|red / conflict| I
    CR -->|clean| L[Landing]
    CR -->|blocking| I
    L -->|merged on green main,<br/>gate on deploy| V[Verify]
    V -->|accepted| A[Accepted]
    V -->|rejected: fix-forward PR| I
    V -.->|hand-run step| AD([After Deploy<br/>human])
    AD -.->|ops_done| V
    MR{{main turned red}} -.->|webhook| MRI[Main Red Intake] -.-> I
```

## Why this one

- **It is measured, not imagined.** It grew out of a production project of more than 700 cards with up to eight agent sessions working one repository in parallel. Nearly every rule is there because its absence once cost real runs, conflicts or a red main — the [field notes](docs/field-notes.md) list each one with the number that justified it.
- **Nobody waits by polling.** CI, deploys and syncs are awaited through Flow gates: the session ends, and the next stage starts when the run completes. Workers do work, not sleep.
- **Red main is a first-class event.** A webhook turns the first red run into one work order; every other card waits behind it instead of being sent back for a failure it did not cause.
- **The planner thinks in files.** It releases only cards with no dependency path and no shared file between them, under a work-in-flight cap and an open-PR cap, ranks by what each card unblocks, and never holds finished work for a collision.
- **Autonomy is a dial.** `autonomous`, `balanced` or `conservative` decides who settles product questions and whether a person approves merges. The four human gates hold in every mode.
- **Stack-agnostic by contract.** Agents learn your stack from `AGENTS.md`, and Repo Bootstrap fills it in from your own CI and manifests.
- **Acceptance is a browser walk, not a green build.** Verify sets up data through the UI, screenshots every criterion, checks isolation between accounts, and compares every changed screen with its reference at three widths.

## Tested on a clean install

Installed from the catalog package on a fresh self-hosted Flow, pointed at an empty demo repository with a PRD and a staging deploy, and left to run on Claude Code:
- **Repo Bootstrap** read the repository's CI and manifests and opened a PR with a filled-in `AGENTS.md`, the red-main notifier, the conflict marker and the staging sync. **Plan Bootstrap** turned the PRD into 4 epics and 6 stories with an acyclic graph, and merged its own PR.
- **Six cards reached Accepted** through every stage, including a story that went through Design, a person's `design_approved` with a correction, and Verify confirming the correction on staging. Two of the six were follow-ups the pipeline filed against itself: Verify found a real cached-page bug after sign-out, and the next cycle fixed it.
- **Release Check** ran twelve steps in four parallel lanes and came back GREEN, with a baseline for the next run.
- 8 pull requests merged, 47 workflow runs, none failed.

## Why trunk-based

Stories are merged into the integration branch once, after review and green CI, and accepted on staging afterwards. Staging is always "main as it will ship". The long version, with the staging-first alternative it replaced, is in [docs/why-trunk.md](docs/why-trunk.md).

## What goes where in your repository

| Path | Config item | Who writes it | Who reads it |
|---|---|---|---|
| `AGENTS.md` | — | you, with Repo Bootstrap | every stage |
| `.gitattributes` | — | Repo Bootstrap | git, Land, Implementation |
| `.github/workflows/flow-red-notify.yml` | — | Repo Bootstrap | GitHub → Main Red Intake |
| `.github/workflows/pr-conflict-marker.yml` | — | Repo Bootstrap | CI Check |
| `.github/workflows/sync-to-staging.yml` | `STAGING_SYNC_WORKFLOW` | Repo Bootstrap | Land, Verify |
| `docs/product/PRD.md` | `SPEC_PATH` | you; amended only by Scope Change | Tech Design, Scope Change, Verify |
| `docs/planning/epics.md` | `PLANNING_DIR` | Plan Bootstrap, Scope Change | Planner, Tech Design |
| `docs/planning/story-dependency-graph.md` | `PLANNING_DIR` | Plan Bootstrap, Scope Change | Planner |
| `docs/planning/sprint-status.yaml` | `PLANNING_DIR` | Verify only (`done`) | Planner, Progress Report |
| `docs/planning/open-questions.md` | `PLANNING_DIR` | you, Scope Change | every stage that decides |
| `docs/design/DESIGN.md` | `DESIGN_DOC` | you | Tech Design, Design, Code Review, Verify |
| `docs/design/decisions.md` | `DESIGN_DOC` | Implementation (union-merged) | Design, Code Review |
| `docs/stories/<key>.md` | `STORY_SPECS_DIR` | Implementation | people, later stories |
| `docs/qa/release-checklist.yaml` | `QA_CHECKLIST_PATH` | you | Release Check |

Every path is configurable, and only `AGENTS.md` and the CI workflows are required. The full formats are in [docs/repository-contract.md](docs/repository-contract.md), and ready-to-copy files are in [`repo-kit/`](repo-kit).

## Documentation

- [How it works](docs/how-it-works.md) — columns, stages, the comment protocol, gates, the decision policy.
- [Why trunk-based](docs/why-trunk.md)
- [Repository contract](docs/repository-contract.md) — every file the pipeline reads or writes, with its format.
- [Configuration](docs/configuration.md) — every config item.
- [Field notes](docs/field-notes.md) — the incidents behind the rules.

## Repository layout

```
template/manifest.yaml   board, agents, tools, workflows, triggers, config items
template/prompts/        one markdown file per step
template/shared/         blocks every step includes (decision policy, gates, red main, …)
repo-kit/                files Repo Bootstrap installs in your repository
catalog/                 README and SETUP shown in the Flow catalog
build.py                 renders dist/<namespace>/<slug>/ for the catalog
```

## Contributing

Edit the prompts as markdown, not the generated YAML. `uv run build.py` renders `dist/sergei-vasilev-dev/agentic-sdlc/`, checks every reference (agents, columns, steps, MCP servers, assets, config items), and reports names that look like config items but are not. Run the catalog's `bin/validate` on the result before a pull request to [AixleHQ/flow-templates](https://github.com/AixleHQ/flow-templates), and raise `version` in `template/manifest.yaml` for every published change.

A new rule earns its place with an incident: say in the pull request what went wrong without it, and how often.

## License

[Apache-2.0](LICENSE)
