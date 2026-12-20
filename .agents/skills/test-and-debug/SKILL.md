---
name: test-and-debug
description: Apply proportionate testing, test-driven development, systematic debugging, root cause analysis, and regression prevention. Use for behaviour changes, complex bugs, failing tests, and explicit testing or debugging requests.
---

# Test and Debug

## Objective

Establish confidence in software behaviour through meaningful
tests, evidence-based investigation, and verified corrections.

Prefer reliable evidence over assumptions.

## Principles

- Follow AGENTS.md and user approval boundaries.
- Remain language, framework, and platform agnostic.
- Reuse existing project testing tools and conventions.
- Keep changes minimal and focused.
- Test observable behaviour rather than implementation details.
- Never weaken security, accessibility, or data integrity
  to make a test pass.
- Do not install new testing dependencies without approval.

## 1. Understand expected behaviour

Before implementation or debugging:

- Identify the intended behaviour.
- Establish measurable acceptance criteria.
- Inspect existing code, tests, and relevant documentation.
- Identify important edge cases and failure conditions.
- Determine the appropriate verification strategy.

Clarify material ambiguity before changing behaviour.

## 2. Test-driven development

Use TDD when appropriate for:

- New non-trivial business logic.
- Bug fixes and regression prevention.
- Behaviour changes with clear expected outcomes.
- Critical data and state transitions.

Follow the Red-Green-Refactor cycle:

1. RED: Write a focused test demonstrating the expected behaviour
   or reproducing the defect. Confirm it fails for the right reason.
2. GREEN: Implement the smallest complete change that passes.
3. REFACTOR: Improve clarity without changing behaviour.
4. VERIFY: Run the relevant tests.

Do not force TDD when it adds unnecessary complexity,
such as trivial documentation or purely visual adjustments.

Use appropriate alternative verification in those cases.

## 3. Systematic debugging

Before attempting a fix:

- Inspect the reported symptoms and available evidence.
- Reproduce the issue whenever practical.
- Identify relevant logs, errors, inputs, and state.
- Trace the affected execution and data flow.
- Examine recent changes when relevant.

Form a specific, testable hypothesis.

Change one relevant variable at a time when investigating.
Reject unsupported hypotheses and reassess the evidence.

Identify the root cause before implementing a permanent fix.

If the defect cannot be reproduced or the cause cannot
be established, report the uncertainty.

## 4. Implement the correction

- Address the root cause rather than masking symptoms.
- Preserve unrelated behaviour and existing work.
- Avoid speculative refactoring and unrelated improvements.
- Add a regression test when practical.
- Preserve compatibility and existing security controls.

If a temporary mitigation is necessary, identify it explicitly,
explain its limitations, and request approval when appropriate.

## 5. Verify

Select applicable checks:

- Unit tests.
- Integration tests.
- End-to-end tests.
- Platform-native tests.
- Static analysis and type checking.
- Accessibility checks.
- Build verification.
- Manual smoke tests.

Start with focused checks, then expand coverage
according to the change's risk and impact.

Do not modify valid assertions merely to make tests pass.
Never claim a check passed if it was not executed.

Distinguish pre-existing failures from introduced regressions.

## 6. Report

Summarise:

- Expected behaviour or identified problem.
- Root cause, when established.
- Changes made.
- Tests added or updated.
- Validation results.
- Remaining risks or unverified behaviour.

Suggest a commit message when appropriate.
Do not commit or push without user approval.