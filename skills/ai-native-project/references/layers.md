---
name: layers
description: "Where a fact lives"
genre: reference
mode: DocumentMode
status: live
---

# Where a fact lives

Choose by the reader's question and document kind, then group by domain.
Paths are examples. Preserve existing local layouts, including .agents/state/memory/.
Add docs/README.md only when readers need navigation across documents.
A project may need no custom skills.

| Reader asks | Authoritative home | Change rate |
| --- | --- | --- |
| What are we building and why? | Product vision and scope · docs/PROJECT.md | Occasional |
| What does the product need to do? | Product requirements document (PRD) · docs/product.md | Occasional |
| What must hold? | Binding specification with stable IDs and criteria · docs/specifications/<domain>.md | Occasional |
| How does it work now? | Reference for facts or how-to for tasks, beside the subject | With implementation |
| How do I learn it? | Tutorial for a guided exercise | With usage |
| Why does it work this way? | Explanation or architecture for boundaries and relationships · docs/architecture/ | With design |
| What does this term mean? | Glossary or existing domain reference · docs/glossary.md | Occasional |
| What did we learn? | Research with sources, dates and limitations · docs/research/ | By investigation |
| What might we choose? | Request for comments (RFC) with alternatives · docs/rfcs/ | By proposal |
| What did we decide? | Accepted architecture decision record (ADR) · docs/decisions/ | By decision |
| Who does what next? | Tracker · scope, owner, progress and verification evidence | Frequent |
| What happened? | Journal · one dated observation | Frequent |
| What can fail again? | .agents/memory/ · operational traps and fixes | Occasional |
| What rules apply here? | AGENTS.md · constraints and routes | Occasional |
| How do agents perform a recurring task? | Installed skill · procedure | Occasional |
| Which rules span procedures? | .agents/state/guidelines/ · shared rules | Occasional |

A project may use one file for several kinds when each has a clear section.
Keep requirements distinct from descriptions of current behavior.
Link criteria to work and verification evidence by stable ID where relevant.
Evidence records observations. Acceptance requires the designated approver.
An unapproved proposal stays open until a decision is recorded.
Link superseded decisions to their successors.

A rare failure still needs a searchable symptom.
A rule used only inside one procedure stays there.
Memory points to the fix.
Skills work without memory, plans or a live issue.

Keep each manual beside its subject.
Keep task status out of skills, journals out of plans and unresolved traps out of closing cards.
Protect authored knowledge separately from generated logs.
