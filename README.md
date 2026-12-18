# Agentic SDLC

**A trunk-based delivery pipeline for [Aixle Flow](https://flow.aixle.com). Agents plan, build, review and merge on green; a browser walk on staging decides acceptance.**

Put a card in Backlog. Agents write the tech design, draw missing screens, implement with tests, wait for CI, review the diff, merge, deploy and verify every acceptance criterion in a real browser. A person steps in for four things only: a legal or security call, a credential, an irreversible action, a stuck pipeline.

Install it from the Flow catalog as **`sergei-vasilev-dev/agentic-sdlc`**, then follow [SETUP](catalog/SETUP.md) (about an hour).

```mermaid
flowchart LR
    B[Backlog] -->|Planner| TD[Tech Design]
    TD -->|missing screens| D[Design] --> DR([Design Review<br/>human]) --> I
    TD -->|nothing to draw| I[Implementation]
    I -->|PR + CI gate| CI[CI check]
    CI -->|green| CR[Code Review]
    CI -->|red / conflict| I
    CR -->|clean| L[Landing]
    CR -->|blocking| I
    L -->|merge on green main| V[Verify on staging]
    V -->|accepted| A[Accepted]
    V -->|rejected: fix-forward PR| I
    R{{main turned red}} -.->|webhook| M[Main Red Intake] -.-> I
```

## What is different

- **Trunk-based.** One merge per story, into `main`, after review and green CI; staging is then exactly what will ship. Rejections are fixed forward. [Why](docs/why-trunk.md).
- **No polling.** CI, deploys and syncs are awaited through Flow gates, so no worker sits idle.
- **Red main has one owner.** A webhook turns it into one card; every other card waits behind it instead of being sent back for a failure it did not cause.
- **Parallel by files.** The Planner releases only cards that share no file, under a work-in-flight cap and an open-PR cap.
- **Autonomy is a dial.** `autonomous`, `balanced` or `conservative` decides who settles product questions and whether a person approves merges.
- **Any stack.** Agents learn yours from `AGENTS.md`; Repo Bootstrap fills it in from your CI and manifests.
- **Measured.** Built from a 700-card production project; every rule has an incident behind it ([field notes](docs/field-notes.md)).

## What your repository gets

Run **Repo Bootstrap** once; it opens one PR with:

| File | Purpose |
|---|---|
| `AGENTS.md` | the contract: setup, fast checks, testing strategy, merge rules, review checklist |
| `.github/workflows/flow-red-notify.yml`, `pr-conflict-marker.yml`, `sync-to-staging.yml` | red-main webhook, conflict marker, trunk → staging sync |
| `docs/product/PRD.md`, `docs/planning/`, `docs/design/`, `docs/qa/` | spec, plan, UI rules, release checklist (optional, skeletons if missing) |

Every path is a config item. Formats: [repository contract](docs/repository-contract.md). Ready-to-copy files: [`repo-kit/`](repo-kit).

## Tested

On a clean install against an empty demo repo (Claude Code): both bootstraps, six cards through to Accepted (one via Design and a human approval), a GREEN Release Check; 8 PRs merged, 47 runs, none failed.

## Docs

[How it works](docs/how-it-works.md) · [Why trunk](docs/why-trunk.md) · [Repository contract](docs/repository-contract.md) · [Configuration](docs/configuration.md) · [Field notes](docs/field-notes.md)

## Contributing

Edit the markdown in `template/prompts/`, not the generated YAML. `uv run build.py` renders `dist/` and checks every reference; run the catalog's `bin/validate` before a PR to [AixleHQ/flow-templates](https://github.com/AixleHQ/flow-templates), and raise `version` for each published change. A new rule needs an incident: what went wrong without it, and how often.

[Apache-2.0](LICENSE)
