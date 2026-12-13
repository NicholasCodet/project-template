---
name: stack-context
description: Discover and verify a project's technical stack,
  installed dependencies, toolchain, API compatibility and
  available updates. Use during project initialisation,
  technology adoption, migrations, compatibility investigations,
  or explicit technical maintenance requests.
---

# Stack Context

## Purpose

Maintain an accurate and relevant understanding of the project's
technical environment without introducing unnecessary dependencies,
network requests or context consumption.

Remain technology-agnostic and adapt the investigation to the
project's actual requirements.

## Operating Principles

- Prefer local evidence before external research.
- Investigate only what is relevant to the current task.
- Never assume that the latest version is the most suitable version.
- Distinguish verified facts from assumptions.
- Never invent APIs, parameters, commands or configuration options.
- Do not require external accounts, paid APIs or MCP servers.
- Do not install, remove or update dependencies without explicit
  user authorisation.

## Activation

Use this skill when:

- Initialising a new project through `project-init`.
- Introducing a new technology, dependency or development tool.
- Preparing a version migration.
- Investigating compatibility or API-related issues.
- Reviewing dependency versions and maintenance opportunities.
- Explicitly requested by the user.

Do not perform a full stack review for routine development tasks
or minor changes.

## 1. Discover the Technical Environment

Inspect relevant project files and configurations to identify:

- Programming languages and runtimes.
- Frameworks and libraries.
- Package managers and dependency manifests.
- Lockfiles and resolved dependency versions.
- Build systems and development toolchains.
- Testing and validation tools.
- Target platforms and compatibility constraints.

Distinguish between declared, resolved and actually installed
versions whenever possible.

Keep application dependencies separate from development tools
and agent skill dependencies.

Do not classify dependencies bundled inside `.agents/skills/`
as application dependencies unless the project explicitly uses them.

## 2. Verify the Local Environment

Check whether the required tools and runtimes are available.

Use existing tools and non-destructive version checks where
appropriate.

Identify:

- Missing dependencies or tools.
- Unsupported or incompatible versions.
- Environment configuration issues.
- Platform-specific requirements.

When an installation or update is necessary:

1. Verify the official installation source.
2. Explain why the change is required.
3. Propose the appropriate installation command.
4. Request user authorisation.
5. Verify the environment after an authorised installation.

Do not install additional tools solely to perform an investigation
when existing tools are sufficient.

## 3. Verify Technical Knowledge

Use the following sources in order of relevance:

1. Existing project documentation and implementation.
2. Installed dependency source code and type definitions.
3. Bundled documentation and examples.
4. Official version-specific documentation.
5. Official repositories, release notes and changelogs.
6. Trusted secondary sources when primary sources are insufficient.

Verify that examples and APIs apply to the project's actual
dependency versions.

Perform targeted external research only when local evidence is
insufficient or current external information is explicitly required.

Avoid repeated retrieval of information already verified within
the current task.

Report unavailable sources and unresolved uncertainties.

## 4. Review Available Updates

When performing an initial stack review, migration assessment
or requested maintenance review:

- Identify the currently installed or resolved versions.
- Identify newer stable releases using official sources.
- Check relevant release notes and migration guides.
- Identify deprecations, breaking changes and compatibility risks.
- Check available official security advisories.
- Consider platform, runtime and dependency constraints.

Classify proposed updates as:

- Security-critical
- Recommended
- Optional
- Migration required
- Not recommended

Do not recommend an update solely because a newer version exists.

Prioritise security, compatibility, stability and maintainability.

Exclude prerelease versions unless explicitly relevant to
the project's requirements.

## 5. Recommend Changes

For each relevant recommendation, provide:

- Technology or dependency name.
- Current version.
- Proposed version.
- Reason for the recommendation.
- Expected benefits.
- Compatibility and migration risks.
- Relevant official sources.

Clearly distinguish available updates from recommended updates.

Do not modify manifests, lockfiles or installed dependencies
without explicit user authorisation.

## 6. Validate Authorised Changes

After an authorised installation or update:

- Verify the resulting versions.
- Review affected configuration and lockfiles.
- Run relevant existing tests and validation commands.
- Identify regressions or unresolved compatibility issues.
- Report actual verification results.

Never bypass failing checks to complete an update.

## 7. Maintain Project Context

Record durable technical findings only when they provide
ongoing value.

Prefer updating existing project documentation rather than
creating new documentation files.

Avoid duplicating dependency versions already maintained in
manifests or lockfiles.

Do not download or archive entire external documentation sets.

## Reporting

Keep reports concise and proportionate to the investigation.

For a stack review, report:

- Technical environment.
- Missing or incompatible tools.
- Relevant findings.
- Available and recommended updates.
- Security or compatibility concerns.
- Verification limitations.
- Proposed next actions.

For a targeted investigation, report only the findings relevant
to the current task.

State explicitly whether any changes were made.

Follow the project's Git and approval rules.
