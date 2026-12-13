# Field notes

These notes come from the production project this pipeline grew out of: more than 700 cards, up to eight agent sessions working one repository in parallel, and every stage measured from its own run history. Each rule below is in the template because its absence cost something real. The numbers are the ones that justified the change at the time.

## Planning

**Cap open pull requests, not only work in flight.** With 24–43 PRs open at once, each accepted story took 0.8–2.0 conflict returns. With 17 or fewer open, it took 0.2–0.7. → `PLANNER_OPEN_PR_CAP`.

**Never hold finished work for a collision.** One story had green CI, a clean review and an acceptance, then sat in Blocked for days, held by file collisions and the cap. It was sent back about twenty times and fell about a thousand commits behind main. → Collisions and caps decide whether work starts, never whether a card with a PR may return.

**A footprint is a list of files, not an area.** Refusing candidates on labels such as "the admin screens" idled workers while eligible stories waited. → Two cards collide only when they edit the same file.

**Generated files never collide.** About a dozen API stories queued behind one card because they all regenerated the same API schema, while half the workers stood idle. → Generated files are regenerated on the merge result; only their source files can collide.

**New migrations in the same module never collide.** A green, clean card sat in Blocked for 14 planner cycles over a migration number clash. → Whoever merges second renumbers.

**Cards waiting on CI hold no slot.** At one point 11 of 17 cards in flight were waiting on CI with no agent working on them, and the cap stopped every release while 59 stories were eligible. → Landing holds no work-in-flight slot; its footprints still count.

**Quit early when nothing can change.** 69 of 321 planner runs in a month changed nothing, and on a board of several hundred cards a full cycle had grown expensive. → A quick exit on three column-filtered counts, and no full-board reads.

**One story, one card.** A planner that did not search Human-gated and Blocked before creating cards built four stories twice, with duplicate PRs. → Search every column, archived included, by story id and tag.

## CI

**Wait with gates, not sessions.** A session that polls CI holds one of a handful of workers while doing nothing. → Every wait is a Flow gate; the next stage starts when the run completes.

**Red main is not the card's failure.** One red commit on main failed every PR for an hour and a half; nine cards hit the loop cap and eight sessions were spent on a failure none of them caused. → Compare with main first; an inherited failure waits in Blocked behind one `main red:` card.

**One rerun for flaky end-to-end failures.** In one week, 243 of 534 returns from CI were end-to-end failures, and 151 CI comments named a flaky test, a timeout or a lost runner. → One rerun when the failing spec is not one the PR touched.

**CI that never started is not a code failure.** Jobs that never ran (a billing limit, no matching runner) sent cards back to Implementation, where no code change could help. → Blocked, and back once CI runs again; not a return.

**Fast checks before every push.** In one week about 160 returns from CI were type, lint, unit or backend test failures that local checks find in minutes, each costing a full implementation session. → `### Fast checks` in `AGENTS.md`, run on changed files before every push.

**Respect the container's memory.** One morning, 13 of 19 implementation sessions were killed for memory inside a whole-repository lint whose heap the agents had raised. → Lint changed files only, one check at a time, never above the documented heap.

**A read-only stage stays read-only.** A CI-reading stage once pushed a fix itself, left the card without a gate, and the result was lost. → CI Check never changes code.

**Getting a credential is not a retry.** Four cards reached the loop cap with "first failure line not verified" because their two attempts were spent on authentication errors. → Refresh the token first, then read the log.

## Review and acceptance

**Re-review only the delta.** In one week, 226 reviews re-read a PR that already had a clean verdict. → `CLEAN @ sha`, and a merge-only delta passes without a full review.

**Only Verify writes `done`.** Story branches writing their own status line made that file conflict on every staging merge and broke the staging sync dozens of times in one day. → In-flight state lives on the board.

**GitHub's server-side merge ignores merge drivers.** A union-merged file conflicted on GitHub even though a local merge was clean. → Land merges the trunk into the PR locally.

## Running agents

**Do not install what the agent never reads.** BMAD was switched on for the design, build, review and planning steps, and installed into every one of their sessions. The session logs showed the agents never opened it: they worked from the step's own text. When BMAD 7 shipped, it removed the commands the prompts still named and replaced `epics.md` and `sprint-status.yaml` with a `tickets/` tree, so an agent that did open it could have started planning outside the board. → BMAD is off on every step, and the build refuses a step that enables a method its instructions never use.

**One comment per session.** One session posted the same comment 90 times, and the real design and decision comments dropped out of the window later stages read. → Check for your own comment before posting again.

**A broken account is not a broken card.** Two cards sat for three to four hours after one runner account's login expired, while every other member finished cleanly. → One re-trigger, so the next run goes to another member.

**Your prompt is on your command line.** A local test script stopped its stack by matching process command lines, and the agent's own command line contained its prompt, which named those processes. The script killed the agent. → Keep process names out of prompts that run such scripts, or make the script match by PID.
