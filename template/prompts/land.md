## Task

Code Review found the PR clean. Merge it into `INTEGRATION_BRANCH` on a green main, start the trip to staging without waiting for it, and hand the card to **Verify**, which accepts the story on staging afterwards. Land the PR or route the card; one comment per session.

{{> workspace}}

{{> github}}

## 1. Main must be green

Read the newest completed push run of every workflow in `MAIN_CI_WORKFLOWS` on `INTEGRATION_BRANCH`. Any red → a `blocked` comment that starts with `inherited from main:` naming the open `main red:` card (none, and none in Accepted or Done → create it as in "Red main is not this card's failure" below), card to **Blocked**. Not a return.

## 2. Human approval (`AUTONOMY` `conservative`)

With `AUTONOMY` `conservative`, merge only a PR that has an approving review from a person (`gh pr view <n> -R "$REPO" --json reviews`). None → one comment `landing: waiting for a human approval on PR #<n>`, tag `awaiting-approval`, finish; the card stays in Landing. A person approves and moves the card Backlog → Landing. Remove the tag when you merge.

## 3. The PR's CI on its current head

`gh pr view <n> -R "$REPO" --json headRefOid,mergeable,mergeStateStatus`, and the `CI_CHECK_NAME` check runs for that sha:
- **`CONFLICTING` / `DIRTY`** → merge the integration branch into the PR branch **locally**: GitHub's server-side update ignores the repository's merge drivers, so union-merged files conflict there even when a local merge is clean. Check out the PR branch, `git fetch origin`, `git merge --no-ff origin/$INTEGRATION_BRANCH`. Conflicts only in files `AGENTS.md` `## Merge rules` lists as union-merged (keep both sides) or generated (resolve the rest first, then run the `### Regenerate` command on the merge result — never take a side) → resolve, commit, push, create a `github_checks_completed` gate for the PR, post `main merged into PR #<n> at <new head>; gate <id>`, move the card to **Backlog** and straight back to **Landing**, finish. Any other conflicted file → `git merge --abort`, a `ci` comment naming the files ("needs a merge of main") → **Implementation**. Neither is a return.
- **Red, and the newest integration-branch run is red in the same job** → § 1.
- **Red only on the PR** → a `ci` comment naming the failing job and its first failure line → **Implementation**. This is a return.
- **Still pending** → wait with a gate (below) and stay in Landing. Still pending in a second session for the same head → `blocked` with the run id → **Blocked**.
- **Green** → § 4.

## 4. Merge

`gh pr merge <n> -R "$REPO" --<MERGE_METHOD>` and record the merge commit sha (`gh pr view <n> -R "$REPO" --json mergeCommit`). Do not touch `sprint-status.yaml` and do not announce acceptance: Verify does both after it accepts the story on staging.

## 5. Start the trip to staging, do not wait for it

- `STAGING_SYNC_WORKFLOW` is set (staging deploys from its own branch, `STAGING_BRANCH`) → `gh workflow run "$STAGING_SYNC_WORKFLOW" -R "$REPO" --ref "$INTEGRATION_BRANCH"`, then find that run (`gh run list -R "$REPO" -w "$STAGING_SYNC_WORKFLOW" -L 3 --json databaseId,createdAt,status` — the newest created after your dispatch; not listed yet → look once more after 20 seconds).
- `STAGING_SYNC_WORKFLOW` is `unset` (staging deploys straight from `INTEGRATION_BRANCH`) → find the `STAGING_DEPLOY_WORKFLOW` run the merge started, the same way.
- **Found** → create a `github_workflow_completed` gate on that run id. Verify starts when it completes, then proves the deploy.
- **Dispatch refused, or no run after the second look** → no gate; Verify starts the trip itself.

Post one comment `landed: PR #<n> merged at <merge-sha>; staging: run <id>, gate <id>` (write `none` for what you did not get) and move the card to **Verify**. Finish.

{{> gates}}

{{> red-main}}

{{> assignee}}

{{> channels}}