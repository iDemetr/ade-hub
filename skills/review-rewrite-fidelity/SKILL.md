---
name: review-rewrite-fidelity
description: >-
  Review a rewritten or compacted document, skill or memory entry against its
  unchanged original and ground truth, claim by claim. Report losses of meaning
  or force without editing the text.
license: MIT
metadata:
  author: "iDemetr, Opencode"
---

# Rewrite fidelity review

Require the unchanged old text, the new text, and the code, data or contract
that establishes ground truth.
If the old copy is missing, report the review blocked.
Without it, fidelity cannot be established.

Extract every assertion from the old text.
In old-text order, check each against ground truth, find it in the new text,
and compare its force.
A false old claim is a correction.
A claim you cannot verify is `[unverified]`.
Compare meaning rather than wording.
Check especially for prohibitions becoming descriptions, exact counts becoming
approximations, identifiers becoming paraphrases, causes becoming classifications,
and obligations becoming facts.
A surviving description does not preserve a prohibition.

History may disappear if its consequence survives as a rule.
Repetition and self-narration may go.
For a moved fact, name and check its destination against the project's rules
for where that fact belongs.
Record corrections explicitly.
A claim that changes what a reader does matters regardless of its size.

Report one line per claim with old and new locations and a verdict such as
kept, corrected, moved, lost or unverified.
A claim can be both corrected and lost, for example when a marker list is fixed
but the prohibition on renaming the other files disappears.
For each loss, ordered by damage, state the force lost, what breaks and a
one-line remedy.
Finish with counts of claims, losses and corrections, and the action the
operator needs to take.

Disclose if you wrote the rewrite.
The claim list is auditable evidence, not proof of prose equivalence.
Do not claim that nothing seems missing.
