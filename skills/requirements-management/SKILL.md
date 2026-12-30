---
name: requirements-management
description: >-
  Capture agreed requirements and decisions, propose or revise them, recall
  prior agreements, and assess compliance or impact. Use for requests such as
  «Зафиксируй итоги обсуждения» when durable outcomes are wanted.
---

# Manage requirements and decisions

Preserve the user's intent and the project's existing sources of truth.
Use the user's language in conversation and the project's language for durable records.

## Select the action

Read project instructions and locate existing specifications, decisions and relevant work items.
Search by the subject and identifiers before creating anything.
Classify each outcome in a mixed conversation separately.

- **Capture** an explicit agreement as a requirement or decision.
  Keep open questions and suggestions as proposals or leave them in the conversation.
- **Propose** an option when the user requests one or authorizes drafting.
  Use an RFC for substantial alternatives needing review.
- **Revise** the existing record when an agreement changes.
  Preserve its identifier and history where the project supports revision.
  For a replacement decision, mark the old one superseded and link both directions.
- **Recall** the current record and its status, citing the source.
- **Assess** compliance or impact against the record and available evidence.
  Identify gaps and affected work without changing records unless authorized.

Silence, an agent suggestion, or discussion of an option does not establish approval.
If agreement or scope is unclear, report the ambiguity and ask only when it blocks the action.
Analysis alone authorizes no writes.
Update the tracker only within existing authorization.

## Choose the owner

Follow the project's existing layout and identifiers.
Keep requirements in the existing specification and decisions in the existing ADR or decision log.
For new projects, keep both in project documentation.
Memory records recurring pitfalls and their fixes.
Skills own repeatable procedures.
Link to the canonical record from related material instead of copying it.
Keep small changes in the existing record without adding a separate RFC or tracker item.

## Record the minimum

For a binding requirement, provide an addressable identifier, clear behavior and observable
acceptance criteria.
Include a near miss that must not satisfy the requirement when the boundary matters.
Use RFC 2119 levels when needed.
MUST and MUST NOT express obligations and prohibitions.
SHOULD allows exceptions with understood reasons and consequences.
MAY marks an option.
Given/When/Then can clarify behavior when useful.

Use the project's existing format.
If none exists, this illustrative record shows one lightweight option.

~~~markdown
## HIST-004 — Preserve history when a disk is offline

Status: Accepted
Source: User approved retaining the last snapshot and treating offline disks as unconfirmed.

### Acceptance criteria

- An offline disk MUST leave the last successful snapshot available.
- An offline disk MUST NOT be reported as a confirmed uninstall.

Evidence: HistoryTests.OfflineDiskPreservesSnapshot targets the first criterion. Run not recorded.
~~~

The suggestion to delete offline entries remains Proposed until accepted.
The test can cite `HIST-004` in its name or comment, so a reader can find the requirement
from the test without maintaining a separate matrix.
Both criteria remain unverified until a relevant run supplies evidence.
On repeated capture, return the existing link if there are no new facts.
Skip new records for trivial wording changes.

For a decision, record the context, choice, rationale and cost.
For a proposal, include the problem, meaningful alternatives and trade-offs.
Use existing status conventions or distinguish Draft, Proposed, Accepted, Rejected,
Deferred and Superseded.
These describe agreement, independently of implementation progress and verification.

Link user intent, the canonical requirement or decision, related issues and verification
evidence where available.
Use stable identifiers or links in both directions when cheap and authorized.
A linked test is not a passing result. Record the run result, revision and scope when known.
Mark unrun checks and uncovered criteria as unverified.
When the record changes, check whether linked evidence still covers the revised behavior.
Report drift and affected consumers without silently changing scope.

## Finish

Summarize what was agreed, proposed or changed and link the canonical sources.
State what remains open and what evidence exists.
Use installed verification, work-tracking or documentation procedures when relevant and
available, without making them prerequisites for ordinary capture.
