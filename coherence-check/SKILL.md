---
name: coherence-check
description: >
    Check that a text works for a reader who has nothing but the text: it stands on its own, its structure matches its content, it's curated and concise, and its claims are grounded and consistent. Use when asked to fix, clean up or tighten a text, or asked "does this make sense", "read this through", "sanity check" or "before I send this".
---

# coherence-check

This skill makes a text work for a reader who may have nothing but the text and still needs to act on it.

## Instructions

Read and apply the principles in `coherence.md`, in this skill's own folder (`${CLAUDE_SKILL_DIR}/coherence.md`), including its section on applying them. Read the whole file.

**Choose the mode from the request.** If the user asks you to fix, clean up or tighten the text, or another skill runs this as a step, fix in place, within the limits `coherence.md` sets. If they ask what you think ("does this make sense?", "read this through", "sanity check"), report, and leave the text as it is until they ask for changes.

**Report at the size the question calls for.** A quick question gets a short answer naming the problems that matter most. A request for a review gets every problem as a numbered finding, with where it is and the suggested fix.
