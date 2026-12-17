---
name: quest
description: Opt-in entry point for a piece of work that spans several chats (a "quest") — creates or continues its working session dir under logs/agent-sessions/_current-*/, forks a tangent into its own session mid-conversation, and routes in-flight notes and artifacts to that dir instead of memory. Invoke via /quest, with a session's name or path to continue it.
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/session-bootstrap.py *)
---

# quest

Claims (or resumes) a working session dir under `<project root>/logs/agent-sessions/_current-*/`, keeps in-flight artifacts routed to that dir instead of memory, and forks a live session mid-conversation when a tangent deserves its own dir. `current-state.md` is the file that actually carries live truth — a close-out skill, if the project has one (its settings may name it), reads from the session dir at the end and finalizes it.

A quest can span many chats. Each chat either starts the quest's session dir or resumes it, and this skill's files call that dir "the session" throughout.

**Status:** still being fitted to projects other than the one it was built in. When an instruction here doesn't fit the project you're in, ask the user rather than guessing.

**Files this skill uses** live in its own folder, `${CLAUDE_SKILL_DIR}`. For what each session-dir file is for — including `followups.md`, which this skill's body never fully explains — `Read` `${CLAUDE_SKILL_DIR}/references/session-files.md`.

**Writing files:** before writing `current-state.md` or other session-dir files, follow the project's own rules for writing files (its `AGENTS.md` or `CLAUDE.md`).

---

## Invocation Modes

**Bootstrap** — full protocol (Steps 1–2 below). Triggered when:
- The user runs `/quest`, with or without a path to an existing session
- Any user message that names **`quest`** as a skill (including when task context rides along in the same message) — **hard gate:** read and follow this skill before any other work, even when task context is in the same message. Invoking the skill does not delay work; skipping it does.

This is **opt-in**, not run automatically on every message.

**Fork** — mid-session, when the user says something like "go ahead and fork," "split this off," "let's make this its own session" while a `_current-*/` dir is already live and being worked in. Full protocol in `${CLAUDE_SKILL_DIR}/references/fork-protocol.md`. Fork writes the child's `current-state.md` itself, as a prompt for an agent with none of this conversation: follow `prompts.md` in the `handoff-prompt` skill folder (`${CLAUDE_SKILL_DIR}/../handoff-prompt/prompts.md`) and `coherence.md` in the `coherence-check` skill folder (`${CLAUDE_SKILL_DIR}/../coherence-check/coherence.md`). It does not invoke `tidy-quest` on either session — see that file's opening for why the origin is deliberately left uncurated. **After fork:** continue the **origin** in this chat; the user opens a new chat for the child when ready (`fork-protocol.md` § After fork).

When a session is already underway in this conversation, treat an explicit split-off request as Fork rather than Bootstrap, and a vague re-invocation as a question — ask what the user wants rather than starting a duplicate session.

---

## Bootstrap Protocol

**Step 1 — Find or create the session dir**

The order, each part described below:

1. **The invocation names a path** to an existing session: resume it (**Continuation-by-path detection**). The path settles the project; skip 2.
2. **Pick the project** with `--choose-root` (**Which project**), read its instructions, and print its settings (**Project settings**).
3. **The invocation names an existing session** by name: resume it (**Continuation by name**).
4. **Otherwise**, create a new session (**New session path**).

**Which project.** Call the project the session goes in `$ROOT`; sessions go under `$ROOT/logs/agent-sessions/`. A continuation path settles it (below). Otherwise run, from the conversation's working directory, passing with `--open` every working directory of this conversation (the primary one and any additional ones):

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/session-bootstrap.py --choose-root --open "<dir>" ["<dir>" ...]
```

It prints one result line. `ROOT: <path>` is the project: use it. Outside a git repository it starts from the working directory itself; if it exits with an error instead, show the error and ask the user where the session should go. `ASK: <paths>` means the user's settings rule out the current folder or leave a choice among the open folders (all the user's options when none of them is open): ask the user which of the listed folders to use, or where the session should go when none is listed. Follow the result rather than judging the project yourself; state which project it is. The script starts from the git repository containing the working directory and applies the optional `never` and `options` folder lists in the user's `~/.agents/skill-settings/quest.md` (the `docs/settings.md` file in the repo these skills come from explains them).

**Read the project's `AGENTS.md` (or `CLAUDE.md`) now if it isn't already in context.** Only the *primary* working directory's instructions load automatically at conversation start. When the session's project is an additional working directory, its own instructions never load, so its working preferences and layout are absent until read deliberately. Applies to any additional working directory whose conventions the session's work will touch, not just `$ROOT`.

**Project settings.** As soon as `$ROOT` is settled — from `--choose-root`, the user's answer to its `ASK`, or a continuation path below — print the project's settings and follow them for the rest of the session:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/session-bootstrap.py --root "$ROOT" --show-settings
```

The settings live in `$ROOT/.agents/skill-settings/quest.md`, written by the user. They override this skill's defaults and, on anything about sessions, the project's `AGENTS.md`. They can change how sessions are named or found, which close-out skill the project uses, and anything else here. Run this before naming a new session, because the settings may say how to name it. No file means the defaults below apply unchanged.

**Continuation-by-path detection.** **First** — before `--choose-root` and the detections below — check whether the invocation itself names an existing session — a `_current-*/` dir, or a file inside one (`current-state.md`, `timeline.md`). A path is a continuation: resolve it to `$SESSION_DIR` and take the **Resuming path** below. This is the *only* place a continuation gets named by path — nothing downstream asks for one. The path also settles `$ROOT`: it is the folder above the path's `logs/agent-sessions/`.

It matters most when the invocation arrives from a different project's working directory than the session belongs to. The path is then the only thing connecting the two, which is exactly why no other instruction came with it. Read the session before asking anything, then state the goal and current next step back **in your own words** — a restatement, not an echo. If the message still leaves the intent genuinely open (continue here / context only / wrong session), ask; if it doesn't, just continue.

**Descriptive-slug detection.** A session should get a descriptive name rather than defaulting straight to a random color-animal pair, whenever the topic is already clear from the conversation so far. Derive a short kebab-case slug from the conversation's actual topic and pass it as `--slug $SLUG`. When the project's settings say how to name a session (for example, after a ticket key in the start message), their rule wins. Do not ask the user to approve the name first — it's a session dir name, not a durable artifact. Fall back to the random color-animal pair only when the topic genuinely isn't established yet (e.g. `/quest` invoked as the very first message with no other context).

**Continuation by name.** If the user names a session rather than giving a path, look in `$ROOT/logs/agent-sessions/_current-*/`. Match against each session's `name`, ignoring case: the name it was created with, without the `_current-MMDD-` prefix, stored in its `current-state.md` frontmatter (in an older session with no frontmatter, in its `session.yml`). The folder name without that prefix matches too. If two open dirs match, ask which to join. A path wins over a name.

**Default is always a new session.** Continuation only happens when the user explicitly names a specific existing dir — by name or by path (see the detections above). The bootstrap script never joins an existing dir: it creates a new one, or stops when an open session has the same name (below). If the user doesn't name a dir, run bootstrap. The only question to ask first is which project, when the script says `ASK` (**Which project** above). Don't ask for Claude usage or cost, the machine or the tool: sessions don't record them. Don't list other open session dirs for the user to choose from; the only one that matters is one with the same name, which the script reports before creating anything.

Once the session dir is set, pick up from what the user said alongside the invocation. Don't ask them to restate goals they already gave.

**New session path:** Run bootstrap with `--root`, plus `--slug` when a name was derived.

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/session-bootstrap.py --root "$ROOT" [--slug $SLUG]
```

Put the actual project root in place of `$ROOT`, quoted (paths can contain spaces). Read the output, extract the slug, confirm the dir was created. Set `$SESSION_DIR`.

**The script creates, or stops on a duplicate name.** It makes `_current-MMDD-<slug>/` with `--slug`, or `_current-MMDD-<color>-<animal>/` without it (suffix `-2`, `-3`, … if that dir already exists), and writes `current-state.md` with frontmatter holding the session's `name` and `started_at`. It never joins an existing dir. If an open session already has the same name, it prints `SAME-NAME: <path>` and creates nothing: tell the user, and offer to continue that session instead. Rerun with `--allow-same-name` only if they want a second session with that name.

**Resuming path:** Use the named dir as `$SESSION_DIR`. Read **`current-state.md`** (live truth), then whatever `current-state.md` says to read before the next step — and no others until the work needs them; `docs/README.md` says what the other session files are. Do **not** load `timeline.md` unless troubleshooting or the user asks. Do not run bootstrap.

Then tell the user the job and the next step in your own words, written for someone who hasn't seen the work recently (`coherence.md` in the `coherence-check` skill folder, `${CLAUDE_SKILL_DIR}/../coherence-check/coherence.md`). Name anything the files left you unable to work out — an undefined term, a pointer to another session, a decision with no options — and offer to fix `current-state.md` before starting.

**Skills from earlier chats aren't loaded in this one.** The session's files can make it feel like the middle of the work, but this is a new conversation. Usually you'll need to invoke the skills the quest's work involves, and anything the project's instructions require before that kind of edit, before acting on the next step. Where we are should name any skill the next step needs; when it doesn't, work out which apply from the work itself. When a skill run was in progress, invoke it again and pick up at the step named. A draft a skill produced doesn't replace running the skill.

**Step 2 — Reinforce session dir routing**

Hold this rule throughout the session: anything the user asks you to remember, any note or task they hand you, any artifact produced — write it to `$SESSION_DIR/`, not to memory. If the user says "remember this" or "keep a note of that," write a file in the session dir immediately. The session dir is the single source of truth for in-flight work. Net-new docs and drafts go to `$SESSION_DIR`, even when the work belongs to a ticket or a project folder, unless the user asks to put them there now. Promotion into the project happens at close-out.

**Where a session file goes, and its index.** A file whose path another skill or the project's settings names stays at that path. Every other new file goes in `$SESSION_DIR/docs/`. Every session file except the core ones (`current-state.md`, `timeline.md`, `followups.md`, and an older session's `session.yml`) gets an entry in `$SESSION_DIR/docs/README.md`, wherever the file sits, written as `reference-docs.md` says (`${CLAUDE_SKILL_DIR}/references/reference-docs.md`). Add the entry when you first write the file. `references/session-files.md` § Ownership defines the owner values.

**The concern is that unfinished thinking must not ship — creating a stray file is only one way that happens.** In-flight state — what you are mid-way through, what you plan to check next, why something is currently expected to fail, a measurement taken while investigating — goes to `$SESSION_DIR`, never into a comment added to a committed repo file. That includes a file you are already editing for good reason: adding a note there creates nothing and feels like putting it nowhere, which is exactly why it gets through. Session state is provisional and personal; a repo comment is permanent, unowned, and nothing re-reads it — a comment carrying a *prediction* is the worst case, since it reads as authoritative right up until someone checks. If the finding is durable and belongs to the project, it goes to its real home — a doc, a ticket — not a comment near the code. Narrow exception: when knowingly committing something incomplete, a comment telling a teammate what is unfinished is warranted. That is an explicit decision, not a default.

**Continuable sessions (default):** Bootstrap seeds `current-state.md` (with its frontmatter) + `timeline.md` from `${CLAUDE_SKILL_DIR}/references/`. Every session is continuable — stop on a dime, resume later by naming the session or giving its path in a fresh chat, then reading **current-state**, plus whatever it says to read.

**`current-state.md`:** Live truth. Edit sections **in place** so the file stays accurate. Follow the HTML comment just below its frontmatter. When the user points at a file outside the session dir, add it to the **Resources** table (what it is, owner, how to use it). Files inside the session dir are indexed in `docs/README.md`, not in Resources. If a resuming agent must read a file or invoke a skill before the next step, say so in Where we are, beside that step. The frontmatter at the top is written by the bootstrap script and read by `close-quest`: keep it exactly as it is, including when rewriting the rest of the file.

- **`## Context`:** What a fresh agent needs to understand the situation. It opens with what the work is, in plain words; then the facts and answers to questions that still matter. Keep it short; rewrite a fact when it changes and remove it once it no longer affects the work.
- **`## Goal / definition of done`:** The quest's own DoD, from what the user says the quest is for — empty until they say. Material they point at (an issue, a spec, a ticket) is context for why, not the goal. Asked what's left, answer against Goal; if it's empty, say so rather than using the material's criteria. Rewrite in place; keep short and broad — closer to acceptance criteria than a task list, changes rarely, rough guideline of 1-5 bullets.
- **`## Where we are`:** Status + next pointer only — no restated ask or DoD narrative. Name beside the next step any skill it involves, and the step a skill run is at ("invoke `/x` first, at Phase 2"). When the next step is done, suggest which `## Come back to` item looks next and ask before starting it.
- **`## Rules`:** Standing instructions for how to work in this session. A rule stays until the user drops it.
- **`## Come back to`:** Small sub-tasks of the DoD worth not losing — not full deliverable phases (`followups.md` is for work out of scope for this session entirely). New items go at the bottom and work starts from the top, unless the user says otherwise. Write each item so a later agent can act on it without this conversation, as `prompts.md` § Task lines says. `tidy-quest`'s Sweep applies promote-or-delete to the items its Checkpoint bears on; age in this list is not a signal.

**`timeline.md`:** Append one dated line only on durable changes (decision/resource/milestone / explicit "update for later"). When a durable decision is written into `current-state.md`, append the timeline line in the **same turn** — do not wait for `tidy-quest` or a fork. Checkpoint remains the backstop for decisions still only in conversation. Do not put rules or current truth here — permanent, never deleted by any skill at any point in the session's life.

**`followups.md`:** Real work explicitly out of scope for finishing *this* session — not this deliverable's own later phases. See `references/session-files.md` for the full "which later?" test; getting this wrong looks correct in either file at the time, so check that reference rather than guessing when the horizon is ambiguous.

**Legacy `session-notes.md`:** If a session still has `session-notes.md` and lacks `current-state.md`, on first touch **fold** any `## Current state` (or equivalent) into `current-state.md`, below its frontmatter; move leftover narrative into `timeline.md` as one dated block **or** rename to `session-notes.archive.md` as non-truth archive. Do not keep dual truth. Session-notes are never the home for Goal.

**Mid-session note-taking:** Prefer updating `current-state.md`, and when that write is a durable decision, append the timeline line in the same turn. Do not treat session notes as an append-only debate log.

**Mid-session tasks:** When the user asks to "add a task" or "note that for later," hold it in context and include it at close-out. Do not park tasks only in `timeline.md`. If tasks accumulate and there's real risk of losing them before close-out, note them under `## Come back to` in `current-state.md`.

---

## References

All in `${CLAUDE_SKILL_DIR}/references/`.

| File | Load when |
|------|-----------|
| `fork-protocol.md` | Fork mode triggers |
| `session-files.md` | Before writing session-dir files; routing a "for later" item |
| `reference-docs.md` | Writing a session file or its `docs/README.md` entry (also loaded by `tidy-quest` and `close-quest`) |
| `curation-rules.md` | Fork, when writing the child's `current-state.md` (also loaded by `tidy-quest`) |
| `cold-read.md` | Only when the user asks for a cold read (also loaded by `tidy-quest`) |
| `current-state.md`, `timeline.md` | Templates the bootstrap script copies into a new session dir — not read by the agent |
