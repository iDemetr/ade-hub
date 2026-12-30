---
name: pitfall-template
description: "Record one reproducible failure"
genre: reference
mode: DocumentMode
status: live
---

# Record one reproducible failure

~~~markdown
---
name: pitfalls
description: "Record reproducible failures"
genre: trap
mode: DocumentMode
status: live
---

# P1 — [Symptom]

**Decided** [Safe response and fix owner.]
**Why** [One mechanism, trigger and first source.]
**Result** [Safe check distinguishing the failure from a near miss.]
~~~

For a new standalone file, use the full header and replace the example ID as needed.
Append later entries with a new ID and no repeated header.

Split distinct mechanisms into separate IDs.
When the trigger stops reproducing, move the check to the fix owner and retire the entry.
Keep the highest allocated ID.
Never reuse gaps.
Route standing instructions to the fix owner.
