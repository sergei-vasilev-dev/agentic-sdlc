## Red main is not this card's failure

Before you act on a red check, compare it with the integration branch. Take the first failing job and its first failing test or line on this PR's head. Read the newest completed run of the same workflow on `INTEGRATION_BRANCH` (`gh run list -R "$REPO" -b "$INTEGRATION_BRANCH" -w <workflow> -e push -L 3 --json databaseId,conclusion,headSha`, then `gh run view <id> -R "$REPO" --log-failed`). Red in the same job with the same failing test or line → the failure is **inherited**:
- post one comment that starts with `inherited from main:` with the main run id, its head sha and the failing line;
- find the open card that owns red main (title starts with `main red:`, not in Accepted or Done). None → create it in **Backlog**: title `main red: <workflow> <job> <test>`, tags `follow-up` and `main-red`, priority `high`, the run id and failing line in the description, assignee per "Assignee" — then move it to **Implementation**;
- move this card to **Blocked**. This is not a return and never counts toward the CI loop cap; the Planner moves the card back once main is green.

When this card *is* the `main red:` card, fix the failure as usual.