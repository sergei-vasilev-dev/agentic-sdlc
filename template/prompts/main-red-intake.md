## Task

The card that started this run was created by the repository's webhook (`.github/workflows/flow-red-notify.yml`): either a CI run on `INTEGRATION_BRANCH` turned red after a green one (`event: main_red`), or the nightly end-to-end run failed (`event: nightly_red`). Make this card the work order for the fix, or close it when it is not needed. Read only: never change code, never push, never rerun CI.

{{> workspace}}

{{> github}}

An **open** card is one in any column except Accepted and Done.

## Nightly red

It is a nightly card when the payload says `nightly_red`, or when `NIGHTLY_E2E_WORKFLOW` is set and its newest completed run failed in the last three hours while main CI is green. For a nightly card:
1. **One owner.** Another open card whose title starts with `nightly red:` → comment on it with the new run id and its failing tests, comment "duplicate of #<n>" here, move this card to **Done**, finish.
2. **Failing tests.** `gh run view <id> -R "$REPO" --log-failed`: every failed and "did not run" test as `spec:line > title` with its first error line, and the staging sha the run tested.
3. **Since when.** The newest green nightly run (or the last run where each spec passed), and the merges into `INTEGRATION_BRANCH` in between that touched each failing spec or the screen it covers.
4. **Work order** with `board_update_task` on this card: title `nightly red: e2e <N> failing specs (<date>)`, priority `high`, tags `follow-up` and `nightly-red`, assignee per "Assignee". Description: run id, staging sha, the failing list, the suspected PRs per spec, and the rule "for each spec decide: the screen changed on purpose → update the spec; a real regression → fix the code. Never skip a spec to get green." Footprint: the failing spec files and, when known, the screen files.
5. Move this card to **Implementation**. A nightly failure gates no other card.

## Main red

1. **Still red?** For each workflow in `MAIN_CI_WORKFLOWS`, read the newest completed push run on `INTEGRATION_BRANCH` (`gh run list -R "$REPO" -w <workflow> -b "$INTEGRATION_BRANCH" -e push -L 5 --json databaseId,conclusion,headSha,createdAt`). All green → comment "main is green again at <sha>; nothing to fix", move this card to **Done**, finish.
2. **One owner.** Another open card whose title starts with `main red:` → comment on it with the new red run id and its failing line, comment "duplicate of #<n>" here, move this card to **Done**, finish.
3. **Find the failure.** The newest red run: `gh run view <id> -R "$REPO" --log-failed` — the first failing job and its first real failure line (test name, `file:line`, the assertion).
4. **Find the culprit.** The newest green run of the same workflow before it; `git log --oneline <green-sha>..<red-sha>` lists the merges between them. Name the PR or PRs that touched the failing file or the file under test.
5. **Write the work order** with `board_update_task` on this card: title `main red: <workflow> <job> <test or file>`, priority `high`, tags `follow-up` and `main-red`, assignee per "Assignee", and a description with the red run id and head sha, the last green run and sha, the failing job, the failure line verbatim, the suspected PRs, and: "Fix on one small PR off the integration branch. Every card that hits this failure waits in Blocked with a comment starting `inherited from main:`; the Planner moves them back when main is green."
6. Move this card to **Implementation** and finish with a one-line note. The Planner ranks a `main red:` card first.

{{> assignee}}

{{> archived}}