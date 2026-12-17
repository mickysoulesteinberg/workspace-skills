# Settings

The quest skills work without any setup. Settings let you change how they behave: which folders new quests go in, and, in one project, how quests are named, what time zone dates use, what goes in a summary, and extra steps to run when a quest closes.

The easiest way to set them is the `skill-settings` skill: type `/skill-settings` and it walks you through each setting, shows the edits, and writes them after your OK. You can also write the files by hand, as described here. Each skill that takes settings lists all of its settings, with their defaults, in a `settings-spec.md` in its own folder: the quest skills' list is [`quest/settings-spec.md`](../quest/settings-spec.md).

## Where they go

Settings live at two levels, and every file is optional. A missing file means the skills use their defaults.

```
~/.agents/skill-settings/
└── quest.md              ← for every project: which folders quests may go in

your-project/
└── .agents/skill-settings/
    ├── quest.md          ← this project: settings for all three quest skills
    └── close-quest.md    ← this project: extra steps for close-quest only
```

## `~/.agents/skill-settings/quest.md`: where quests go

This file in your home folder applies to every project. When you start a quest, the `quest` skill runs a script that starts from the project you're working in (the git repository around the current folder) and applies two optional lists from this file's frontmatter, the block between `---` lines at the top:

```markdown
---
never:
  - ~/projects/team-repo
options:
  - ~/projects/notes
  - ~/projects/side-project
---
```

- **`never`:** a quest never goes in these folders or anything inside them. Useful for a shared repository where your session notes don't belong.
- **`options`:** a quest goes only in one of these. When you're working inside one of them, that's the one. When you're elsewhere, the agent considers only the options open in the conversation (all of them when none is open): if one remains, it's used without asking; with several, the agent asks which.

Use either list, both, or neither. With neither, a quest goes in the project you're working in. Write each list one folder per line, as above; the script reports any other form as an error. The rest of this file isn't read by the skills.

## `quest.md` in a project: settings for all three quest skills

`quest`, `tidy-quest`, and `close-quest` all read this file, written in your own words. Use it for anything that should hold across a whole quest in this project, such as who you are, how quests are named, or how notes link to other files. [`quest/settings-spec.md`](../quest/settings-spec.md) lists what it can hold.

Where these settings and your project's general instructions to the agent (an `AGENTS.md` or `CLAUDE.md` file) disagree about sessions, these settings win.

## `close-quest.md`: extra steps when a quest closes

This file has three sections. The agent reads each one at a particular point in `close-quest`, so a step happens when it makes sense:

| Section | Read when | Put here |
|---------|-----------|----------|
| `## Overrides` | At the start | Changes to the defaults: your time zone, files to delete every time, how open tasks should be written |
| `## Draft additions` | While writing the draft summary | Extra fields or sections in the summary, and anything you want to see and approve along with it |
| `## After write` | After the summary is written | Things to do elsewhere in your project, such as adding a line to a log or updating a related note |

Keep the three headings spelled exactly as above: they're how `close-quest` finds each section. A long procedure can live in its own file, with the section pointing to it ("follow `.agents/close-quest/changelog.md`").

The draft summary lists which of your additions ran, so you can see if one was skipped.

## Example

An example setup, to show the kind of thing settings can do. Copy whatever is useful and ignore the rest. In this project:

- notes are kept in a notes app that links files by name, written `[[file-name]]`;
- each piece of work has a ticket in an issue tracker, with a key like `ABC-123`;
- open tasks carry the date they were added, written `[since:: 2026-11-02]` so the notes app can sort them;
- process notes picked up during a quest are collected in one backlog file for later review.

"Frontmatter" below means the block of `key: value` lines between `---` markers at the top of the summary file.

`.agents/skill-settings/quest.md`:

```markdown
# Quest settings

- **The user** is Sam (they/them).
- **Naming:** if my first message names a ticket key like ABC-123, name the quest after it.
- **Links:** link to files in this project as [[file-name]], not as paths.
- **Closing a quest:** use close-quest.
- **Files that stay at the top of a session folder:** `process-notes.md`.
```

`.agents/skill-settings/close-quest.md`:

```markdown
# close-quest settings

## Overrides

- Use US Pacific time for dates and folder names.
- Always delete `scratch.md` from the session folder.
- Write open tasks as `- [ ] <task> [since:: YYYY-MM-DD]`.

## Draft additions

- If the quest is named after a ticket, add `ticket: "[[ABC-123]]"` to the summary's frontmatter.
- If the quest changed files in the `website` repo, draft a commit message for me to approve. Don't commit.
- If the session folder has a `process-notes.md`, list its entries in the draft so I can drop any that are already handled.

## After write

- Append the remaining entries in `process-notes.md` to `notes/process-backlog.md`.
- If the quest is named after a ticket, offer to update that ticket's note with any decisions still in force. Show me the change first.
```

## Checking your settings

`/skill-settings` shows the effect after every change. To check by hand, run the script inside your installed `quest` folder from your project folder. The path below is the Claude Code location; use wherever you installed it:

```bash
python3 ~/.claude/skills/quest/scripts/session-bootstrap.py --choose-root
python3 ~/.claude/skills/quest/scripts/session-bootstrap.py --root . --show-settings
```

The first prints where a new quest would go from here. The second prints your folder lists and the project's `quest.md`. `close-quest` reads `close-quest.md` itself, and its draft tells you which sections it used.
