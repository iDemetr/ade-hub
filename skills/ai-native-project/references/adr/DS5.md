---
name: ds5
description: "Keep enforcement with the writing skill"
genre: decision
mode: DocumentMode
status: live
---
# DS5 — Keep enforcement with the writing skill

- **Status** Partially superseded by DS7 on the wording blacklist only
- **Decided** Keep budgets, schemas, journal caps and baselines with the writing skill.
- **Why** Manual review missed growth and allowed old violations to spread.
- **Result** check_docs.py rejects new violations, growth beyond stored caps and stale waivers.
  Baselines may only shrink. No new dependencies are needed.
