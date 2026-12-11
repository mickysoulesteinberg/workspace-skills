# What each file in a session directory is for

A quick reference so an agent that has loaded only one of `quest` / `tidy-quest` / a close-out skill still gets these conventions right, instead of inferring them from a filename. Consumers: `quest` and `tidy-quest`.

| File | What it is | Who edits it, how |
|------|------------|--------------------|
| `current-state.md` | Live truth. The single file a resuming agent should need. Its frontmatter holds the session's name, start time and, for a fork, the origin's folder. | Edited in place, continuously, by whoever is working the session. Owns Context, Goal, Where we are, Rules, Resources, Come back to. Curated by `tidy-quest`. The frontmatter is the exception: the bootstrap script writes it and `close-quest` reads it, and agents keep it as it is. |
| `timeline.md` | Permanent, append-only history. Never deleted, at any point in the session's life, by any skill. | Append-only — one dated line per durable change. Never curated, never swept, never edited in place. The one place a *correction* to an earlier claim is a new dated entry, not a rewrite. |
| `followups.md` | Real work, explicitly **out of scope for finishing in this session** — not this deliverable's own later phases. | Appended to when something is decided "not now." Read by the project's close-out skill, if it has one, folded into the task list of its summary, then deleted. |
| *everything else* | Deliverables and working docs the session accumulates — a draft plan, an analysis, a proposal, another skill's output. | **Indexed in `docs/README.md`**, one entry per file, wherever the file sits. See below. |

`current-state.md`, `timeline.md` and `followups.md` are the three **core files**. They always sit at the top of the session directory and need no index entry. Sessions started before that frontmatter existed hold the same facts in a `session.yml` instead; it counts as a core file too, and nothing writes a new one.

## Where other files go, and the index

A file whose path another skill or the project's settings names stays at that path. Every other new file goes in the session's `docs/` folder.

Every file other than the core files gets an entry in `docs/README.md`, wherever it sits, when it is first written. The entry says what the file is (and where it came from), its owner, whether it is live or a record, and when it's useful. `reference-docs.md` in this folder says what an entry and the file itself carry. The entry is written in plain words; there is no "read every time" marker. If a resuming agent must read a file before the next step, `current-state.md` says so beside that step.

`current-state.md`'s Resources table lists only things outside the session folder, plus one row pointing at `docs/README.md`.

## Ownership

Every index entry, and every Resources row, names an owner. **This section is the canonical definition** — skills cite it rather than restating the values.

| Ownership | Meaning | How an agent writes to it |
|---|---|---|
| `agent` | working surface the agent maintains | directly |
| `user` | content the user authors | propose the text; never edit silently |
| *(empty)* | external reference — a web page, a ticket, another session's log | not applicable; nothing here writes to it |

Default it rather than asking: files the agent created are `agent`, files the user created or pasted are `user`. State it in the entry so the user can correct it.

**An agent does not rewrite the user's deliverables.** That rule protects their **authored** content from agent edits. It does not exempt a deliverable from receiving a decision the user and the agent just agreed to — a missing decision is not authored content, it is content the file is missing.

**Older sessions** may still carry Resources rows for files inside the session folder, some marked `every time` or `if relevant`. Leave them until `tidy-quest`'s Reconcile moves them into `docs/README.md`; read an `every time` row as "the next step needs this file".

## Which "later"? (the `followups.md` test)

"Later" names two horizons and the phrasing usually doesn't separate them — "for later," "at the very end," "come back to this" read both ways.

- **Later *this session*** — a phase of the current deliverable that just hasn't happened yet (e.g. "verify these three risks before implementation," when that verification is already part of the plan this session is building). This is an open item in `current-state.md`, not `followups.md`. It stays with the deliverable it belongs to — its own PRD/plan file, or `current-state.md`'s Where we are / Come back to — even when it's framed as "not this session."
- **Beyond *this* session** — genuinely unrelated work that came up in passing. This is `followups.md`.

Before writing an entry, check `current-state.md` (and the deliverable's own file, if one exists) for an item already covering the same work. If the phrasing still doesn't settle the horizon, ask — don't guess and don't default to the broader reading. Getting this wrong isn't visibly wrong from here: a misfiled entry looks correct in either file, and the cost lands later, when the close-out skill folds `followups.md` into its summary's task list and live deliverable work quietly becomes deferred work.

## Writing a followups.md entry

Each entry is a prompt for a later reader who wasn't here: what the work is, why it matters, where (file and line), and the options if it's a decision. Follow the task-line guidance in the `handoff-prompt` skill's `prompts.md`. Write it in the moment you decide it's a "not now", with what you know then.

## Paths written into a session doc

A session dir may be written on one machine and read on another, where the roots differ in both username and parent folder. So any path written into a session file is either **relative to a repo root** or **re-derived at write time** (`git rev-parse --show-toplevel`). Never copy an absolute `$HOME`-rooted path forward from a prior session — that includes carrying one across a fork, which is how it usually happens.

This applies to every session file, including `current-state.md`'s Resources table and `docs/README.md`, the two places that list paths.

**Several repos in play.** "Repo-root-relative" only says enough when there is one repo. When a session's work touches another repo, write `<repo-name>/<path from that repo's own root>` — one path string, not a separate repo column. An unprefixed path means the project the session belongs to. Define the prefix as *the repo's name*, never as a path relative to whatever parent the repos happen to share: that parent differs by machine, which is the same portability problem this whole section exists to avoid.
