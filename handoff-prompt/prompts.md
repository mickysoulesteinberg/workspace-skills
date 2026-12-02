# Writing a prompt

A **prompt**, in this file, is any text an agent will act on with none of the writer's context: instructions for a subagent, the opening message of a new chat, a work session's state file that a later chat resumes from, a task line someone picks up weeks later. The writer has the context, so the text reads fine to them. The reader has only the text. Write for that reader.

Read this together with `coherence.md` in the `coherence-check` skill folder, which covers whether any text makes sense to its reader. This file adds what is specific to a prompt.

## Know the reader

Work out who will read the prompt and what they will have: a fresh chat with the project's files and tools, a subagent with tools but no conversation, an agent reading one line in a long list. Decide what they already know (general knowledge, the project's everyday terms) and write only what they don't. Skip explanations of common tools, formats and concepts.

## What a prompt carries

- **The job first, in plain words.** The opening lines say what the work is and what done looks like. Where the work came from (an earlier session, the conversation that produced it) gets one closing line, and only when it helps.
- **The reader's words.** A label coined while the work was going on ("option B", "the second track") is defined where it first appears or replaced by what it stands for.
- **Everything needed, in this text.** Never send the reader to another session or document to find out what to do. Restate what they need. If the work depends on a decision someone else owns, say what to do without it.
- **Only the facts that change the work.** Earlier findings, history and rejected options go in only when they change how the reader does the job.
- **The way of working, as instructions.** How to take the items, who decides what, when to stop and ask: said directly, not left to be inferred.
- **What to read, and when.** Link to files rather than copying them, and say when each is needed. A file the reader must read before starting is named beside the first step.
- **A decision's options and facts.** For a decision, the options, and where the facts that decide between them live (file and line).
- **Strictness that matches the cost of a mistake.** Exact commands and order where a mistake is expensive; general direction where several approaches work.
- **A request for sources.** When the reader will report specific facts (a count, a definition, a quoted line), ask it to say where it read each one and whether it read it or inferred it.

## Shape

- Write sentences, not field labels ("Mode:", "Constraints:"). Leave out anything empty.
- Use sections only when the prompt is long enough that the reader needs to find its parts.
- Keep the task visible: material longer than a few lines goes after the task, as an appendix, with a pointer where it's mentioned.

## Prompts that repeat

- **Sending agents over similar files.** Tell each what the files do *not* do: a convention they don't follow, a pattern that doesn't apply. A reader starting cold fills gaps with what is usual elsewhere, and one line on what doesn't apply prevents a whole class of invented findings.
- **The same instruction every time.** An instruction every prompt of a kind needs belongs in the reader's standing instructions (its agent definition or skill), not in each prompt. Restating it each time is the sign to move it.

## Task lines

A task line is a prompt one line long, read by someone who may pick it up weeks later. It says what to do, where (file and line), the options if it's a decision, and how to tell it's done. Detail goes in an indented line under it. A task that only made sense in the session that wrote it costs a fresh investigation.

## Testing a prompt

The writer can't test its own prompt: it fills gaps from what it knows. The test is a reader who doesn't share the writer's conversation:

- the user reading it before it is used;
- the receiving agent restating the job and its first step before it starts, and naming anything it couldn't work out.

If the restatement hedges or gets the job wrong, fix the prompt. A cold read by a separate agent with no shared context is the stronger check, for a prompt that will be left with no one to ask and where a mistake is costly.
