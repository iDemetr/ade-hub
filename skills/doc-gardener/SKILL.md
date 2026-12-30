---
name: doc-gardener
description: >-
  Write, check or compact Markdown and MDX knowledge documents.
  Use for genre, wording, length and archival review. Skip chat and vendored docs.
license: MIT
metadata:
  author: "iDemetr, Opencode"
---

# Doc gardener

Apply the project's documentation skill and limits first.
For project layout, memory ownership or AGENTS.md structure, use `ai-native-project`.

| Question | Open |
| --- | --- |
| Which fields and mode fit? | [Genres](references/genres.md) |
| How much space is available? | [Line limits](scripts/budgets.json) |
| What can I cut? | [Rewrites](references/slop.md) |
| How do I retire history safely? | [Compaction](references/compaction.md) |
| How do I check length and content? | [Checks](references/checks.md) |

For argument diagnosis, use `analyze-argumentation` without rewriting the author's prose.
For Markdown review, use `criticmarkup-review` read-only unless inline changes are requested.

Choose the genre, edit only the affected entry, then check the result.
For substantive rewrites, preserve the unchanged original and its ground truth
before editing. Have the coordinator arrange independent `review-rewrite-fidelity`
before retiring the original when delegation is authorized. Otherwise disclose the missing review.
