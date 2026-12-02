---
name: handoff-prompt
description: Writes a prompt for an agent that will start with none of the current conversation, such as a subagent, a new chat, or a later session picking up the work. Use when asked to "write a prompt for a subagent", "write the prompt for a new chat", "brief an agent on this", or to draft instructions another agent will follow.
---

# handoff-prompt

Writes a prompt and hands it back. It never launches an agent or starts a chat: the user, or the skill that asked, decides when and where the prompt is used.

## Steps

1. **Read the guidance.** Read `prompts.md` in this skill's folder (`${CLAUDE_SKILL_DIR}/prompts.md`) and `coherence.md` in the `coherence-check` skill folder beside this one (`${CLAUDE_SKILL_DIR}/../coherence-check/coherence.md`). Read both in full.
2. **Work out the reader.** Who will act on the prompt, and what they will have when they start: which files and tools, what they already know. If it's unclear and it changes what the prompt must carry, ask.
3. **Draft the prompt** following both files. Put it where the user asked for it; with no place named, give it in the chat.
4. **Hand it back** with one line naming the reader you wrote for, so the user can correct it. Offer a cold read by a separate agent only when the prompt will be left with no one to ask and a mistake would be costly.
