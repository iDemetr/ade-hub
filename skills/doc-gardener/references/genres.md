---
name: genres
description: "Document shape"
genre: reference
mode: DocumentMode
status: live
---

# Document shape

Choose one genre.
Drop text that fills no slot.
Project schemas take precedence.

| Genre | Required content |
| --- | --- |
| Map | Layer, change rate, purpose, location |
| Skill | Trigger, procedure or rules, verification |
| Reference | One subject per file. One fact per table row |
| Guideline | One shared rule. A triggered procedure belongs in a skill |
| Manual | Subject, rules, checks. Keep it beside its subject |
| Trap | Symptom, mechanism, fix, first source. Optional retirement status |
| Decision | Context, choice, consequences including cost. Date the heading (YYYY-MM-DD) unless the project keeps dates in history |
| Card | Use the tracker manual’s work item schema |
| Board | Use the tracker manual’s view schema |
| Journal | One event per line, newest first. Use the project's vocabulary |

For an ephemeral update use Situation, Background, Assessment, Recommendation.
Allow two lines per field.
No file budget applies.

## Header

~~~yaml
---
name: release-checks
description: >-
  Which checks permit a release?
genre: reference
mode: DocumentMode
status: live
---
~~~

Use `source` for raw evidence, `live` for maintained text and `generated` for derived output.
Mark generated references “generated, do not edit” and regenerate them.
Only their file limit is waived.
Entry limits stand.

SKILL.md uses skill front matter instead.
Its description says what the skill answers and when to load it.

## Mode

- DocumentMode edits verified, sourced claims in place.
- ThreadMode appends dated raw material in threads and archives only.

## Memory

Keep each field within two lines.
Keep dates out of the body.
Cite code with a path, line and repeatable lookup.
Avoid lists of callers.
Split independent mechanisms.
Fold workarounds into the fix.
A reversed choice gets a successor.
Leave undecided questions on the tracker.
