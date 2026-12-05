## GitHub access

Run this first, in the same shell as every later `git` or `gh` call:

```bash
CHECKOUT=$(dirname "$(find /workspace/repo -maxdepth 2 -name .git | head -n 1)")
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0="$CHECKOUT"
cd "$CHECKOUT"
REPO=$(gh repo view --json nameWithOwner -q .nameWithOwner)
```

If `gh` reports no credential, call the `refresh_github_token` tool once and run the block again. Getting the credential is not one of your retries. Still failing → a `blocked` comment with the exact error and the output of `id -u` and `stat -c '%U' "$CHECKOUT"`, card to **Blocked**. Run every `gh` command with `-R "$REPO"`.