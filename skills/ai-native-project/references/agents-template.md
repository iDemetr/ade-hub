---
name: agents-template
description: "The AGENTS.md ladder"
genre: reference
mode: DocumentMode
status: live
---

# The AGENTS.md ladder

Add a rule at the narrowest level where it holds.
Point to inherited rules instead of copying them.

| Level | Owns |
| --- | --- |
| System | Identity, safety, tool contract |
| Project root | Portable rules and local policy |
| Area | Only the area's additional constraints and routes |

Reuse GLOBAL RULES only where every line holds.
Rebuild PROJECT RULES for each repository.
Move project names, paths, branches and terms into the local block.

~~~markdown
# GLOBAL RULES

## Repo Map
[Shared locations for skills, memory, plans, tools and logs.]

## Talking to this operator
[Languages. Answer first. Support objections with evidence.]

## Your knowledge base
[Layer | change rate | job | location. Link to procedures.]

## Hard rules
[Shared data boundaries, isolation, delegation and completion rules.]

# PROJECT RULES

## Rules
[User outcome. Local hazards and stop conditions. Who integrates.]
[Tracker policy and claims route if used. Code entry points. Safe checks and required evidence.]
[Route product scope, binding requirements and accepted decisions to their homes.]
[Installed local skills and when to load them, if useful.]
[Never load or reference a developer checkout in place of an installed skill.]
[Before work, read applicable constraints. During work, flag conflicts.]
[After work, link criteria to evidence and record unverified work.]

## Entities and terms
[Project vocabulary and local meanings.]
~~~

Keep detailed requirements and decisions in their owners.
Route discussion outcomes to an installed `requirements-management` skill when available.
Otherwise separate confirmed decisions and binding requirements from proposals and suggestions.
Record criteria and actionable links in the existing homes.
Use [layers](layers.md) to choose the owner.
