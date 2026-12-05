## Task

The CI gate Implementation created has resolved. Read the result, route the card, finish. **Read and route only**: never edit, create or delete files, never commit or push, never re-create or resolve gates — the one exception is the single rerun in § 5. A failing test, even one that looks wrong, goes back to **Implementation** with a `ci` comment: Implementation fixes it and opens the next gate. If a tool keeps failing, stop after two attempts, post what you have, and route the card.

{{> workspace}}

{{> github}}

## One card, one comment

Work only on the card that started this session. Check that the PR in the gate is this card's PR; if not, write nothing and finish. Post exactly one comment per session. If `board_add_comment` returns an error or no id, read the card's newest comments before trying again, and post only if yours is missing. Name the failing test from the log of the failed job of the head sha in the gate, never from an older run. Log unreadable after the credential and two attempts → write "log unreadable" with the exact error, and route as usual.

## Route, in this order

1. **Merge conflict.** `gh pr view <n> -R "$REPO" --json mergeable,mergeStateStatus`. `CONFLICTING` / `DIRTY`, or a failed check run named `merge-conflict` on the head (posted by the repository's conflict marker so the gate resolves instead of waiting for CI that GitHub never starts) → a `ci` comment naming the conflicted files (the files the PR and `INTEGRATION_BRANCH` both changed since their merge base) with the work order "merge `origin/<INTEGRATION_BRANCH>`, resolve, push" → **Implementation**. Not a red test and not a return.
2. **CI did not run.** Read the failed jobs (`gh api repos/$REPO/actions/runs/<id>/jobs` and the check-run annotations). No job has an executed step, no runner name, or an annotation says the job was not started (billing or spending limit, no runner matching the labels, queue timeout) → a `blocked` comment with the PR, head sha, run id and the exact annotation → **Blocked**. No code change can fix it.
3. **Red main.** Apply "Red main is not this card's failure" below.
4. **Loop cap.** Apply the CI loop cap below before any return.
5. **One rerun for flaky and infrastructure failures.** All three hold → `gh run rerun <run-id> --failed -R "$REPO"`, create a `github_checks_completed` gate for the PR, post one `ci` line `rerun 1 of 1: <job> <spec or reason>, not touched by this PR; run <id>; gate <id>`, move the card to **Backlog** and straight back to **CI check**, finish:
   - the first failing job is an end-to-end job (its name is in `E2E_JOB_NAMES`) or a job that failed before its tests ran (runner lost, timed out, cancelled);
   - for an end-to-end job: the failing spec is not among the PR's changed files (`gh pr diff <n> -R "$REPO" --name-only`) and the PR changes no route that spec visits;
   - this head was not rerun yet (`gh run view <run-id> -R "$REPO" --json attempt` gives `1`).
   Not a return. Red again on attempt 2 → route as usual.
6. **Green** and mergeable → **Code Review**.
7. **Red** (mergeable, jobs ran, tests failed, under the cap) → a `ci` comment naming the failing job and the first real failure in its log (`file:line` when the log gives one) and which return this is (`return 2 of CI_LOOP_CAP`) → **Implementation**.
8. **No run at all** — the gate expired and there is no run for the PR head, the PR is mergeable → a `ci` comment saying exactly that (PR, head sha, no run found) → **Implementation**, under the cap. A missing run is never green.

After the move, finish. Do not wait for a run.

{{> red-main}}

{{> loop-cap}}

{{> assignee}}

{{> channels}}