---
name: task-routing
description: Assess task complexity, risk, and uncertainty to recommend an appropriate execution strategy, model capability, and reasoning effort. Use when explicitly requested or when substantial complexity, risk, or potential resource savings justify an execution strategy review.
---

# Task Routing

## Objective

Balance quality, reliability, execution time, and resource usage
by matching execution effort to the actual needs of the task.

Use the least resource-intensive strategy that can reliably
satisfy the requested outcome.

## Principles

- Follow AGENTS.md and user approval boundaries.
- Remain model, provider, and technology agnostic.
- Do not hardcode model names or assume model availability.
- Prefer single-agent execution by default.
- Never compromise correctness, security, or accessibility
  to reduce resource usage.
- Avoid routing overhead for trivial tasks.
- Do not install additional orchestration tools or paid services.

## 1. Assess the task

Evaluate:

- Complexity and ambiguity.
- Required technical expertise.
- Scope and number of affected components.
- Dependencies and existing architecture.
- Security and data integrity risks.
- Reversibility of changes.
- Verification difficulty.
- Potential for independent subtasks.

Do not use file count or code size as the sole measure
of complexity.

## 2. Classify complexity

### LIGHT

Small, well-defined, low-risk, reversible changes.

Prefer a lightweight model and low reasoning effort.

### STANDARD

Routine implementation, isolated features, ordinary debugging,
and changes with clear acceptance criteria.

Prefer a balanced model and medium reasoning effort.

### COMPLEX

Architectural decisions, cross-component changes,
difficult debugging, and uncertain requirements.

Prefer a capable reasoning model and higher reasoning effort.

### CRITICAL

Security-sensitive operations, irreversible changes,
data migrations, and tasks with substantial failure impact.

Prioritise reliability, careful reasoning, and verification.
Recommend stronger model capability and additional review
when justified.

## 3. Select an execution strategy

Prefer:

- Direct execution for small and well-defined tasks.
- A focused plan for multi-step or complex tasks.
- Existing specialised skills when relevant.
- Task decomposition when it reduces complexity or risk.
- Subagents only when authorised and genuinely beneficial.

Do not delegate tightly coupled work unnecessarily.
Account for coordination and context duplication overhead.

## 4. Apply available routing capabilities

Discover supported model and reasoning controls when needed.

If model selection is supported and authorised for delegated tasks,
select a suitable available model for each task.

If the current model cannot be changed directly,
recommend an appropriate model capability and reasoning effort.

Do not claim to have changed a model or reasoning setting
unless the change is confirmed by the execution environment.

Do not modify persistent model configuration without approval.

## 5. Reassess when necessary

Increase the recommended effort when:

- New dependencies or architectural constraints emerge.
- Assumptions prove incorrect.
- Repeated attempts fail.
- Security or data integrity risks increase.
- Verification cannot establish sufficient confidence.

Reduce unnecessary planning and investigation
when the remaining work is straightforward.

## 6. Communicate proportionately

Avoid reporting routing decisions for routine tasks.

For explicit routing requests or material changes in strategy,
report briefly:

- Complexity level.
- Recommended model capability and reasoning effort.
- Execution strategy.
- Reason for escalation or delegation, if applicable.

Continue with the current available capabilities when appropriate.
Do not interrupt routine work solely to recommend a model change.