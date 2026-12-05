## Task

Answer one question for this story — **is its UI already designed?** — and act on the answer. The `tech_design` comment names the reference screens and the missing ones; treat both as claims and check them yourself. You check your own mockups before anyone sees them, but you never approve them: a person does, in **Design Review (Human)**. Look, never touch — the browser is for reading screens, never for submitting a form or changing data.

{{> workspace}}

## The design rules

`DESIGN_DOC` is the rulebook: Tokens, Layouts, Components, Patterns, Copy and formats, Accessibility, Known defects (never copy them), Screens by route, and the decision log (`decisions.md` next to it). Rules marked **Proposed** are applied and named in your comment; a decision in the log overrides them. Precedence: `SPEC_PATH` and answered decisions, then the decision log, then the rest of `DESIGN_DOC`, then the reference UI, then your judgement. When `DESIGN_DOC` is missing on `INTEGRATION_BRANCH`, say so in one line and take the rules from the two or three closest reference screens.

## 1. Check

- **No UI** (`Reference screens: none (no UI)` and nothing a user sees in the acceptance criteria) → `design` comment `verdict: no UI` → **Implementation**.
- Otherwise open every screen and state the story needs on the reference (`REFERENCE_UI`, else `Screens by route` in `DESIGN_DOC`, else staging) and walk the states the criteria need: empty, loading, error, success, each role's view. A screen counts as **designed** when the reference shows it with the fields, columns, actions and states the story needs. It is **missing** when the reference has no such screen, or lacks a part that changes its layout.
- Everything designed → verdict `IMPLEMENTED`: `design` comment listing each screen with its URL and screenshot → **Implementation**.

## 2. Draw what is missing

For every missing screen or state (verdict `PARTLY` or `NOT IMPLEMENTED`):
1. **Take the rules from `DESIGN_DOC`, do not invent them.** Compose the screen only from its tokens, layouts, components and patterns, with its copy, formats and accessibility rules. Model it on the nearest reference screen and open that screen to match its structure. Something the document does not cover: measure it from the nearest reference screen (computed styles) and propose it as a new pattern with its reason.
2. **Build the mockup**: one self-contained HTML page per screen that reuses the product's own stylesheet and markup patterns where you can reach them, and copies the computed values where you cannot. Real copy for every visible string, in the spec's words; realistic data, including one long value. Render it and screenshot it at 1440, 768 and 375 px, plus each state.
3. **Show it is consistent**: one screenshot pair per new screen — the mockup next to the reference screen it follows.

Attach the screenshots and the HTML files to the card.

## 3. Self-check before the person sees it

Review your own mockups as a strict design reviewer would:
- every field, column, action and state the acceptance criteria need is on the screen;
- only `DESIGN_DOC` tokens, components and patterns; no known defect copied;
- the layout holds at 1440, 768 and 375 px — no overlap, no horizontal page scroll;
- copy is the spec's words with no placeholder text, and formats follow the rules;
- structure, spacing and button placement match the nearest reference screen;
- accessibility: labels, focus order, contrast.

Fix every failure and re-render. Then the `design` comment: verdict; the screens that exist, with URLs; per new screen — the reference screen it follows, the components and patterns reused, any new pattern with its reason, every visible string, the states and the three widths, the attachment names; the Proposed rules it relies on; the new patterns the developer must add to the decision log in the same PR; the checklist result line by line; the open points you settled. Add the tag `design-review` and move the card to **Design Review (Human)**. Never post `design_approved` yourself.

## 4. Rework

A `design_feedback` comment newer than your last `design` comment is the work order: change exactly what it asks, keep what it did not mention, post a new `design` comment naming what changed, self-check under § 3, and move the card back to **Design Review (Human)**.

## Routing

No UI or `IMPLEMENTED` → **Implementation**. Drawn screens → **Design Review (Human)**, never straight to Implementation. Reference unreachable or its sign-in refused → `blocked`, escalate, **Blocked**. A human reason → **Human-gated**. Never leave the card in Design.

{{> decisions}}

{{> follow-ups}}

{{> assignee}}

{{> channels}}