# Why trunk-based

The pipeline started out staging-first, the way most agent pipelines do: a story branch was merged into a shared staging branch, verified there, and only then merged into main. It ran that way for weeks, on hundreds of stories, before it switched. This page is why.

## The two shapes

| | Staging-first | Trunk-based (this template) |
|---|---|---|
| Order | review → merge into `staging` → verify → merge into `main` | review → merge into `main` → sync to `staging` → verify |
| Merges per story | two, into branches that diverge | one |
| What staging runs | `main` plus every story under test, in arrival order | exactly what `main` will ship |
| Conflicts | resolved once on `staging`, again on `main` | resolved once, on the PR |
| A rejection | reverted out of `staging`, or left there while the branch waits | fixed forward by a small PR off `main` |
| A green story waiting for others | its branch falls behind `main` every day | already merged |
| Red `main` | noticed when someone looks | an event with an owner card |

## What went wrong staging-first

- **Staging drifted away from main.** Every story merged into staging resolved its conflicts there, hunk by hunk. Staging then carried content main never had, and later merges conflicted on content that existed only on staging. The sync now refuses to run when staging holds anything main lacks, and a person resets it.
- **Shared files conflicted on every merge.** When each story branch wrote its own line into the status file, that file conflicted on every merge into staging and broke the sync dozens of times in one day. In this template only Verify writes `done`, on main, after acceptance.
- **Finished work rotted.** A story that was reviewed, green and accepted still waited for its turn to reach main, and every day of waiting cost a rebase, a conflict fix and a new CI run. One such story fell about a thousand commits behind and was sent back around twenty times.
- **Two merges meant two places to be wrong.** A story could pass on staging, then fail to merge into main, or merge into main differently than it had on staging. Verify had tested something that never shipped.

## What trunk-based costs

- **Main can hold a story that is not accepted yet.** That is the real trade-off. Production stays a person's decision, made from the Accepted column; CI keeps main releasable; and risky work goes behind a feature flag. A rejected story is fixed forward within hours, not reverted.
- **Main must stay green.** That is why red main has its own webhook, its own intake workflow and its own rule: every card that hits an inherited failure waits in Blocked behind the one `main red:` card, instead of being sent back for something it did not cause.
- **Staging lags main by one sync and one deploy.** Land starts both and gates the card on them, so Verify starts when staging actually runs the merge — never sooner, and without a session sitting idle in between.

## When staging deploys straight from main

Many teams have no separate staging branch at all. Set `STAGING_BRANCH` to the integration branch and `STAGING_SYNC_WORKFLOW` to `unset`: Land then gates on the deploy run the merge started, and nothing else changes.
