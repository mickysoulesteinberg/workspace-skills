---
name: skill-settings
description: Sets up or changes the settings files that the skills installed beside it read, at user and project level, changing only the settings the user picks.
disable-model-invocation: true
---

# skill-settings

Sets up or changes the optional settings that skills installed beside this one read, such as where new quests may go or how a project names them. Run it the first time in a project, and again whenever a setting should change: every run starts from the files as they are and changes only what the user picks, so running it again is the normal way to change a setting.

## Where the settings are described

Each skill that takes settings describes them in a `settings-spec.md` in its own folder: the files they live in, each setting's level (user or project), its place in the file (a frontmatter key or prose), what it changes, its default, and a command that shows the settings in effect. Find them in the skill folders beside this one: `${CLAUDE_SKILL_DIR}/../*/settings-spec.md` (the `settings-spec.md` file in each sibling skill folder). Each spec is the only list of its skill's settings; work from the specs, not from memory. If none is found, say so and stop.

## Steps

1. **Pick the skills and the project.** List the skills that have a spec. When there is more than one, ask which to set up (one, several, or all). The project is the git repository containing the working directory, or the working directory outside one; say which, and ask when the user means another project. User-level settings live in the home folder and apply to every project.

2. **Show what's set now.** Read every file the chosen specs name, at both levels. For each setting, give its current value, or "default" with the default from the spec. For a prose setting, quote the current text. Note anything in a file that the spec doesn't describe, and leave it alone.

3. **Ask what to change, one setting at a time,** in plain words: what the setting does, its current value, and what the user wants instead. Skip a setting the user passes on. The user may stop at any point.

4. **Show the edits.** For each file that would change, show the change itself, in context. A new file or folder is shown in full. Then **stop** until the user says yes. When nothing was picked, say that nothing changes and write nothing.

5. **Write only what was picked.**
   - Make targeted edits: every line not being changed stays exactly as it was, including the user's own prose and comments.
   - Frontmatter stays the first thing in the file, between `---` lines. Write a list one item per line (`never:` then `  - ~/projects/work-repo`), never `[a, b]`.
   - A prose setting goes where the spec places it (for example under a required heading, spelled exactly as the spec gives it). Edit the sentence that holds the setting rather than rewriting the file.
   - Create a missing file or folder only when a setting is being added to it.

6. **Show the effect.** For each skill whose files changed, run the command its spec gives for showing the settings in effect, and give the result in a line or two, such as where a new quest would now go from here. If the result doesn't match what the user asked for, say so and go back to step 3 for that setting.

`docs/settings.md` in the repo these skills come from explains the settings files for people; point the user there when they ask how settings work in general.
