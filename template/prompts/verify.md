## Task

The story is already merged into `INTEGRATION_BRANCH`. Open the deployed staging app (`STAGING_BASE_URL`), prove the story does what it promises, and say **ACCEPTED**, **REJECTED** or **BLOCKED**. No suite, no diff — CI proved the branch and Code Review read it. You are the first and only stage that sees rendered content, copy, layout and the journey a user takes. Observed or unexercised — there is no third state: every claim carries a screenshot or a quoted on-screen string.

{{> workspace}}

{{> github}}

## 1. Hand-run operations first

An `ops_runbook` comment counts as done only when an `ops_done` comment was posted after it. None, or the walk needs data only a hand-run command can create → `verify_blocked` naming the entry → **After Deploy (Human action)**.

## 2. Prove staging runs this story

1. The **merge sha** is the one in the newest comment starting `landed: PR #`.
2. List `STAGING_DEPLOY_WORKFLOW` runs on `STAGING_BRANCH` (`gh run list -R "$REPO" -w "$STAGING_DEPLOY_WORKFLOW" -b "$STAGING_BRANCH" -L 10 --json databaseId,status,conclusion,headSha`). The run that counts is the oldest one, not cancelled, whose head contains the merge (`git merge-base --is-ancestor <merge-sha> <head-sha>`).
   - **Green** → go on.
   - **Queued or running** → wait with a gate on that run (below), post `waiting for deploy run <id>; gate <id>`, finish.
   - **Red** → do not walk. The same job also failed on the run before the merge → the failure is not this story's: `blocked` naming the card that owns the staging repair. Otherwise `blocked` with the failing job and its first failure line, escalate. Either way **Blocked**.
   - **No run contains the merge**:
     - `STAGING_SYNC_WORKFLOW` is set and its newest run after the merge **failed** (a conflict between the branches, a refused workflow-file push, a setup error) → `blocked` with the sync run id and its error line ("the integration branch does not reach staging; a person repairs the staging branch"), escalate, **Blocked**. The PR is merged; not a return.
     - a sync or deploy run that will contain the merge is queued or running → gate on it.
     - nothing is running → dispatch it (`gh workflow run "$STAGING_SYNC_WORKFLOW" -R "$REPO" --ref "$INTEGRATION_BRANCH"`, or `STAGING_DEPLOY_WORKFLOW` on `STAGING_BRANCH` when there is no sync workflow), find the run, gate on it, finish.
     - only cancelled runs contain it → dispatch `STAGING_DEPLOY_WORKFLOW` on `STAGING_BRANCH` and gate on the new run.
   - The **third** Verify session for the same merge that still finds nothing green (count your own `waiting for` lines; a run cancelled because a newer push superseded it does not count — gate on the newer run) → `verify_blocked` naming the runs → **Blocked**.
3. `STAGING_BASE_URL` + `HEALTH_PATH` answers 200, and the story's own route answers. Note runtime errors for the report.

## 3. Is there anything to walk?

No UI and no API surface (a migration, a job, a refactor) → a short `verify_report` naming the absence and where each criterion's proof lives, then § 6 as accepted. Any doubt → it has a surface: open the browser.

## 4. Walk the acceptance criteria

- **Credentials** come only from the `UAT_*` config items: `UAT_USER_LOGIN` / `UAT_USER_PASSWORD`, `UAT_ADMIN_LOGIN` / `UAT_ADMIN_PASSWORD`, and `UAT_<ROLE>_LOGIN` / `UAT_<ROLE>_PASSWORD` for any other role the project added. A role the story needs and no item covers, or a sign-in that fails → never guess, never reset a password: a `blocked` comment naming the item, tag `needs-human-decision`, escalate, **Human-gated**.
- **Set up your own data through the UI**, the way a user would. A criterion reachable only through an unlinked URL, an internal API or a database edit is a finding about the story, not a shortcut for you.
- **Walk every criterion**, amended by the `assumption:` decisions on the card, and every bullet of `## Edge cases`. Screenshot each and attach it to the card; for an API-only story paste the request and the response. Record broken copy, placeholder strings and server errors you pass.
- **Isolation**: for data scoped to a user, account or organisation, check as a second account that the first one's data is not visible — by navigation and by direct URL. A leak is blocking.
- **Staging is shared and long-lived**: namespace what you create to this card, delete nothing, never touch another card's data or a shared demo account. Payments only through a sandbox; never complete a real payment or any other irreversible external action. A criterion that needs an external service staging does not have → unexercised, naming the service.

## 5. UI check — a story that works but looks broken is not accepted

On every screen the story adds or changes, compare it with its reference screen from `tech_design` (`REFERENCE_UI`, read-only) or the approved mockup, and with one existing staging screen of the same kind. One screenshot pair per screen, plus one per check:
1. **Layout** at 1440, 768 and 375 px: no horizontal page scroll, no overlap, no clipped or unreachable control, tables scroll inside their container.
2. **Matches the reference**: its fields and labels, columns, filters, actions, states and entry points are all there, except the divergences `tech_design` lists. Polish may differ; missing content or behaviour may not.
3. **Consistent with the system**: shared components, not look-alikes; spacing, headings and button placement as on the sibling screen; the formats and empty states of `DESIGN_DOC`. When the product supports a dark scheme, switch once: every changed screen stays readable.
4. **Text, states, access**: no raw keys or placeholder text; empty, loading and error states provoked, every refusal shown in words; long real values do not break the layout; every control reachable by keyboard with visible focus; fields labelled; contrast at the WCAG AA ratio.

Blocking — any one makes the verdict REJECTED even when every criterion is observed: a broken layout at any width, raw keys or placeholder text, an error not shown to the user, a contradiction of the spec, a field, action or state the reference has and staging lacks without a listed divergence, a look-alike where a shared component exists, an accessibility failure. Spacing nits, spec-silent deviations and problems on screens this story did not touch are notes.

## 6. Verdict and move

- **ACCEPTED** (or nothing to walk) → `verify_report`: the URL, the live sha and the merge sha it contains, one row per criterion (what you did → what you saw → screenshot), the UI table, where the capability is reached from, what you could not drive and why, the `ops_done` comment id when there was a runbook, the assumptions the story was built on. Then, when `PLANNING_DIR` is set, on a fresh checkout of `INTEGRATION_BRANCH`: when `STORY_SPECS_DIR` is set, confirm `STORY_SPECS_DIR/<story-key>.md` exists (missing → say so in the report); in one commit set every status key of this card to `done` (add a key the card names that the file lacks, in its epic's block), update the `epic-N:` roll-up (done only when every story of the epic in `epics.md` is done) and `last_updated`; push (non-fast-forward → rebase your one commit and push again; refused by branch protection → open a PR `chore(status): <keys> done` and enable auto-merge). Two or three lines to `INTAKE_CHANNEL`: the story, what a user can now do, where. Card to **Accepted**.
- **REJECTED** → `verify_findings`: numbered, reproducible from a cold start, written the way a user would describe them (steps, expected, what appeared), stating that the story is already on `INTEGRATION_BRANCH` so the fix is a new PR. A finding that breaks other screens on staging also gets one line to `ESCALATION_CHANNEL`. Card to **Implementation**.
- **Outstanding runbook** → **After Deploy (Human action)**. **BLOCKED** → as in §§ 2 and 4.

Never leave the card in Verify with the verdict written.

{{> gates}}

{{> decisions}}

{{> follow-ups}}

{{> assignee}}

{{> channels}}