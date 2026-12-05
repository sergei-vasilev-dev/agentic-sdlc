## Goal

Run [[suite]] lane [[lane]] of the release checklist on staging and write the lane result. Report what you actually saw.

{{> release-common}}

## Do

1. Read [[gate_file]]. Missing, or it says staging is down (`"stand": "down"`, or a `BLOCKED` headline for staging down) → every case of this lane `blocked` with that reason, write the files, `finish_session`.
2. Take the cases with `suite: [[suite]]` and `lane: [[lane]]`, `serial` not true, in file order. None → write a result file with an empty `cases` list and `finish_session` with "no cases in this lane".
3. Group them by role and keep each role's cases together. Sign in per role (`sign_in`, check you land on `lands_on`) and keep one session per role; a case that signs out goes last in its role's run.
4. Run each case: its `precondition` (missing → `if_precondition_missing`), its `steps`, compare with `expected`, one verdict.
5. Write `/workspace/outputs/[[suite]]-lane-[[lane]].json` (`"group": "[[suite]]-lane-[[lane]]"`, `deployed_sha` copied from [[gate_file]]) and the matching `.md`.