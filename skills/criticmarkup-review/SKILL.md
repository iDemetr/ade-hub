---
name: criticmarkup-review
description: >-
  Review Markdown with CriticMarkup suggestions and comments, apply direct edits
  when requested, or accept and reject selected pending changes.
---

# CriticMarkup review

Choose the mode from the request.
A review is read-only unless the user asks for suggestions in the file.
For a read-only review, report findings with locations.
For in-file suggestions, preserve the original text through markup.
For a direct edit, edit normally without markup.
For resolution, change only the requested selection or file.

## Markup

| Purpose | Syntax |
| --- | --- |
| Addition | `{++text++}` |
| Deletion | `{--text--}` |
| Substitution | `{~~old~>new~~}` |
| Highlight | `{==text==}` |
| Comment | `{>>note<<}` |
| Anchored comment | `{==text==}{>>note<<}` |

Spaces inside markers belong to the change.
Place comments immediately after the associated change when they should resolve with it.
An optional author prefix such as `@agent:` is a team convention.

Keep markup within one paragraph or list item.
Do not cross Markdown span boundaries, nest markers, or insert markup inside code.
This includes fenced blocks, indented code and inline code.
Keep Markdown formatting wholly inside or outside each marker.

## Review and resolution

Read the file and make minimal suggestions, one concern per change.
Add a comment when the reason is unclear.
Never silently rewrite surrounding text.

Accept additions as text, deletions as nothing, and substitutions as the new text.
Reject additions as nothing, deletions as text, and substitutions as the old text.
In either direction, keep highlighted text and remove comments.
Remove comments attached to resolved changes.
Recheck adjacent spaces and punctuation.

Do not publish unresolved markup.
Resolve only with user authorization and do not erase pending markup to export.
Preserve unrelated pending markup.

Before saving, check balanced delimiters, exactly one `~>` per substitution, and no nesting or
boundary violations.
Verify the accepted and rejected readings where practical.
Report counts of additions, deletions, substitutions and comments for suggestions, or resolved
changes for resolution.
