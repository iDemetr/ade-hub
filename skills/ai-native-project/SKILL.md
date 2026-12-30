---
name: ai-native-project
description: >-
  Initialize or audit repository agent instructions and knowledge ownership.
  Use for project knowledge structure, requirements routing, onboarding and specialist roles.
---

# AI-native Project

Start with [bootstrap](references/bootstrap.md) for a new setup.
For an audit, trace the existing setup and report findings without editing.
Open only the reference that answers the current question.
Use only skills installed in the target project or harness.
Use doc-gardener for documentation shape and editing when available.

Keep the smallest useful knowledge structure.
Preserve existing paths, identifiers and conventions unless a change is authorized.
For “Зафиксируй итоги обсуждения”, use installed `requirements-management` when available.
Otherwise classify supplied outcomes as binding requirements, accepted decisions or open proposals.
Record confirmed requirements with criteria and decisions in their existing homes.
Link actionable work and evidence to the relevant IDs. See [layers](references/layers.md).

## Routes

| Question | File |
| --- | --- |
| How do I prepare the first change? | [Bootstrap](references/bootstrap.md) |
| Which installed capability fits? | [Capabilities](references/capabilities.md) |
| Where does a fact live? | [Layers](references/layers.md) |
| What tools should be installed? | [Tools](references/tools.md) |
| Which setup commands apply? | [Commands](references/commands.md) |
| Which AGENTS.md level owns this rule? | [Agent instructions](references/agents-template.md) |
| How do I define a specialist? | [Role template](references/role-template.md) |
| Does this task or domain warrant a skill? | [Skill selection](references/skill-template.md) |
| How do I write a step-by-step skill? | [Task procedure](references/task-skill.md) |
| How do I map one domain for lookup? | [Domain knowledge](references/domain-skill.md) |
| Where do operational rules belong? | [Manual template](references/manual-template.md) |
| Does the project need a documentation checker? | [Project gardener](references/project-gardener.md) |
| How do I record an accepted choice? | [ADR template](references/adr-template.md) |
| How do I record a failure? | [Pitfall template](references/pitfall-template.md) |
| How do I test routing and readiness? | [Acceptance](references/acceptance.md) |
| Why was this structure chosen? | [Decision records](references/adr/index.md) |
| What sets the display and prompt? | [UI metadata](agents/openai.yaml) |
