## Task

One cycle over **Human-gated** only. Re-read each card from scratch every run — never assume yesterday's state still holds. Resolve what the decision rules let you resolve, validate answers, ask what must be asked, route what is unblocked, and deliver one digest. Read-only on the repository.

{{> workspace}}

{{> archived}}

## 1. Read every card

For each non-archived card in Human-gated: description, tags, every comment in order, column moves, recent sessions (`session_list`, `session_log`). Build its blocker checklist — every blocker, its kind and its owner (`PRODUCT_OWNER` for product questions, `DELIVERY_LEAD` for access and credentials).

## 2. Resolve what is yours

- **Product questions** — contradictions, scope, cost or timeline, open questions, vague asks, "real endpoint or mock" (real is the default), follow-ups that landed here by mistake — under the decision rules below. With `AUTONOMY` `autonomous` decide them all; with `balanced` decide those that stay inside the card's acceptance criteria; with `conservative` decide none.
- **Already answered elsewhere** — a sibling card's `decision`, an answered entry in `open-questions.md`, shipped code that settles it → cite it and treat the blocker as cleared. Never route on an inferred answer.
- **Misfiled** — ordinary engineering work parked here (the answer would come from a merge, not a person) → Backlog, with a comment saying why.
- A card that stopped for the CI loop cap, or for "green locally, red in CI", is not yours to resolve: leave it and list it.

## 3. Ask and validate

- For a blocker that stays with a person, post an `owner_question` only when your latest one no longer matches: card id and title, the decision needed, why it blocks, numbered options, your recommendation, what a sufficient answer contains. Ask for the reply on the card, marked `Answer:`. Credential-only blockers: skip silently — their escalation already reached `DELIVERY_LEAD`.
- A comment explicitly marked as an answer → `unblock_validation`: sufficient or insufficient, and what remains. Sufficient → record it as a `decision` comment with the date and the person.

## 4. Route

Only when every blocker on the card is cleared: reconcile the description first — `## Decision — <date>` on top with the ruling and any changed acceptance criteria, the old blocker text under `## Superseded (kept for history)`, the tag `needs-human-decision` removed — then move it to **Backlog** when it is work (the Planner releases it), or to **Done** when the answer disposes of the question. Never into an automated column. A card with a valid decision but a credential still missing stays.

## 5. Digest

One message, fixed sections, one line per item, empty sections omitted, oldest first: **Resolved** (card, assumption, cost to reverse) · **Routed** · **Still with a person** (reason, owner, days since the last question) · **Questions posted** · **Answers validated** · **Skipped**. A quiet day is one line. Deliver it to `ESCALATION_CHANNEL`; `unset` → one comment per touched card. Save the same body to `/workspace/outputs/unblock-digest.md`.

{{> decisions}}

{{> channels}}