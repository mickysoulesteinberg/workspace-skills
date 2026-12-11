# Fork Protocol

Triggered mid-session — a `_current-*/` dir is already live and being worked in, and the user says something like "go ahead and fork," "split this off," "let's make this its own session." Splits a barely-related tangent into its own session, so the origin stops accumulating work that no longer belongs to it.

Fork is mechanical plus editorial. The mechanical half — make the dir, write provenance, move files — is this skill's own job, same tools as Bootstrap. The editorial half is writing the new session's `current-state.md`: a prompt for an agent holding none of this conversation.

**Neither session is curated by this protocol, and `tidy-quest` is not invoked on either.** The child's `current-state.md` is written here, by an agent holding full context, so there is nothing stale in it to sweep. The origin does not need curating because the user continues working in it with that same context and can tidy when they choose.

The consequence to accept, rather than fix: the origin keeps pointing at work that walked out the door. That is harmless while the user is live in it. It matters only if they later stop for the day without tidying — which is what `tidy-quest`'s own end-of-day pass is for. Do not add an origin-side pass here to close it.

## Steps

1. **Confirm scope.** If it isn't already clear from what the user said, confirm what specifically is forking off — the tangent, not the whole session.

2. **Propose a descriptive slug** for the new session, drawn from the tangent's actual topic — same judgment as Bootstrap's descriptive-slug detection (including any naming rule in the project's settings), but naming the fork's topic, not the origin's. No extra approval prompt needed for the name itself.

3. **Run bootstrap** with `--root <project> --slug <new-slug> --forked-from <origin path>`. The origin path is the origin's folder, prefixed with its project folder's name (e.g. `my-project/logs/agent-sessions/_current-1103-foo`). The child goes in the same project as the origin unless the user names a different one; if it's a different project, print that project's settings first (Bootstrap's **Project settings** step). This creates the new `_current-*/` dir and writes `forked_from` into the frontmatter of its `current-state.md`. If the script reports `SAME-NAME`, pick a different slug.

4. **Note the fork in the origin's `timeline.md`:** one dated line naming the child's folder, with its project when that differs from the origin's (e.g. `- 2026-03-14 — Forked the API cleanup into <project>/logs/agent-sessions/_current-1103-api-cleanup/.`). See "Where a fork came from" below.

5. **Move artifacts.** Move whatever obviously belongs with the fork into the new `$SESSION_DIR` now (into its `docs/` folder, unless another skill names the file's path) — a durable relocation, not a duplicate copy, done as a quick pass. Ask the user directly on anything unclear rather than guessing or deferring it — the fork is happening because a real decision is already being made, and **nothing downstream cleans up after this step.** No later pass re-triages either session until each session's own close-out. Overlap between the two sessions is fine: each artifact goes wherever it's needed. There is no fork-versus-stay rule to apply beyond that.

   **Index entries move with the files.** Each moved file's entry in the origin's `docs/README.md` moves to the child's `docs/README.md` and leaves the origin's.

   **Shared living file.** When one file still holds both finished record and work in progress that both sessions need, offer splitting finished vs still-worked into separate files before moving — do not move the whole file by default, and do not mandate a split on every fork. `reference-docs.md` (in this folder) says how a record and live work are kept apart.

   **Each session states its own work in full.** The child's file says everything the child does; the origin's says everything the origin does. Never hand an item to the other session ("the other session settles X", "check the other session's notes"): that session may close, change course or be renamed, and a label coined at the fork means nothing later. Where the child depends on a decision the origin owns, the child's file says what the child does without it.

6. **Write the child's `current-state.md`** below the frontmatter bootstrap wrote, keeping that block exactly as it is. It is the whole prompt the child's agent will start from, written for an agent holding none of this conversation: follow the prompt guidance the `quest` skill names (`prompts.md` and `coherence.md`) and `curation-rules.md` (in this folder). Context opens with what the child's work is, in plain words; where it was forked from gets one closing line. Then Goal, Where we are, Rules and Resources, drawn from what is forking off.

   **Before writing it, scan the origin's own open-item files** — its backlog / improvements / followups files, whatever they are named — for items whose subject falls inside the fork's stated scope, and carry those forward as named candidate work. A fork's scope is everything the origin session *knew* that belongs to it, not only the items its prose happened to call out.

7. **Show the user the child's prompt.** In the chat, give the child's session ID, the opening lines of its Context, its Goal and its next step, and ask whether they read right to someone who hasn't seen this conversation. Fix the file to match the answer. A fork only writes files: the child's agent doesn't start until the user opens a new chat and resumes the child, so this review, and the child's own restatement when it resumes, are the checks. Run a cold read (`cold-read.md` in this folder) only if the user asks for one.

## After fork — origin session default

When a fork completes, **stay in the origin session** and continue its work in this chat. The user opens a **new chat** themselves when they're ready to work the fork — do not switch context to the child here, and do not offer "do the fork work here vs continue triage" as equivalent options.

**Live sibling sessions.** Read or cite another `_current-*/` freely. Move, edit, or delete its files from this chat only with the user's explicit yes.

**Agent closing line:** after step 7's review, state the origin's **next step** — then proceed (or wait on the user) on origin work only.

## Where a fork came from

A fork is recorded three ways: `forked_from` in the frontmatter of the child's `current-state.md` names the origin's folder (step 3), the child's Context names the origin in prose (step 6), and the origin's `timeline.md` names the child (step 4). Only `forked_from` is updated later: `close-quest` repoints it when the origin is closed out and renamed. The other two are not; when either session is closed out and its folder renamed, they go stale but stay readable — the slug inside each one still identifies the session — and that is accepted.
