<!-- This file is the live truth for this session. Edit sections in place so the whole file stays accurate. Do not append correction notes, agent-to-agent notes, or "update from Agent N" archaeology. Prefer deleting obsolete claims over striking them. Goal stays short — rewrite in place; archaeology belongs in timeline.md. For a history of what changed, see timeline.md — do not read that unless troubleshooting. This file is a prompt for the next agent that resumes the session: if it must read a file or invoke a skill before the next step, say so in Where we are, beside that step. The frontmatter at the top (name, start time, the session a fork came from) is written by the bootstrap script and read by close-quest: keep it exactly as it is, including when rewriting the rest of the file. A file outside the session folder gets a Resources row; a file inside it gets an entry in docs/README.md. -->

# Current state

## Context

<!-- What a fresh agent needs to understand the situation. Open with what the work is, in plain words; then the facts and answers to questions that still matter. Keep it short — the goal and next step come right after it. Rewrite a fact in place when it changes; remove it once it no longer affects the work. Standing instructions go in Rules, not here. -->

## Goal / definition of done

<!-- Rewrite in place. Last updated: YYYY-MM-DD. The quest's own DoD, from what the user says it's for. Stays broad, like acceptance criteria — changes rarely, rough guideline of 1-5 bullets. Goal has no status field. Small DoD sub-tasks go in "Come back to" at the bottom. When designing a skill/convention, put design gaps in the design/plan (or Goal). -->

## Where we are

<!-- Status + next pointer only. Name beside the next step any skill it involves, and the step a skill run is at ("invoke /x first, at Phase 2"). Do not restate the ask or DoD here. When the next step is done, suggest which "Come back to" item looks next and ask before starting it. -->

## Rules

<!-- Standing instructions for how to work in this session. A rule stays until the user drops it. Facts go in Context, not here. -->

## Resources

Files outside this session folder that the work uses: repo files, notes elsewhere, URLs. Files inside the session folder are indexed in `docs/README.md` instead (see the `quest` skill's `references/session-files.md`). **Owner** = `agent` (agent maintains it, write directly) / `user` (the user authors it, propose don't edit) / empty for external references.

Paths here are **repo-root-relative**, never absolute `$HOME`-rooted — this doc may be read on another machine, where both the username and the parent folder differ. When another repo is in play, write `<repo-name>/<path from that repo's root>`; an unprefixed path means this session's project.

| Resource | What it is | Owner | How to use |
|----------|------------|-------|------------|
| `docs/README.md` | Index of this session's own files | agent | What each session file is and when it's useful |
| <!-- repo-relative path or URL --> | <!-- what it is, and where it came from --> | <!-- agent / user / empty if external --> | <!-- when it's useful; how far to trust it --> |

## Come back to

<!-- Small sub-tasks of the DoD worth not losing — not full phases of the deliverable itself (that's followups.md, for work out of scope for this session entirely). Add new items at the bottom and work from the top, unless the user says otherwise. Write each item so a later agent can act on it without this conversation: what, where (file and line), the options if it's a decision, how to tell it's done. tidy-quest's Sweep applies promote-or-delete to the items its Checkpoint bears on. Age in this list is not a signal — it is a plan, and unreached is the normal state. -->
