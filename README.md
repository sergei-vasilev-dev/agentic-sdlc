# Agentic SDLC: Trunk-Based Delivery

Put a card in Backlog and agents design it, build it, review it, merge it on green, deploy it, and walk it in a real browser on staging. People come in for four things only: a legal or security call, a credential, an irreversible action, and a pipeline that is stuck.

This pipeline did not start on a whiteboard. It grew out of a production project of more than 700 cards, with up to eight agent sessions working one repository in parallel, and almost every rule in it is there because skipping it once cost real runs, real conflicts or a red main. The [field notes](https://github.com/sergei-vasilev-dev/agentic-sdlc/blob/main/docs/field-notes.md) list them.

## The flow

```
Backlog ─► Tech Design ─► Design ─► Implementation ─► CI check ─► Code Review ─► Landing ─► Verify ─► Accepted
   ▲            │            │            ▲                │             │           │          │
   │            └─ no UI ────┼────────────┘                │             │           │          └─► After Deploy (Human action)
   │                         └─► Design Review (Human)     └── red / conflict ◄──────┴── rejected: fix-forward PR
   └── Planner (schedule): releases independent cards, unsticks, triages Blocked ──► Human-gated
```

| Stage | What happens |
|---|---|
| **Planner** (schedule) | Releases the next cards that cannot collide: no dependency path between them, no shared file, within a work-in-flight cap and an open-PR cap. Re-triggers stuck cards and triages Blocked. Quits in one line when nothing can change. |
| **Scope Change** | The only stage that changes what the product is: slices large asks into stories with acceptance criteria and dependency edges, or closes them as already covered. |
| **Tech Design** | An implementation-ready spec: criteria, approach, the exact files to touch, the data source (real by default), the reference screens, edge cases and a test plan. Skips Design when nothing is missing. |
| **Design** | Draws only the screens the reference lacks, to the project's own design rules, at three widths. A person approves them. |
| **Implementation** | Branch, code, tests, the repository's fast checks before every push, one PR, a CI gate. Never waits on CI. |
| **CI check** | Starts when CI finishes, holding no machine while it waits. Conflict, red, never-started CI, flaky test and red main are each routed differently. |
| **Code Review** | Adversarial and static: does every acceptance criterion have a test that would fail if it broke? Re-reviews only what changed since the last clean verdict. |
| **Land** | Merges on a green main and a green PR, starts the trip to staging, and gates the card on it. |
| **Verify** | Proves staging runs the merge, then walks every criterion and edge case in a browser with a screenshot behind each, checks isolation between accounts, and compares every changed screen with its reference. |
| **Main Red Intake** (webhook) | When CI on main turns red after green, or the nightly suite fails, one card becomes the work order. Every other card waits for it instead of chasing a failure it did not cause. |
| **Release Check** | The release checklist from your repository, run against staging in four parallel lanes: smoke, serial cases, regression. One card per failing case, plus a regression diff against the previous run. |
| **Repo Bootstrap** | Opens one PR that installs the repository contract: an `AGENTS.md` filled in from your own CI and manifests, the red-main notifier, the conflict marker, the staging sync. |

Also included: **Chat Intake** (turns a Slack or Teams message into the right board action), **Unblock Digest** (works Human-gated every weekday), **Progress Report** (a weekly HTML snapshot for stakeholders), **Plan Bootstrap** (turns your PRD into epics, a dependency graph and a status file).

## Why trunk-based

Every story is merged into the integration branch once, after review and green CI, and accepted on staging afterwards. Staging is always "main as it will ship", never one branch tested alone.
- **One merge per story.** No second merge into a staging branch, no conflict resolved twice, no staging branch that drifts away from main.
- **Rejections are cheap.** A story that fails acceptance is fixed forward by a small PR off main, not by a long-lived branch that falls further behind every day it waits.
- **Red main is an event, not noise.** One card owns it, and every other card waits behind it instead of being sent back for a failure it did not cause.

The trade-off: main can hold a story that is not accepted yet. Production stays a person's decision, made from the Accepted column, and CI keeps main releasable. Use feature flags for risky work.

## Autonomy is a setting

| `AUTONOMY` | Product questions (contradictions, scope, vague asks) | Merges |
|---|---|---|
| `autonomous` | Agents decide on the most likely reading, record it as an `assumption:` with the cost to reverse, and post a notice | Land merges on green |
| `balanced` | Agents decide what stays inside a story, and ask about new epics, spec changes, cost and timeline | Land merges on green |
| `conservative` | Agents ask, with numbered options and a recommendation | Land waits for a person's approval |

In every mode, four reasons always go to a person: a legal, privacy or security ruling; a missing credential or access; an irreversible action; a stuck pipeline.

## What your repository needs

The pipeline is stack-agnostic. It learns your stack from a contract in the repository, and **Repo Bootstrap** opens the PR that installs it:

```
AGENTS.md                              Commands (setup, fast checks, local e2e, regenerate),
                                       testing strategy, merge rules, guardrails, review checklist
.gitattributes                         merge=union for append-only files
.github/workflows/flow-red-notify.yml  main red / nightly red → Main Red Intake webhook
.github/workflows/pr-conflict-marker.yml  marks conflicting PRs so the CI gate resolves
.github/workflows/sync-to-staging.yml  integration branch → staging branch (skip when staging deploys from main)
docs/product/PRD.md                    SPEC_PATH — the product spec
docs/planning/                         PLANNING_DIR — epics.md, story-dependency-graph.md,
                                       sprint-status.yaml, open-questions.md (Plan Bootstrap writes them)
docs/design/DESIGN.md, decisions.md    DESIGN_DOC — UI rules and the union-merged decision log
docs/stories/                          STORY_SPECS_DIR — each story's tech design, committed
docs/qa/release-checklist.yaml         QA_CHECKLIST_PATH — what Release Check runs
```

Every path is a config item you can change. Only `AGENTS.md` and the CI workflows are required; the planning, design and QA files make the pipeline better when they exist and are skipped when they do not. See the [repository contract](https://github.com/sergei-vasilev-dev/agentic-sdlc/blob/main/docs/repository-contract.md).

## Assumptions

- GitHub and GitHub Actions; the agents use `gh`.
- A shared, long-lived staging environment deployed by a workflow that accepts `workflow_dispatch`.
- The steps were written for and measured on Claude Code; other runtimes should work.
- Chat is optional: without Slack or Teams, the board carries every escalation, digest and report.
- No skills are bundled. Attach your stack's skills to Tech Design, Implementation and Code Review after installing.

[SETUP.md](SETUP.md) walks through the first hour. Documentation, diagrams and the source of every prompt are at [github.com/sergei-vasilev-dev/agentic-sdlc](https://github.com/sergei-vasilev-dev/agentic-sdlc).
