---
name: adr-template
description: "Record an accepted decision"
genre: reference
mode: DocumentMode
status: live
---

# Record an accepted decision

Keep open choices on the tracker or in an RFC when alternatives need review.
Record acceptance only when the authorized decision maker has approved the choice.
Preserve IDs. Link a reversal to its predecessor in both directions.
Keep chronology in history.

~~~markdown
---
name: decisions
description: "Record accepted decisions"
genre: decision
mode: DocumentMode
status: live
---

# D1 — [Choice]

**Decided** [Choice, scope, decision maker and rule owner.]
**Why** [Constraints and tradeoffs that ruled out the alternative.]
**Result** [Observable consequence, cost and evidence. Link superseded decisions.]
~~~

For a new standalone file, use the full header and replace the example ID as needed.
Append later entries with a new ID and no repeated header.
Which next action changes? Cut entries that only repeat a rule.
