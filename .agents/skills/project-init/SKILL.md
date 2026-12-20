---
name: project-init
description: Guide the discovery, technical framing and
  initialisation of a new project from a technology-agnostic
  template. Use when explicitly requested to initialise a
  new project or configure its initial development environment.
---

# Project Init

## Purpose

Transform the universal project template into a project-specific
development environment based on validated product requirements,
technical decisions and constraints.

Guide the user through discovery, architecture, configuration
and verification without imposing unnecessary technologies,
dependencies or complexity.

## Operating Principles

- Remain technology-agnostic.
- Adapt the process to the complexity and maturity of the project.
- Prefer the simplest suitable architecture.
- Do not assume a technology stack before understanding the project.
- Respect existing files, user decisions and project conventions.
- Reuse existing information instead of asking redundant questions.
- Separate product discovery from technical implementation.
- Obtain user approval before structural changes or installations.
- Do not require paid services, external accounts or MCP servers.
- Follow the project's AGENTS.md instructions.

## Activation

Use this skill only when explicitly requested.

Inspect the repository before beginning.

Determine whether the workspace is:

- An untouched project template.
- A partially initialised project.
- An existing project.

Do not initialise or restructure an existing project without
explicit user approval.

Do not execute the full initialisation process automatically
when opening a new session.

## 1. Product Discovery

Establish a sufficient understanding of:

- Project vision and purpose.
- Problem to solve.
- Intended users or audience.
- Product objectives.
- Core features and scope.
- Target platforms.
- Functional and non-functional requirements.
- Relevant constraints.
- Expected project maturity and delivery objectives.

Ask focused questions only when information is missing
or requires clarification.

Adapt the depth of discovery to the project.

Distinguish confirmed requirements from assumptions,
open questions and future opportunities.

Do not require exhaustive specifications before a small
prototype can be initialised.

## 2. Technical Discovery

Identify the project's technical needs and constraints,
including where relevant:

- Programming languages and frameworks.
- Runtime and target platforms.
- Data storage and persistence.
- Network and external service requirements.
- Security and privacy.
- Accessibility.
- Performance.
- Hardware or platform limitations.
- Testing and validation.
- Deployment or distribution.
- Long-term maintainability.

When technical decisions are unresolved:

- Present relevant alternatives.
- Explain their benefits, limitations and trade-offs.
- Recommend a proportionate solution.
- Obtain user approval before adopting it.

Do not impose a preferred framework or architecture.

## 3. Stack Context

Use the `stack-context` skill to establish and verify
the proposed technical environment.

Identify:

- Required languages, runtimes and toolchains.
- Available and missing local tools.
- Suitable dependency versions.
- Compatibility requirements.
- Relevant official documentation.
- Known security or maintenance concerns.

Prefer stable and compatible versions.

Do not automatically select the latest available version
when a more suitable version exists.

Propose installation commands for missing requirements.

Do not install or update tools without user authorisation.

## 4. Architecture Proposal

Prepare a concise initial architecture proposal covering
the relevant aspects of:

- Repository structure.
- Application architecture.
- Technology stack.
- Dependencies and development tools.
- Testing and validation strategy.
- Security and accessibility requirements.
- CI and delivery strategy.
- Documentation requirements.
- Project-specific agent skills.

Distinguish essential components from optional
or future additions.

Avoid speculative abstractions, unnecessary layers
and premature optimisation.

Use the `ponytail` skill when relevant to challenge
unnecessary complexity.

When architecture visualisation is requested, use `architecture-map`
as appropriate. If a standalone HTML diagram is needed, check for a
suitable local renderer such as Mermaid CLI (`mmdc`) and its runtime
requirements. If unavailable, offer Markdown and editable Mermaid as
an alternative; request approval before installing any tool. Mermaid
CLI, Node.js and a headless browser are not required for ordinary
initialisation.

Present the proposal before implementation.

Obtain explicit user approval for the initial architecture
and its associated installation requirements.

## 5. Environment Setup

After approval, initialise the project according to
the validated architecture.

Where appropriate:

- Create the application structure.
- Configure the selected stack.
- Install authorised dependencies.
- Configure development and build tools.
- Configure testing and validation tools.
- Adapt .editorconfig and .gitignore.
- Review ignore rules and potentially ignored source files before the first commit.
- Preserve relevant universal template configurations.
- Configure project-specific agent instructions.

Use official project initialisation tools when suitable.

Do not overwrite existing user work.

Do not introduce unrelated features or implement
the product beyond the approved initial setup.

Report unexpected conflicts or structural decisions
that require additional approval.

## 6. Project Skills

After the project scope and technology stack are approved, use
`find-skills` to review existing project and user-level capabilities
and identify specialised skills that could provide meaningful value.
Continue without additional skills when they are unnecessary.
Use `skillspector` before integrating an external skill.

For each proposed external skill:

- Explain its purpose.
- Verify its official source and licence.
- Identify its dependencies and runtime requirements.
- Consider maintenance, security and context consumption.
- Request user approval before integration.

Register externally sourced skills in
`.agents/skills.json` using their verified source,
revision, destination and licence.

Preserve applicable licence files and notices.

Do not install overlapping or speculative skills
without a justified need.

Verify that existing universal skills have the tools
required for their intended use.

Keep optional tools non-blocking when unavailable.

## 7. Continuous Integration

Preserve the universal repository checks unless an
approved project requirement justifies changing them.

After stack and architecture approval, design a project-specific CI
workflow based on the actual technology stack.

Where relevant, configure:

- Dependency installation.
- Formatting and linting checks.
- Static analysis and type checking.
- Unit and integration tests.
- Security checks.
- Accessibility checks.
- Build and compilation validation.

Use `.github/workflows/ci.yml.template` as the
placeholder for the project-specific workflow.

When meaningful CI checks are available, populate
the placeholder and rename it to `ci.yml`.

If meaningful checks cannot yet be defined,
retain the placeholder and report the limitation.

Do not introduce deployment or release automation
without user approval.

Prefer least-privilege permissions and verified,
pinned versions of external GitHub Actions.

Adapt Dependabot configuration to supported project
dependencies when relevant and approved.

## 8. Code Intelligence

Assess whether the project contains application code
that would benefit from CodeGraph.

Use the `codegraph` skill when relevant.

Verify tool availability, compatibility and telemetry
settings before initialising an index.

Exclude bundled skills, vendored dependencies,
generated files and irrelevant resources.

Keep generated indexes outside version control.

Do not initialise an empty or trivial codebase
solely because CodeGraph is available.

Do not make CodeGraph a mandatory application dependency.

## 9. Documentation

Update README.md to reflect the actual project.

Document where relevant:

- Project purpose and scope.
- Technology stack.
- Requirements and installation.
- Development and usage instructions.
- Build and validation commands.
- Important constraints and conventions.

Adapt project-specific instructions in AGENTS.md
without weakening its universal security,
accessibility and approval principles.

Create additional documentation in `docs/` only
when justified by project complexity or information
that cannot be maintained effectively elsewhere.

Avoid duplicate sources of truth.

Do not create speculative architecture documents,
roadmaps or task files without a clear need.

## 10. Verification

Verify the initialised environment using relevant
non-destructive checks.

Where available:

- Verify installed dependencies and versions.
- Validate configuration files.
- Run formatting, linting and static analysis.
- Run existing tests.
- Verify build or compilation.
- Review security and accessibility requirements.
- Validate skill paths and dependency records.
- Review the resulting Git diff.

Distinguish successful checks from checks that
could not be performed.

Do not claim that remote CI workflows have passed
unless their results have been verified.

Never bypass failing checks or disable protections
to complete initialisation.

## 11. Completion

Provide a concise initialisation report covering:

- Confirmed project scope.
- Selected stack and architecture.
- Installed tools and dependencies.
- Configured skills and workflows, including whether project-specific CI is configured.
- Completed verification.
- Remaining limitations or unresolved decisions.
- Recommended next development steps.

Once initialisation is complete:

- Before proposing removal, require explicit user confirmation that this is a derived project, not the original template. If uncertain, retain the skill.
- Obtain separate user approval before removal.
- After authorised removal, review and remove obsolete project-init references, including in AGENTS.md and README.md.
- Never remove this skill from the original template.
- Suggest a Conventional Commit message based on
  the actual changes.

Do not stage, commit or push changes without
explicit user authorisation.

If initialisation is incomplete, retain this skill
and report what remains to be completed.
