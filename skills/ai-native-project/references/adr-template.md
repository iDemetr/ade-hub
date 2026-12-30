---
name: adr-template
description: "Record an accepted decision"
genre: reference
mode: DocumentMode
status: live
---

# Record an accepted decision

Keep open choices on the tracker.
Preserve IDs.
Link a reversal to its predecessor in both directions.
Keep chronology in history.
This profile uses three fields.

~~~markdown
---
name: decisions
description: "Record accepted decisions"
genre: decision
mode: DocumentMode
status: live
---

# D1 — [Choice]

**Decided** [Choice, scope and rule owner.]
**Why** [Constraint that ruled out the alternative.]
**Result** [Observable consequence, cost and evidence.]
~~~

For a new standalone file, use the full header and replace the example ID as needed.
Append later entries with a new ID and no repeated header.

Which next action changes?
Cut entries that only repeat a rule.
