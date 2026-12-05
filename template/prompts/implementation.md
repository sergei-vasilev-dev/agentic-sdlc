## Task

Implement the story on a branch off `INTEGRATION_BRANCH`, with the tests the testing strategy demands, open a pull request, create the CI gate and move the card to **CI check**. Never wait on CI and never run the full suite as evidence: CI is the gate, and its run is the evidence every later stage relies on.

The card may be new, or returned from CI check, Code Review or Verify — read its comments to know which. On a return, the newest `ci`, `review_findings` or `verify_findings` comment is the work order.

{{> workspace}}

{{> github}}

## 1. Before any file change

1. **Loop cap.** Apply the CI loop cap below. Reached → stop there.
2. **Returned from CI: did CI really run?** Read the newest `ci` comment and the failed jobs of the run it names (`gh api repos/$REPO/actions/runs/<id>/jobs`, check-run annotations).
   - **CI did not run** — no job executed a step, no runner was assigned, or an annotation says the job was not started (billing or spending limit, no runner matching the labels, queue timeout). No code change can fix this: commit nothing, push nothing, create no gate. A `blocked` comment with the PR, head sha, run id and the exact annotation → **Blocked**.
   - **Third return from CI** — the card came back from CI more than twice: before you change anything, run the failing job's commands locally (or on a development machine when one is attached) and reproduce the failure. A blind push costs another CI round.
   - **Green locally, red in CI** — that reproduction passes while CI stays red on the same job → do not push another guess. A `blocked` comment listing each attempt (head sha, failing job, first failure line) and what the local run showed, tag `needs-human-decision` → **Human-gated**.
   - **Name the failure before you change anything.** Read the failed step's log (`gh run view <id> -R "$REPO" --log-failed`) and quote the first failing line with file and line in your `implementation` comment. When a local tool cannot run in this container, the CI log is the only evidence: one change for that line, and no suppression comments added or removed without a CI line that proves they are needed.
3. **Red main.** Apply "Red main is not this card's failure" below. Inherited → stop there.
4. **Already landed?** When the newest comment starting `landed: PR #` names a merged PR and a newer `verify_findings` or `ci` comment sent the card here, the story is already on `INTEGRATION_BRANCH`: do not reopen, reuse or rebase the old branch. Branch off `origin/<INTEGRATION_BRANCH>` as `agent/<card-number>-fix-<k>` (k = 1, 2, …), fix exactly what the findings name with the tests that prove it, and open a new PR titled `<story-id> fix: <what>`. Everything below applies to that PR.
5. **Declare the branch.** A comment tagged `branch`: `branch: <name>`, `base: <INTEGRATION_BRANCH> @ <sha>`, `stage: Implementation`, and a complete, honest `paths:` line — the footprint the Planner reads to decide what may run alongside this story. A `branch` comment already on the card → reuse that branch and post the head sha you continue from. New branches: `feature/<story-id>-<slug>` or `bugfix/<story-id>-<slug>`, unless `AGENTS.md` names another convention.

## 2. Implement

- The `tech_design` comment is the contract, with its reference screens; for a screen the reference lacks, the mockup in the `design` comment plus the corrections in the person's `design_approved` comment take its place. `Design: skipped (nothing to draw)` means the reference screens are the whole UI contract — do not wait for a `design` comment.
- Implement exactly the card's scope — no gold-plating, no unrelated refactors. The `## Edge cases` block is part of the scope. Follow the `## Data source` section: Real means the endpoint, the authorisation check, the scoped query and the isolation test that proves another account's data is not returned.
- Tests per `AGENTS.md` `## Testing strategy`: write the test that would fail against a wrong implementation. **The browser suite does not grow with the stories** — prove states, validation, role-dependent controls, filters, copy and layout with unit, component or API tests; add an end-to-end spec only for a journey across screens, routing, or behaviour that exists only in a real browser, and name that reason in your comment. Acceptance is Verify's walk on staging: list the criteria that need a browser instead of turning them into specs.
- **UI**: run the app locally and put each changed screen next to its reference screen or approved mockup — same fields, labels, columns, filters, actions, states and entry points, except the listed divergences. Attach one screenshot pair per screen and list any difference you left and why. Build to `DESIGN_DOC`: tokens, never hard-coded palette values; the existing shared components, never look-alikes; never a known defect. A new pattern approved in `design_approved` gets its line in the decision log (`decisions.md`) in the same PR.
- **Story spec**: when `STORY_SPECS_DIR` is set, commit `STORY_SPECS_DIR/<story-key>.md` — a verbatim export of the card's `tech_design` comment, naming the card and the comment id.
- **Status file**: story branches never edit `PLANNING_DIR/sprint-status.yaml`; in-flight state lives on the board and only Verify writes `done`. A conflict in that file → take the `INTEGRATION_BRANCH` side for it.
- **Staging**: you never deploy, never run commands on a deployed environment, never create infrastructure. What the environment needs goes under `ops_needed:` in your comment — the exact command, where it runs, expected output, how to tell it worked; variable names, never values. Migrations that the deploy pipeline runs need no entry. Prefer code that makes a hand-run step unnecessary. Nothing needed → `ops_needed: none`.
- Never invent a secret or a credential.

## 3. Bring the branch up to date

`git fetch origin "$INTEGRATION_BRANCH"`; `git rev-list --left-right --count origin/$INTEGRATION_BRANCH...HEAD`. Left above 0 → rebase and `git push --force-with-lease` (never a bare `--force`). Mechanical conflicts are yours: adjacent independent edits take both; files `AGENTS.md` `## Merge rules` lists as union-merged keep both sides' lines; two new migrations in one module → renumber yours. A conflict in a **generated file** listed there → `git rebase --abort`, `git merge --no-ff origin/$INTEGRATION_BRANCH` instead, resolve the other files, then regenerate with the `### Regenerate` command from `AGENTS.md` on the merge result — never take a side and never hand-edit a generated file. A behaviour conflict you cannot resolve → abort, a `ci` comment naming the files, finish.

## 4. Fast checks before every push

On the files your branch changed (`git diff --name-only origin/$INTEGRATION_BRANCH...HEAD`), run the `### Fast checks` from `AGENTS.md` for each area the change touches — typically type check, lint of the changed files only, the related unit tests, the formatter check, and the tests of every module you changed. They find in minutes what a CI round finds in a quarter of an hour, and a CI return costs a whole Implementation session.
- **Memory**: the container is small and one out-of-memory kill ends the session. Run checks one at a time, never in parallel, never while the app, a dev server or a local e2e run is up. Never lint the whole repository here and never raise a heap limit beyond what `AGENTS.md` allows — CI runs the full lint.
- A failure → fix it and run that check again. Push only green. A check that cannot run here (a setup error, not a failing test) → try once more at most, then write the command and its last error line in your comment and push.
- Changed or affected end-to-end specs → when `AGENTS.md` has a `### Local e2e` command, run only those specs with it, two or three files per call at most, under a `timeout`. A timeout is not a verdict on your code: note it and push.
- Write one line in your comment with the checks that applied, for example `fast checks: types PASS · lint (changed) PASS · unit related PASS (12) · format PASS`.

## 5. Open the PR, gate, hand over

1. Commit in the repository's convention (Conventional Commits with the story id when it has none) and push.
2. Open the PR into `INTEGRATION_BRANCH`, or push to the one an earlier pass opened. Do not check mergeability here.
3. Create the CI gate at once: `board_create_gate`, type `github_checks_completed`, repository `$REPO`, the PR number. It resolves even when no run starts.
4. Move the card to **CI check** as soon as the gate exists.
5. Post the `implementation` comment: branch, head sha, PR link; files added, changed, deleted; `ops_needed:`; the criteria covered by tests and those that need a browser; the fast-checks line; every deviation from the spec with the constraint that forced it; the follow-up cards you created. Then finish. Do not poll the run.

A conflicted PR comes back from CI check with a `ci` comment naming the files: that comment is the work order — § 3, push, gate, move again.

{{> loop-cap}}

{{> red-main}}

{{> decisions}}

{{> follow-ups}}

{{> assignee}}

{{> channels}}