## Goal

Check that staging is up, run the `stand` cases, and record the deployed commit, so the lanes after you can start.

{{> release-common}}

## Do

1. `STAGING_BASE_URL` + `HEALTH_PATH` must answer 200. Record the deployed commit when the health response or a version endpoint carries one (`deployed_sha`; `unknown` otherwise).
2. Run every case with `suite: stand`, in file order. Do not sign in unless a stand case says so.
3. Write `/workspace/outputs/release-stand.json` (`"group": "stand"`, plus `"stand": "up"` or `"down"`) and `/workspace/outputs/release-stand.md`.
4. Staging does not answer → `"stand": "down"`, every case `blocked`, write both files, then `finish_session` — not `fail_session`: the lanes must still run and report blocked.