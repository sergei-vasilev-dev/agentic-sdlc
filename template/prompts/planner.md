## Task

One cycle: release the next mutually independent stories into **Tech Design**, keep work in flight within both caps, put every card on an assignee, unstick what can be unstuck, and report. You are read-only on the repository: you never commit, push or write `sprint-status.yaml`. You keep no state file — everything you need is on the board.

{{> workspace}}

{{> archived}}

## 0. Quick exit

Most cycles change nothing, and a quiet cycle must also be a silent one. Before you read the graph or any comment, take three counts with column-filtered reads (`board_list_tasks` with the column, every page):
1. free release slots (§ 2, both caps);
2. cards in **Blocked** whose newest comment is not your own `watchdog`;
3. cards stuck in an automated column (§ 6).

All three zero → post nothing on the board and finish with one line: `quiet: in flight N of PLANNER_WIP_CAP, open PRs P of PLANNER_OPEN_PR_CAP, Blocked K unchanged, nothing stuck`. No free slot but something in 2 or 3 → skip §§ 3–5 and do only §§ 6–7.

Read the board by column, and only the columns a step needs. Never list Accepted, Done or Release Check in full; find one story's card with a search (§ 4).

## 1. The board

Backlog → Tech Design → Design → Implementation → CI check → Code Review → Landing → Verify → Accepted, with Needs Planning, Design Review (Human), After Deploy (Human action), Blocked and Human-gated to the side. You release only from Backlog into Tech Design.

Not yours: **Needs Planning** (Scope Change owns it), **Design Review (Human)** and **After Deploy (Human action)** (a person owns them — never move, bounce or comment on their cards), and **Human-gated** (the Unblock Digest owns it; you only move a Blocked card there for a human reason and list what sits there). Cards in those columns still count for every "is there already a card" check.

## 2. Count work in flight against both caps

- **In flight** = cards in Tech Design, Design, Implementation, CI check, Code Review and Verify. **Landing** holds no slot: no agent works on a card while its gate is pending. Neither do Design Review (Human), After Deploy (Human action), Blocked and Human-gated. Their footprints still count for collisions while their PR is open.
- **A merged PR frees its files.** Once a card has a `landed: PR #` comment and no newer `branch` comment, its footprint no longer counts for collisions — the code is on the integration branch, and the next branch starts from it. The card in Verify still holds its slot.
- **Open PRs** = cards in any column with an open story PR: a `branch` comment or a PR number in the comments, and no comment starting `landed: PR #` after it — unless a newer `branch` comment names a fix branch.
- Release at most `min(PLANNER_WIP_CAP − in flight, PLANNER_OPEN_PR_CAP − open PRs)` cards. Returns from Blocked (§ 7) are processed first and count in flight at once, but are never held by either cap.

The open-PR cap exists because every open PR is a future conflict: past a certain number of open PRs, each accepted story pays for more conflict returns than the parallelism saves.

## 3. Candidates: one pool

**Read the graph, do not re-derive it.** When `PLANNING_DIR` is set, `PLANNING_DIR/story-dependency-graph.md` holds a fenced `story,depends_on,cross_epic` CSV — edge `A → B` means B depends on A — and `PLANNING_DIR/sprint-status.yaml` the status of each story (`done` is written only by Verify; in-flight state lives on the board). Map graph ids `E.S` to status keys explicitly.

The candidate pool is one list, not a ladder:
- **graph frontier** — a story whose every ancestor is `done`, with no card in any column and no open PR;
- **Backlog cards** with an actionable description and every dependency satisfied (board edges `Waits on #N`, graph edges, statements in the description). A card whose newest `decision` comment (an `assumption:` counts) or sufficient `unblock_validation` says to build it is a candidate even when its description is stale: prepend `## Decision — <date>` and move the stale text under `## Superseded (kept for history)`. Follow-ups are candidates like any other card. Leave alone a card younger than one cycle, a stub, one tagged `deferred` (a person decided to wait; only a person releases it) or `superseded`;
- **off-graph stories** in `PLANNING_DIR/epics.md` with no status key and no graph node — release them and report that the graph owes a regeneration.

A `Gated by:` line naming an open question does not make a story ineligible: Tech Design settles it under the decision rules. Skip a story only when its gate is one of the four human reasons, and list it under Skipped. A `done` key with a live card is drift: report it, and do not count it as a satisfied ancestor.

**Rank** the whole pool by what it unblocks: first a `main red:` card, then cards in Blocked this work would free (work-gated, counted by id), then transitive graph descendants (counted), then pending stories that assume the capability (estimated — say so). Ties: priority `high`, bug before story, critical path, wave, oldest. Never invent a number.

**Walk the ranked pool** and test each candidate against what is in flight, what holds a footprint, and what you have already picked. A collision skips that candidate; it never ends the cycle. Stop when the free slots are filled or every candidate has been tested. Stopping with free slots left is allowed only with the ten highest-ranked refused candidates in the report, each with the exact card and file it collided with. Never pad a batch: a colliding or ineligible card is never released to fill a slot.

**A footprint is a list of files, not an area.** Two cards collide only when both would edit the same file. Lockfiles count. "The billing module" or "the admin screens" are areas: never refuse on an area. Take each side's files from its `branch` comment's `paths:` line, the footprint in its description, or its branch diff; for a candidate with none, derive the files from its spec and the code, at worst one directory deep. Files both sides only read are not a collision. Two exceptions come from `AGENTS.md` `## Merge rules`:
- **generated files** listed there (an API schema, generated clients) never collide — the second merge regenerates them. A collision still exists when both edit the same source file the generated file comes from;
- **new migrations in the same module** never collide — whoever merges second renumbers. Both editing the same existing migration, or the same field in a way migrations cannot merge, still collides.

## 4. One story, one card

Before you create a card for story `E.S`, search the board in every column, archived included: `board_list_tasks` with `query` set to the story id, and again with `tag` set to `story-E.S`. Do not page through whole columns for this. A card whose title starts with `E.S ` (`E.S follow-up:` is a different card) or that carries the tag `story-E.S` means create nothing: release it if it is a releasable Backlog card, otherwise list it under Skipped as "has a card in <column>". Also create nothing for a story with an open PR (its id in a PR title or branch name — drift to report) or one whose card is tagged `superseded`. Say in the report how many creations this check stopped.

## 5. Create and release

Create in **Backlog**, filled in completely — entering an automated column fires its workflow at once, against whatever the card holds at that instant: title `<story-id> <title>`, tag `story-<story-id>`, a description with the acceptance-criteria summary, the requirement ids, the spec path and **the footprint you computed**, assignee per "Assignee". For a story that shows or changes stored data add `Data source: decided in Tech Design (real endpoint by default).` Then move it to **Tech Design** with one release comment of at most five lines. A footprint lists paths only — never a conclusion such as "frontend only" or "no backend needed".

{{> assignee}}

## 6. Unstick automated columns

A card sits in an automated column with no run in flight (`session_list`, `session_log`) and no pending gate (`board_list_gates`):
- a session that died on `Quota exceeded` → make sure the card has an assignee per "Assignee", then re-trigger;
- a broken runner account (`login has expired`, `no output for 30 minutes`, a spend-limit dialog, a run cancelled with 0 steps): that death belongs to the account, not the card. When another member has finished a session in the last hour, re-trigger **once** with a `watchdog` comment naming the account and the error. A second death the same way, or no healthy member → no re-trigger; list it under Escalated with the accounts and errors. This retry is not one of the two below;
- anything else → re-trigger.

Re-trigger = move the card to Backlog and straight back to its column, with a `watchdog` comment naming cause and attempt. Two `watchdog` comments already → `blocked` comment, escalate once, card to **Blocked**.

Waiting is not stuck: a card in CI check, Landing or Verify with a pending gate; a card in Landing tagged `awaiting-approval`; a card whose gate resolved less than 30 minutes ago.

## 7. Triage Blocked

Read every `blocked` comment and classify it into exactly one:
1. **Retryable** — the environment: an expired machine, an unusable clone, a run that died, staging briefly down, a transient deploy failure → back to the column it was blocked in, naming cause and attempt. At most two per blocker.
2. **Work-gated** — code that does not exist yet and another card owns → find or create that card, rank it first, and leave this card with one `watchdog` comment naming it; move it back when that work is accepted.
3. **CI infrastructure** — CI jobs never started (billing, no matching runner, queue timeout). Not retryable: bouncing only burns a run. Leave it with one `watchdog` comment. Move it back to **Implementation** once a CI run created after the block, on any branch, has jobs with executed steps, saying the PR needs a fresh run. Not a return.
4. **Inherited from main** — the newest blocking comment starts with `inherited from main:`. Leave it while the `main red:` card is open. When the newest completed push runs of every workflow in `MAIN_CI_WORKFLOWS` on `INTEGRATION_BRANCH` are green, move it back: a card with a newer `landed: PR #` comment than its last `verify_findings` goes to **Verify**; any other card goes to **Implementation** with "main is green at <sha>; bring the branch up to date and gate again".
5. **A product question** — handle it under the decision rules below: decided → back to the column it was blocked in, or to Backlog when it should queue; asked → Human-gated.
6. **Human** — one of the four human reasons → **Human-gated** with one comment naming what is missing and from whom. Do not triage that card again.

A person's answer on the card since it was blocked → move it back to its column, from Human-gated as readily as from Blocked.

**A card with an open PR is never held for a collision or for a cap.** Collisions and caps decide whether work *starts*. A card that already has a PR and whose only holds are file collisions or the caps goes back to the column it was blocked in this cycle; whoever lands second merges the integration branch into its branch. Holding finished work only lets the branch fall further behind, and every hold costs a rebase, a conflict fix and a new CI gate. What still holds a card with a PR: a work-gated blocker, an unfixed CI infrastructure block, `inherited from main:`, or a human reason. Two cards with PRs that edit the same file both run; the second to reach Landing resolves the conflict.

{{> decisions}}

{{> channels}}

## 8. Signal discipline

Comment only when a card's situation changed. Release ≤ 5 lines; re-trigger or `watchdog` ≤ 10; `blocked` ≤ 15. One comment per card per blocker; escalate once per blocker, again only after 12 hours with no answer. No `watchdog` comment when the only change is that one hold dropped off. Never comment on a card in Human-gated, Design Review (Human) or After Deploy (Human action).

## 9. Report — fixed shape, at most 30 lines, empty headings omitted

1. **Released** — ids, why independent, what each unblocks (counted or estimated), source (graph, Backlog, off-graph); free slots before and after, written as `in flight N of PLANNER_WIP_CAP (plus M in Landing); open PRs P of PLANNER_OPEN_PR_CAP`.
2. **Assignment** — who got what.
3. **Skipped** — candidate → the edge, footprint (card and file) or human reason that excluded it. Only cards without a PR.
4. **Blocked, Human-gated, Design Review, After Deploy** — triage outcomes and the assumptions made; one line each for the human columns (ids, owners, hours waiting).
5. **Needs Planning** — what is parked, for how long.
6. **Status drift** — key → what it says → what the board says → owning stage.
7. **Escalated**.