# Reference docs

A **reference doc** is one a later reader consults in the middle of other work: a plan, an analysis, a draft, a decision list, query results, a document being built up for someone. Nobody starts work from it, the way they would from a prompt. They reach it through an index or a link, and have to judge quickly what it is and whether to rely on it.

A reference doc has two parts: its **content**, and an **index entry or introduction** that tells the reader what they are looking at. The skill that writes the doc says where each part lives (an entry in a folder's README, the doc's own opening, a table row). This file says what each part carries.

## The index entry or introduction

Short enough to scan, because the reader is deciding whether to open the doc. It says:

- **What it is**, and where it came from (what produced it, from what).
- **Its owner:** `agent` if an agent maintains it and edits it directly, `user` if the user authors it and changes are proposed, not made.
- **Live or record, and as of when.** A live doc is kept current. A record describes things as they stood on a date and isn't updated.
- **When it's useful:** the work it serves, in plain words.

## The content

- **A record and live work stay apart.** A doc that holds both separates them, into two docs or two clearly headed parts, and says which is which. A reader who takes the record for live truth acts on facts that have since changed.
- **Live content is rewritten, not appended to.** When a live fact changes, change it where it stands; history belongs in a record.
- **Facts that can change carry their date:** counts, statuses, what has been decided.
- **Nothing that won't outlive the doc.** A durable doc never names a file that will be deleted before it, such as a scratch query, a raw result dump or a working file. Carry the fact the file held, or cite something durable.

## Keeping it findable

- **A doc sits where its index is.** A doc outside the folder its index covers gets missed, even when it has an entry.
- **Moving a doc moves its entry.** The entry goes to the destination's index and leaves the old one.
- **The index is read first.** A reader who finds an index reads it before opening the docs it lists.
