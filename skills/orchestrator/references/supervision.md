---
name: supervision
description: "How do I resume a worker without duplicating writes?"
genre: reference
mode: DocumentMode
status: live
---

# Recover a stalled assignment

Wait for completion signals. Do independent work while waiting.
Elapsed time alone cannot establish a loop.

| Evidence | Response |
| --- | --- |
| Interrupted work | Inspect partial changes and resume the same worker if safe |
| Repeated reads without progress | Name the next action and a stop condition |
| Survey instead of a result | Narrow the question and specify the required evidence |
| Unexpected writes | Pause overlapping work, inspect the diff and report the deviation |
| Lost session | Confirm the previous writer stopped before reassigning the remaining delta |

Never relaunch an unchanged failed brief.
When the safety boundary is uncertain, stop affected work and preserve the evidence.
