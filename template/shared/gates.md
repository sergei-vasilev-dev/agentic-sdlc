## Waiting without holding a worker

Never poll or sleep waiting for CI, a deploy or a sync: a waiting session holds one of the project's workers and does nothing. Wait with a gate:
1. `board_create_gate` — type `github_checks_completed` for a pull request (repository and PR number), `github_workflow_completed` for a workflow run (repository and run id).
2. Move the card to **Backlog** and straight back to the column it is in (or on to the next column, when the step says so). The column's workflow now starts when the gate resolves, not before.
3. Post one line naming what you wait for and the gate id, and finish.

A resolved gate means *completed*, not *green*: the next session reads the result.