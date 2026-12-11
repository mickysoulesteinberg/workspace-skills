# skill-settings

Sets up or changes the settings the other skills in this repo read: for example, which folders new quests may go in, how a project names its quests, or extra steps when a quest closes. It walks you through them one at a time and changes only what you pick.

## How to use it

Type `/skill-settings` in your project. The agent:

1. finds which installed skills take settings, and asks which ones to set up;
2. shows each setting's current value (or its default);
3. asks what you'd like to change, one setting at a time;
4. shows you the edits and waits for your yes;
5. writes only those edits, then shows the effect, such as where a new quest would now go.

Run it again any time to change a setting. A run where you change nothing writes nothing, and anything you wrote in the files yourself stays as it is.

## What it reads

Each skill that takes settings lists them in a `settings-spec.md` in its own folder. Today that's the quest skills (`quest/settings-spec.md`). `skill-settings` finds those files in the skill folders beside it, so install it in the same folder as the skills you want to configure.

For how the settings files work, see [settings](../docs/settings.md).
