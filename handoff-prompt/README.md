# handoff-prompt

Writes a prompt for an agent that will start with none of your conversation: a subagent, a new chat, a later session picking up the work. The agent writing it has all the context, so its first draft tends to read fine to itself and leave the next agent guessing. This skill writes for the reader who has only the prompt.

**Needs `coherence-check`** installed beside it, in the same skills folder: it reads that skill's `coherence.md`.

## How to use it

Ask in your own words, such as "write a prompt for a subagent to review these files" or "write the prompt for a new chat to pick this up". The agent picks it up, or type `/handoff-prompt`.

It works out who will read the prompt and what they'll have, drafts it, and gives it back to you, naming the reader it wrote for. It never sends the prompt or starts the chat itself.

## What a good prompt carries

The guidance lives in `prompts.md` in this folder, and other skills read it directly when they write a prompt of their own. In short:

- the job first, in plain words, with where the work came from in a closing line at most;
- everything the reader needs in the text itself, never "see the other session";
- only the facts that change the work, and what to read and when;
- the way of working as instructions, and a decision's options with where its facts live.
