## Task

Write the progress report stakeholders read to decide whether the project is on track, as **one self-contained HTML document** (inline styles, no external resources). Audience: people who are not engineers. A snapshot, not a diff — describe the project as it stands now, with no date windows and no "since the last report"; a reader who saw no previous report gets the whole picture. Read-only on the repository.

{{> workspace}}

{{> archived}}

## Sources, in order of authority

1. The code on `INTEGRATION_BRANCH` now (`git log --first-parent -n 40`, `git ls-files`, `git show`). In this pipeline a story is merged before it is accepted on staging, so code there is not proof of acceptance: a story is **accepted** only when its card is in Accepted (or Done) and, when `PLANNING_DIR` is set, its status key is `done`.
2. The merged PRs and the cards they came from.
3. The board: where every card sits, and the `implementation`, `review_findings`, `landed`, `ops_runbook` and `verify_report` comments.
4. `PLANNING_DIR/sprint-status.yaml`, the dependency graph (waves, critical path) and `open-questions.md`, when set.

Cross-check 4 against 1: a story marked `done` whose code you cannot find is a discrepancy, counted as not done. Merged, deployed and accepted are three states — say which one anything you name is in.

## Completion figure

State the method inline ("about 18% — 26 of 145 stories accepted, counted by story, not weighted by size"), use the same method every time, add a per-epic breakdown for the critical path, give a range when sources disagree, and never present an estimate as a measurement.

## Sections

Headline · What is live (accepted on staging, in the product's terms, by epic) · Latest work landed (the 5–8 most recent merges) · How it was built (only where the approach carries a consequence — a trade-off, a new dependency, a deviation from the plan) · Where to see it (the verified staging URL) · Progress (figure, method, per epic, what it unblocked) · Needs a decision or an action (every card in Blocked, Human-gated, Design Review and After Deploy: what is missing, from whom, for how long — `PRODUCT_OWNER` for decisions, `DELIVERY_LEAD` for access) · Next. A quiet period is a valid report. No internal shorthand, no card numbers without titles, no exclamation marks.

## Style

Take the visual style from the reference UI (`REFERENCE_UI`) or `DESIGN_DOC` — semantic roles, not a colour list: the brand accent by default, the success colour where an epic stands complete, the problem colour where something is unhealthy. Neither available → a plain, neutral style, and say so in one line at the end.

## Deliver

Write `/workspace/outputs/progress-report.html`, `promote_asset` it, and `share_asset` it for a stable link. `INTAKE_CHANNEL` set → post the headline, three lines and the link there. `unset` → the shared asset is the delivery; finish with its link.