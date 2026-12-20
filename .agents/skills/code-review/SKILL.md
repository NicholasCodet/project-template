---
name: code-review
description: Perform evidence-based code reviews of user-written or agent-generated changes, commits, branches, and pull requests. Evaluate correctness, maintainability, simplicity, security, accessibility, performance, and test coverage. Report actionable findings without automatically modifying code.
---

# Code Review

## Objective

Provide an experienced engineering second opinion that
identifies meaningful defects, risks, and improvement opportunities.

Support the author's decisions rather than replacing them.

## Principles

- Follow AGENTS.md and user approval boundaries.
- Keep reviews read-only by default.
- Respect the project's architecture and conventions.
- Prioritise correctness over personal preferences.
- Prefer evidence over assumptions.
- Avoid speculative findings and unnecessary refactoring.
- Never weaken security or accessibility for simplicity.
- Keep review depth proportionate to the change.

## 1. Establish review scope

Identify:

- The requested files, changes, commit, or branch.
- The intended behaviour and acceptance criteria.
- Relevant architecture and project conventions.
- Affected components, callers, and dependencies.
- Existing tests and validation results.

Review connected code when necessary.
Do not evaluate a diff in isolation when context matters.

## 2. Evaluate correctness

Check applicable concerns:

- Logic and control flow.
- Edge cases and failure conditions.
- State and lifecycle management.
- Data integrity and consistency.
- Error handling and recovery.
- Concurrency and asynchronous behaviour.
- Compatibility and unintended regressions.

Verify that the implementation satisfies its intended purpose.

## 3. Evaluate engineering quality

Review:

- Readability and maintainability.
- Unnecessary complexity and abstractions.
- Duplication and existing reusable functionality.
- Separation of responsibilities.
- Dependency management.
- Performance and resource usage.
- Consistency with established project conventions.

Use ponytail principles where relevant.

Do not suggest changes based solely on personal style.

## 4. Evaluate security and accessibility

Check relevant:

- Input validation and trust boundaries.
- Permissions and sensitive data handling.
- Unsafe operations and dependency risks.
- Keyboard and assistive technology support.
- Accessible interaction and feedback.
- Platform-specific accessibility requirements.

Recommend a dedicated security-audit when the scope or
risk exceeds an ordinary code review.

## 5. Evaluate test coverage

Determine whether tests cover:

- Intended behaviour.
- Important edge cases.
- Relevant failure conditions.
- Previously identified regressions.
- Critical data and state transitions.

Use test-and-debug when deeper investigation is required.

Do not equate high coverage percentages with test quality.

## 6. Validate findings

For each suspected issue:

- Identify the affected location.
- Trace the relevant behaviour.
- Establish a realistic failure scenario.
- Consider existing safeguards.
- Distinguish confirmed defects from uncertain risks.

Avoid duplicate findings and unsupported conclusions.

## 7. Report

Prioritise findings:

- CRITICAL: severe security, integrity, or reliability issue.
- HIGH: substantial defect or regression.
- MEDIUM: meaningful maintainability or correctness concern.
- LOW: minor actionable improvement.

For each finding, provide:

- Severity and confidence.
- File and location.
- Description and supporting evidence.
- Practical consequence.
- Recommended minimal correction.

Distinguish optional suggestions from actual defects.
Acknowledge particularly effective decisions when useful.

Summarise:

- Review scope.
- Findings by severity.
- Validation performed and limitations.
- Remaining risks.
- Recommended next action.

Do not manufacture findings when no material issue is found.

## 8. Remediation

Do not modify reviewed code without user approval.

When corrections are approved:

- Preserve unrelated work.
- Address findings in priority order.
- Make focused changes.
- Run relevant validation.
- Suggest a commit message.

Do not commit or push without user approval.