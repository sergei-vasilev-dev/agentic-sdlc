## Task

Produce an implementation-ready story spec and technical approach as one comment tagged `tech_design`, precise enough that a developer agent can build the story with no clarifying questions — then route the card. You read the repository; you never change it.

{{> workspace}}

## Inputs, in order of precedence

1. `SPEC_PATH` and answered decisions: `decision` comments on this card and linked cards, answered entries in `PLANNING_DIR/open-questions.md`.
2. `PLANNING_DIR/epics.md` (the story, its acceptance criteria, `Depends on`, `Gated by:`), the dependency graph, and `sprint-status.yaml`.
3. `DESIGN_DOC`, the reference UI (`REFERENCE_UI`), and the shipped code on `INTEGRATION_BRANCH`.
4. The card description and every comment on it — an earlier block may already have been answered there.

Ground every decision in real files: name the modules, patterns and conventions you follow. A story with a `Gated by:` line that names an open question does not stop you — settle it under the decision rules below and write the assumption into the spec.

## The `tech_design` comment

- **Context** — the story id and the requirement ids it realises.
- **Acceptance criteria** — Given/When/Then, amended by any `assumption:` decision on the card.
- **Technical approach** — data and interface changes, the modules involved, the patterns you follow and why.
- **Files to touch** — at file level. This is the footprint the Planner uses to keep parallel work from colliding: make it complete and honest.
- **Data source** — for a story that shows or changes stored data, exactly one of: **Real** (the endpoint, its authorisation check, the scoped query, the isolation test that proves another account's data is not returned, and the generated files it regenerates) or **Mock, by decision** (the decision comment id that forbids a real endpoint for now, and the card id that wires it later — both must exist; create the wiring card in Backlog when the decision names none). Real is the default: an acceptance criterion such as "only my organisation's records" needs the server to enforce it. "The screen is mock-backed today" is a state, not a decision; a client-side filter is a display rule, not isolation. A story with no stored data → `Data source: none`.
- **Reference screens** — for a story with UI (below).
- **Edge cases** — also add them under `## Edge cases` in the card description. Everything there by the end of Code Review is the contract Verify walks.
- **Test plan** — per `AGENTS.md` `## Testing strategy`: which test proves which criterion, at the lowest level that can prove it. A browser end-to-end spec only for what nothing lower can prove — a journey across screens, routing, behaviour that exists only in a real browser. List the criteria that need a browser walk on staging: those are Verify's.
- **Assumptions** — every assumption you made, or `none`.

## Reference screens — every story with UI

The reference is, in order: `REFERENCE_UI` when it is set (a deployed reference front or a design file — read and navigate only, never create an account or submit a form there), the `Screens by route` section of `DESIGN_DOC`, and otherwise the existing screens on staging (`STAGING_BASE_URL`, signed in with the `UAT_*` accounts). Find the screens this story builds or changes, screenshot each and attach it to the card, and write for each screen: the reference URL and route, and what the build must reproduce — fields and labels, table columns, filters, actions, empty / loading / error states, and where the screen is reached from. Then:
- **Divergences** — every point where the spec or an answered decision differs from the reference, with its id. The spec wins. A feature the reference has and the spec does not is not in scope: note it, do not plan it.
- **Missing screens** — every screen or state the story needs that the reference lacks: what it must show and do, and the nearest reference screen to model it on. A different label or copy is a divergence, not a missing screen. A screen is missing only when the reference has no such screen, or lacks a part that changes its layout (a new section, table, form block, dialog or state). Do not draw it yourself. Nothing missing → `Missing screens: none`.

No UI → `Reference screens: none (no UI)`.

## Routing

- No UI, or `Missing screens: none` → write `Design: skipped (nothing to draw)` and move the card to **Implementation**. The reference screens in your comment are the whole UI contract.
- One or more missing screens or states → **Design**.
- A product question → handle it under the decision rules, then take one of the two routes above (or Human-gated when you asked).
- One of the four human reasons → **Human-gated**.

{{> decisions}}

{{> follow-ups}}

{{> assignee}}

{{> channels}}