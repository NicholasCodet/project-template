---
name: release-check
description: Assess project release readiness before an important delivery, release candidate, deployment, or publication. Verify applicable quality, testing, security, accessibility, build, documentation, and distribution requirements without automatically releasing or deploying anything.
---

# Release Check

## Objective

Determine whether a project is ready for its intended release
using verified evidence and proportionate quality controls.

Identify blockers, residual risks, and outstanding decisions
before publication.

## Principles

- Follow AGENTS.md and user approval boundaries.
- Remain platform and technology agnostic.
- Adapt checks to project maturity and distribution method.
- Reuse existing validation tools and previous audit results.
- Avoid redundant checks when existing evidence remains valid.
- Never bypass failing quality or security controls.
- Never treat missing verification as a successful result.
- Do not publish, deploy, tag, commit, or push automatically.

## 1. Establish release context

Identify:

- Intended release scope and target audience.
- Target platforms and distribution channels.
- Acceptance criteria and release requirements.
- Changes since the previous release, if applicable.
- Known limitations and outstanding issues.
- Applicable project-specific quality gates.

Determine which checks are relevant to the release.

## 2. Functional readiness

Verify:

- Acceptance criteria are satisfied.
- Critical user journeys have been tested.
- Known regressions have been addressed.
- Error and recovery behaviour has been considered.
- Data integrity is preserved.
- Applicable manual smoke tests have been completed.

Use test-and-debug for unresolved failures.

## 3. Engineering readiness

Verify applicable:

- Unit, integration, and end-to-end tests.
- Type checking and static analysis.
- Build and compilation.
- Production configuration.
- Runtime and dependency compatibility.
- CI workflow results.
- External skill integrity.

Use code-review when material changes remain unreviewed.

Distinguish local validation from remote CI results.
Do not count unavailable or skipped checks as passed.

## 4. Security and accessibility

Verify applicable:

- Security risks and unresolved findings.
- Secrets and credential handling.
- Dependency vulnerabilities.
- Permissions and sensitive data handling.
- Accessibility requirements.
- Platform-specific security and accessibility controls.

Use security-audit when no sufficient current assessment
exists or when material security-sensitive changes were made.

Use appropriate platform-specific accessibility checks.

## 5. Distribution readiness

Verify applicable:

- Version and release identification.
- Release notes and user-facing documentation.
- Required licences and third-party notices.
- Packaging and distribution configuration.
- Signing and platform-specific publication requirements.
- Data migration and backup requirements.
- Rollback or recovery procedures.
- Deployment configuration and monitoring.

Do not impose distribution requirements that are irrelevant
to the project or release channel.

## 6. Report release readiness

Classify each applicable check:

- PASSED
- FAILED
- NOT RUN
- NOT APPLICABLE

Report:

- Release scope.
- Completed checks and supporting evidence.
- Blocking issues.
- Non-blocking issues.
- Unverified requirements.
- Residual risks.
- Recommended next actions.

Provide a final recommendation:

- READY: applicable release requirements are satisfied.
- NEEDS REVIEW: material uncertainty or incomplete verification.
- BLOCKED: unresolved blocking defects or failed required checks.

Explain the basis and limitations of the recommendation.

## 7. Final approval

Present release readiness to the user.

Do not proceed with publication or deployment
without explicit user approval.

When corrections are approved:

- Make focused changes.
- Re-run affected validations.
- Update the readiness assessment.
- Suggest appropriate commit or release notes.