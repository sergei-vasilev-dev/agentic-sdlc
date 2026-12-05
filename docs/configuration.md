# Configuration

Every value below is a Flow config item in the installed project. Items marked *install* are asked for when the template is installed; the rest have defaults you can change afterwards. `unset` means "not configured", and every stage has a written rule for that case.

## Branches, CI and staging

| Item | Default | Meaning |
|---|---|---|
| `INTEGRATION_BRANCH` | install (`main`) | the trunk |
| `STAGING_BRANCH` | install (`staging`) | the branch the staging deploy builds; equal to the trunk when staging deploys from it |
| `STAGING_BASE_URL` | install | the shared staging app |
| `HEALTH_PATH` | install (`/health`) | answers 200 when staging is up |
| `CI_CHECK_NAME` | install (`ci`) | the required PR check |
| `MAIN_CI_WORKFLOWS` | install (`ci`) | workflows whose push runs on the trunk decide whether main is green |
| `STAGING_SYNC_WORKFLOW` | install (`sync-to-staging.yml`) | merges the trunk into the staging branch; `unset` when staging deploys from the trunk |
| `STAGING_DEPLOY_WORKFLOW` | install (`deploy-staging.yml`) | deploys the staging branch; needs `workflow_dispatch` |
| `NIGHTLY_E2E_WORKFLOW` | `unset` | the nightly full browser run; its failures become `nightly red:` cards |
| `E2E_JOB_NAMES` | `e2e` | CI jobs that run browser specs; a flaky one gets one rerun |
| `MERGE_METHOD` | `merge` | `merge`, `squash` or `rebase` |

## Flow control

| Item | Default | Meaning |
|---|---|---|
| `AUTONOMY` | install (`autonomous`) | `autonomous`, `balanced` or `conservative` |
| `PLANNER_WIP_CAP` | install (6) | most cards in flight between Tech Design and Verify, and the most released per cycle |
| `PLANNER_OPEN_PR_CAP` | install (10) | most story PRs open at once |
| `CI_LOOP_CAP` | 3 | returns after the last human decision before a person decides |
| `RUNNER_TEAM_ID` | `unset` | the project team every card is assigned to; `unset` = round-robin over agent members |
| `PRODUCT_OWNER` | install | who answers product questions |
| `DELIVERY_LEAD` | install | who answers credential, access and delivery questions |

## Repository paths

| Item | Default |
|---|---|
| `SPEC_PATH` | `docs/product/PRD.md` |
| `PLANNING_DIR` | `docs/planning` |
| `DESIGN_DOC` | `docs/design/DESIGN.md` |
| `REFERENCE_UI` | install (`unset`) — a deployed reference front or a design file |
| `STORY_SPECS_DIR` | `docs/stories` |
| `QA_CHECKLIST_PATH` | `docs/qa/release-checklist.yaml` |

## Chat and accounts

| Item | Default | Meaning |
|---|---|---|
| `ESCALATION_CHANNEL` | install (`unset`) | escalations, assumption notices, the unblock digest |
| `INTAKE_CHANNEL` | install (`unset`) | Chat Intake listens here for `triage`; reports and acceptance notes land here |
| `UAT_USER_LOGIN` / `UAT_USER_PASSWORD` | install / secret | ordinary test user on staging |
| `UAT_ADMIN_LOGIN` / `UAT_ADMIN_PASSWORD` | install / secret | administrator test user on staging |
| `UAT_<ROLE>_LOGIN` / `UAT_<ROLE>_PASSWORD` | add your own | further roles; attach them to Verify and the Release Check steps |

## Schedules (UTC)

| Workflow | Default cron |
|---|---|
| Planner | `0 7-19/2 * * 1-5` — every two hours on weekdays; a cycle with nothing to do exits in one line |
| Unblock Digest | `0 9 * * 1-5` |
| Progress Report | `0 8 * * 1` |
