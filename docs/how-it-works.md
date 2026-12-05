# How it works

## The board

| Column | Automation | Holds a work-in-flight slot | What moves a card out |
|---|---|---|---|
| Backlog | none — the only place cards are created | no | the Planner, Chat Intake, a person |
| Needs Planning | Scope Change | no | Scope Change → Done or Human-gated |
| Tech Design | Tech Design | yes | → Design, or → Implementation when nothing is missing |
| Design | Design | yes | → Design Review (Human), or → Implementation |
| Design Review (Human) | none | no (footprint counts) | a person: `design_approved` → Implementation, `design_feedback` → Design |
| Implementation | Implementation | yes | → CI check with a gate |
| CI check | CI Check, behind the gate | yes | → Code Review, Implementation, Blocked, Human-gated |
| Code Review | Code Review | yes | → Landing or Implementation |
| Landing | Land | no (footprint counts) | → Verify with a gate, Implementation, Blocked |
| After Deploy (Human action) | none | no (footprint counts) | a person: `ops_done` → Verify |
| Verify | Verify, behind the gate | yes | → Accepted, Implementation, After Deploy, Blocked, Human-gated |
| Accepted | none | no | a person, when it ships → Done |
| Release Check | Release Check | no | a person → Done |
| Done | none | no | — |
| Blocked | none; the Planner triages it | no | the Planner |
| Human-gated | none; the Unblock Digest works it | no | the Unblock Digest, Chat Intake, a person |

Two rules hold the board together:
- **Create in Backlog, fill in, then move.** Entering an automated column fires its workflow at once, against whatever the card holds at that instant.
- **Every card has an assignee.** A card with none never starts a run. With `RUNNER_TEAM_ID` set, every card goes to a team, and Flow hands each run to the first member who still has quota.

## Waiting with gates

No stage polls. A stage that needs to wait for CI, a sync or a deploy creates a Flow gate on the card — `github_checks_completed` for a PR, `github_workflow_completed` for a run — and moves the card to the next column, or to Backlog and straight back to its own column. The column's workflow then starts when the gate resolves, and no session holds a worker in between. A resolved gate means *completed*, not *green*: the next session reads the result.

Where it is used:
- Implementation → CI check, gated on the PR's checks.
- CI Check reruns a flaky job once and gates on the rerun.
- Land waits for a PR's checks after merging main into it, then gates Verify on the sync or deploy run.
- Verify gates on the deploy run when staging does not run the merge yet.

## The comment protocol

Every stage leaves exactly one comment per session, tagged so the next stage can find it.

| Tag | Written by | Says |
|---|---|---|
| `branch` | Implementation, Scope Change, bootstraps | branch, base sha, stage, `paths:` — the footprint |
| `tech_design` | Tech Design | the spec, reference screens, data source, test plan |
| `design` | Design | verdict, mockups, self-check |
| `design_approved` / `design_feedback` | a person | approval with corrections / the rework order |
| `implementation` | Implementation | PR, files, `ops_needed:`, criteria covered, fast checks |
| `ci` | CI Check, Land, Implementation | the failing job and first failure line, or a conflict, a rerun, `inherited from main:` |
| `review_findings` | Code Review | `CLEAN @ sha` or `BLOCKING (n) @ sha`, findings, coverage |
| `landed: PR #n …` | Land | merge sha, staging run, gate |
| `verify_report` / `verify_findings` / `verify_blocked` | Verify | acceptance with evidence / reproducible findings / what is missing |
| `ops_runbook` / `ops_done` | Verify or Implementation / a person | the hand-run work order / what was run |
| `blocked` | any stage | what is missing, from whom |
| `watchdog` | Planner | a re-trigger or a hold, with its reason |
| `decision` | a person, or an agent (`assumption: …`) | a ruling, with the options rejected and the cost to reverse |
| `owner_question` / `unblock_validation` | any stage / Unblock Digest | a question with options / whether an answer suffices |
| `scope_change` | Scope Change | covered, sliced, or needs a person |

Card tags: `story-E.S`, `follow-up`, `main-red`, `nightly-red`, `needs-human-decision`, `design-review`, `awaiting-approval`, `deferred`, `superseded`, `release-check`, `release-<case>`.

## Who decides what

Four reasons always go to a person, whatever `AUTONOMY` says:
1. a legal, privacy or security ruling;
2. a credential, access grant or permission the pipeline does not have;
3. an irreversible action — real messages to real people, real money, deleting data, binding a vendor;
4. a stuck pipeline — the CI loop cap, or tests that pass locally and fail in CI.

Everything else is a product question — a contradiction, scope, cost or timeline, an open question, a vague ask. In `autonomous` mode agents decide it on the most likely reading (the spec and recorded decisions first, then the design rules and shipped code, then the smallest and cheapest-to-reverse option), record it as `decision: assumption: …` with the options rejected and the cost to reverse, and post a notice. `balanced` decides only what stays inside the story. `conservative` asks every time and requires a person's approval before Land merges.

## Returns and caps

- **CI loop cap** (`CI_LOOP_CAP`, 3): returns from CI, review and Verify after the last human decision. At the cap, a person decides what is wrong — the spec, the tests, the environment or the stage.
- What is *not* a return: a merge conflict, a rerun, an inherited red main, CI that never started.
- **Work-in-flight cap** (`PLANNER_WIP_CAP`) and **open-PR cap** (`PLANNER_OPEN_PR_CAP`) decide whether new work starts — never whether finished work may come back from Blocked.

## Red main

`flow-red-notify.yml` calls the Main Red Intake webhook when a CI run on the integration branch turns red after a green one, or when the nightly suite fails. Main Red Intake finds the first failing line and the merge that likely caused it, turns the card into one work order, and closes duplicates. Every stage that meets a red check first compares it with main; an inherited failure moves the card to Blocked with `inherited from main:`, and the Planner moves it back when main is green. The `main red:` card ranks first in every release.

## Release Check

Move a card into Release Check and twelve steps run against staging from `docs/qa/release-checklist.yaml`: stand → four smoke lanes in parallel → serial cases → smoke report → four regression lanes in parallel → regression report. Each failing case becomes one Backlog card, deduplicated by its id. The run card gets the verdict (RED, YELLOW, GREEN, BLOCKED) and a JSON baseline, and the next run compares against it: regression, new fail, still failing, fixed — naming the merges whose files overlap.
