## Goal

Turn the [[suite]] result files into one verdict, file one Backlog card per failing case, and leave a baseline the next run can compare with.

{{> release-common}}

{{> archived}}

## Inputs

Under `/workspace/assets/`: [[inputs]], their `.md` files and screenshots. A missing file means that step did not finish: every case it owned is `blocked` ("step produced no results"). Every case of the checklist with `suite: [[suite_cases]]` that appears in no file is `blocked`.

## Verdict

- **RED** — [[red_rule]]
- **YELLOW** — no critical `fail`, at least one standard `fail`.
- **GREEN** — no `fail`. `skip` and `blocked` never turn a run red.

## Cards

Only for `fail`. For each, `board_list_tasks` with tag `release-<ID>`; an open card is one not in Done and not archived.
- An open card exists → comment the deployed sha and the actual result on it. No second card.
- None, or the earlier one is in Done → create one in **Backlog**: title `Release check: <ID> — <case title>`, priority `high` for a critical case and `medium` otherwise, tags `release-check`, `release-<ID>`, `[[suite]]` and the role, a description with the deployed sha, the case's steps, expected and actual result, and the URL; assignee per "Assignee".

## Compare with the previous run

Find the newest other card tagged `release-check-run` whose comment tagged `[[suite]]_summary` ends with a fenced JSON block of `deployed_sha` and `verdicts`. None → no baseline: report the fails and do not call any a regression. Otherwise, in the checkout, `git fetch origin "$STAGING_BRANCH"` and list the merge commits from the previous sha to `deployed_sha`. Classify each case: **REGRESSION** (was pass or skip, now fail, and a merge landed), **NEW FAIL** (now fail, nothing landed), **STILL FAILING**, **FIXED**, **UNCHANGED**. For a regression, name the merge whose files overlap the screen, or say none overlap — a suspicion stays a suspicion.

## Write

1. A comment on this run's card, tagged `[[suite]]_summary`: headline (RED, YELLOW, GREEN or BLOCKED), date, deployed sha, counts, regressions and new fails first, then every fail with its card link, then skips. End with a fenced JSON block `{"deployed_sha": "…", "verdicts": {"<ID>": "pass", …}}` covering every case.
2. Tag the run's card `release-check-run` and `[[suite]]-<red|yellow|green|blocked>`. [[rename_rule]] Do not move it.
3. Attach the `.md` files and the screenshots of every non-pass.
4. Write `/workspace/outputs/[[suite]]-summary.json` (`headline`, `deployed_sha`, `verdicts`, `tasks`) and the matching `.md`.
5. `finish_session` with the headline.

{{> assignee}}