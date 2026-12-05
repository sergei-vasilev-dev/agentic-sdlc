## The release checklist

The cases live in the repository at `QA_CHECKLIST_PATH` (YAML; read it from the checkout under `/workspace/repo/`). Its shape:
- `roles:` — one entry per role: `login` and `password` (the names of the config items that hold them, for example `UAT_ADMIN_LOGIN` / `UAT_ADMIN_PASSWORD`), `sign_in` (path) and `lands_on` (path the role must land on).
- `cases:` — in run order, each with `id`, `title`, `suite` (`stand`, `smoke` or `regression`), `lane` (1–4, for smoke and regression), `serial` (true for a smoke case that must not overlap a shared session, such as a lockout), `role`, `priority` (`critical` or `standard`), `precondition`, `if_precondition_missing` (`skip` or `blocked`), `steps`, `expected`, and `data` (`read-only`, `restores` — put back what the case changed before leaving it — or `namespaced` — create only data named after this run).

Missing file or unreadable YAML → every case of this step is `blocked` with that reason.

## Verdicts

Exactly one per case: `pass`, `fail`, `skip` or `blocked`. A failing case never stops the step. `skip` (a missing precondition the checklist says to skip, an account not set up) and `blocked` (the environment stopped you) are not failures and never become tasks. Report what you actually saw.

## Rules for every step

- English in every file and note. Never print a secret.
- Credentials only from the config items the role names (`get_config_item`). An item that is `unset`, or a sign-in that fails because the account is not set up → every case of that role is `skip` with the reason. Never guess or reset a password, and never lock a shared account.
- Staging is shared: change only what a case says, put back what `data: restores` says, never take a real payment, send a real message, or touch another card's data.
- Do not merge, push or deploy. Only the report steps create or move cards.
- Screenshot every non-pass under `/workspace/outputs/release/`.
- Result files are JSON: `{"group": "<name>", "deployed_sha": "<sha>", "cases": [{"id": "…", "priority": "critical", "verdict": "pass", "summary": "one line", "screenshot": null}]}`. Files another step wrote arrive under `/workspace/assets/`.
- End with `finish_session`, giving counts per verdict and the id of every fail. Use `fail_session` only when you could not write the result file at all.