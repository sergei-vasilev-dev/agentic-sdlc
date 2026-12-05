## Goal

Run the smoke cases marked `serial: true` — those that must not overlap a shared session, such as a lockout or a status change of a shared record. They run only after every smoke lane has finished.

{{> release-common}}

## Do

1. Read `/workspace/assets/release-stand.json`. Missing or `"stand": "down"` → every serial case `blocked`, write the files, `finish_session`.
2. Run the cases with `suite: smoke` and `serial: true`, in file order. A lockout case uses only an account the checklist names for it — never a shared role account; none named → `skip`. Never change the status of a shared record the checklist does not mark as test data.
3. Write `/workspace/outputs/smoke-serial.json` (`"group": "smoke-serial"`) and the matching `.md`.