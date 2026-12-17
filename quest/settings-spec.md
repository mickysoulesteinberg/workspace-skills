# Settings for the quest skills

Every setting the `quest`, `tidy-quest` and `close-quest` skills read. This file is the one list of them: the `skill-settings` skill reads it to set them up, and `docs/settings.md` in this repo explains the files for people. Every setting is optional; a missing file or line means the default.

## Files

| Level | File | Format |
|-------|------|--------|
| User (every project) | `~/.agents/skill-settings/quest.md` | Frontmatter keys only. The body is free text the skills don't read |
| Project | `<project>/.agents/skill-settings/quest.md` | Prose, read by all three skills |
| Project | `<project>/.agents/skill-settings/close-quest.md` | Prose under three headings, spelled exactly `## Overrides`, `## Draft additions`, `## After write` |

Frontmatter is the `---` block at the very top of the file. A list there is written one item per line (`never:` then `  - ~/projects/work-repo`), not as `[a, b]`; the quest bootstrap script (`scripts/session-bootstrap.py`) reports any other form as an error.

## Settings

| Setting | Level and place | What it changes | Default |
|---------|-----------------|-----------------|---------|
| `never` | User, frontmatter list of folders | A new quest never goes in these folders or anything inside them | No folder is ruled out |
| `options` | User, frontmatter list of folders | A new quest goes only in one of these: the current project when it's inside one of them; otherwise the only one open in the conversation, or the user picks among the open ones (among all of them when none is open) | Any folder |
| The user | Project `quest.md`, prose | Who the user is, so summaries refer to them correctly | Not named |
| Naming | Project `quest.md`, prose | How a new quest is named, e.g. after a ticket key in the first message | A short name from the topic |
| Links | Project `quest.md`, prose | How notes link to other files, e.g. `[[file-name]]` | Paths relative to the project |
| Files that stay at the top | Project `quest.md`, prose | Files kept at the top of a session folder instead of in `docs/`, e.g. one another tool writes by name | Only `current-state.md`, `timeline.md` and `followups.md` |
| Close-out skill | Project `quest.md`, prose | Which skill closes a quest | None named; `close-quest` is the one in this repo |
| Anything else about sessions | Project `quest.md`, prose | Any other change to how the three skills work in this project. These settings win over the project's `AGENTS.md` or `CLAUDE.md` on sessions | — |
| Overrides | Project `close-quest.md`, `## Overrides` | Changes to close-quest's defaults: time zone, files to delete every time, how open tasks are written | close-quest's defaults |
| Draft additions | Project `close-quest.md`, `## Draft additions` | Extra summary fields or sections, and items to see and approve in the draft | None |
| After write | Project `close-quest.md`, `## After write` | Steps elsewhere in the project once the summary is written | None |

## Show the settings in effect

From the project folder, with `<quest>` standing for the `quest` skill's folder, where this file sits:

```bash
python3 <quest>/scripts/session-bootstrap.py --choose-root
python3 <quest>/scripts/session-bootstrap.py --show-settings --root <the ROOT it printed>
```

The first prints where a new quest would go from here (`ROOT:`, or `ASK:` with the choices). The second prints the user-level folder lists and the project's `quest.md`. `close-quest.md` is read only by close-quest, whose draft lists which of its sections ran.
