## Task

The specification already exists at `SPEC_PATH` on `INTEGRATION_BRANCH`, with any companion files it links. **Do not rewrite it.** Derive the planning artefacts the pipeline runs on into `PLANNING_DIR`. Run once, after the repository exists and the spec is committed; re-run only to regenerate.

{{> workspace}}

{{> github}}

**Refuse when the inputs are missing.** `SPEC_PATH` is `unset`, or the file is missing on `INTEGRATION_BRANCH` → a comment saying the spec is required (commit it, set `SPEC_PATH`) and stop. `PLANNING_DIR` is `unset` → the board alone is the plan and there is nothing to bootstrap; say so and stop. Write nothing in either case.

## Steps

The exact formats are in the examples attached to this step, in `/workspace/assets/planning-format/` (`epics.md`, `story-dependency-graph.md`, `sprint-status.yaml`, `open-questions.md`). Follow their structure and headings; the Planner parses them.

1. **Slice the spec into epics and stories.** Group the requirements into epics by the capability they deliver, and slice each epic into independently buildable stories. Every story carries: acceptance criteria (Given/When/Then), the requirement ids it realises, `Depends on`, a `Gated by:` line listing every open question the requirement cites (none → `Gated by: none`), a `Data source:` line for a story that shows or changes stored data (`real (API)` unless the spec says otherwise), and a `Screens:` line naming the reference screens it builds — from `REFERENCE_UI` or the `Screens by route` section of `DESIGN_DOC` when either exists (`none` for a story with no UI). Respect requirements the spec withdraws and anything it marks as a candidate rather than a requirement: neither becomes a story.
2. **`PLANNING_DIR/epics.md`** with stable ids `E.S` (epic number, then story number). Ids are labels the board, the status file and every later comment refer to; once landed they are never renumbered.
3. **`PLANNING_DIR/story-dependency-graph.md`**: a fenced `csv` block `story,depends_on,cross_epic` (edge `A → B` means B depends on A; one row per edge; a story with no dependency gets one row with an empty `depends_on`), then the waves, the critical path and a keystone ranking (stories by how many others transitively depend on them). Verify it is acyclic and say so.
4. **`PLANNING_DIR/sprint-status.yaml`**: `last_updated:` and a `development_status:` map with every epic (`epic-N`) and every story key (`<E>-<S>-<slug>`) at `backlog`. From then on only Verify writes it (`done`); in-flight state lives on the board.
5. **`PLANNING_DIR/open-questions.md`**: every open question the spec records, as `Q-<n>` with its status (`open` / `answered`) and the stories it gates — unless the file already exists.
6. **Readiness check**: every requirement covered by a story or explicitly withdrawn; every story with acceptance criteria and a place in the graph; no dangling `Depends on`. A prerequisite the pipeline cannot run without — `AGENTS.md` missing, or its `## Commands` or `## Testing strategy` empty — is reported, not invented: one card in **Backlog**, tagged `human-action`, saying what is missing and who provides it, assignee per "Assignee", then moved to **Human-gated**. Anything softer — a config item that does not match the repository, a document that would help but nothing reads — goes into the closing message, not onto the board.
7. **Land it.** A `branch` comment (`branch: scope/plan-bootstrap`, `base: <INTEGRATION_BRANCH> @ <sha>`, `stage: Plan Bootstrap`, `paths: PLANNING_DIR/…`), commit `docs(plan): bootstrap epics, graph and status from the spec`, push, open a PR into `INTEGRATION_BRANCH`. Merge it (method `MERGE_METHOD`) once `CI_CHECK_NAME` is green for its head, or when the repository has no CI yet — say so. With `AUTONOMY` `conservative`, leave it open for a person. A failing job naming a file you wrote is yours to fix; one you cannot get green → `blocked`, escalate, stop.
8. **Close** with one message to `ESCALATION_CHANNEL` (`unset` → a comment on the card that started this run): the counts (epics, stories, gated stories and the questions gating them, waves), the PR and whether it is merged, the `human-action` cards created, reference screens that map to no story, and what the Planner will release first (the first-wave stories with no gate, ranked by keystone).

**Formalise, never invent**: every story traces to a requirement. A requirement too vague to slice is listed in the message as a question for `PRODUCT_OWNER`, not guessed.

{{> assignee}}

{{> channels}}