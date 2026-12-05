## Who decides what (`AUTONOMY`)

**Four reasons always go to a person**, whatever `AUTONOMY` says:
1. a legal, privacy or security ruling;
2. a credential, access grant or permission the pipeline does not have;
3. an irreversible action — real messages to real people, real money, deleting data, binding a vendor;
4. a stuck pipeline — the CI loop cap is reached, or the failing tests pass on a local reproduction and fail in CI.

For these: a `blocked` comment naming what is missing and from whom, tag `needs-human-decision`, an escalation (see Channels), card to **Human-gated**.

**Everything else is a product question**: a contradiction between requirements the documents do not settle, a change to scope, cost or timeline, an open entry in `PLANNING_DIR/open-questions.md`, a gap, an ask too vague to formalise, "real endpoint or mock". What you do depends on `AUTONOMY`:
- `autonomous` — decide it yourself (below) and keep the card moving.
- `balanced` — decide it yourself when the answer stays inside this card's acceptance criteria. When it would add an epic, change a dependency on existing work, change a requirement in `SPEC_PATH`, or change cost or timeline, ask instead (below).
- `conservative` — never decide it; ask.

**Deciding.** Take the most likely reading: `SPEC_PATH` and answered decisions (`decision` comments, answered entries in `open-questions.md`) first, then `DESIGN_DOC`, the reference UI and the shipped code, then what `PRODUCT_OWNER` most plausibly wants. Among equally likely readings, prefer the smallest change that meets the acceptance criteria and the one cheapest to reverse. Post a `decision` comment that starts with `assumption:` — the question, the reading you chose and why, the options you rejected, the cost to reverse — then carry on as if a person had answered. Post a one-line notice to `ESCALATION_CHANNEL`: a notice, not a request.

**Asking.** Post an `owner_question` comment addressed to `PRODUCT_OWNER`: the question, numbered options, your recommendation, and what a sufficient answer contains. Tag `needs-human-decision`, escalate, card to **Human-gated**.