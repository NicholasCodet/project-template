# Project Template

A technology-agnostic foundation for building projects
with AI-assisted development.

Designed to support different languages, frameworks,
platforms and development environments while prioritising
simplicity, security, accessibility and maintainability.

## Getting Started

1. Create a repository using this GitHub template.
2. Clone the new repository to your local environment.
3. Open the project in an agent-compatible development environment.
4. Invoke `$project-init` to begin project discovery
   and initialisation.
5. Review and approve the proposed architecture and setup.

If native skill discovery or `$` invocation is unavailable, ask the agent to read `.agents/skills/project-init/SKILL.md` and follow it explicitly.

The initialisation process adapts this template to the
project's requirements, technical stack and constraints.

No application stack is imposed by default.

## Project Structure

    .
    ├── .agents/
    │   ├── skills/
    │   └── skills.json
    ├── .github/
    │   ├── workflows/
    │   └── dependabot.yml
    ├── docs/
    ├── scripts/
    ├── .editorconfig
    ├── .gitignore
    ├── AGENTS.md
    └── README.md

- `.agents/skills/` — Agent capabilities.
- `.agents/skills.json` — External skill dependency registry.
- `.github/` — Repository automation and maintenance.
- `docs/` — Additional documentation when needed.
- `scripts/` — Project-specific utility scripts.
- `AGENTS.md` — Agent instructions and collaboration principles.

## Agent Capabilities

| Skill | Purpose |
| --- | --- |
| Project Init | Project discovery and initialisation |
| Stack Context | Technical knowledge and dependency maintenance |
| Ponytail | Implementation simplicity |
| CodeGraph | Codebase exploration and impact analysis |
| Archify | Architecture visualisation and diagnosis |

Skills are used selectively according to the project's
requirements and the current task.

## Environment Requirements

The template does not require a specific application
runtime, language or framework.

Some optional agent capabilities have their own
runtime or tooling requirements:

| Tool | Purpose | Requirement |
| --- | --- | --- |
| Git | Version control | Required |
| Node.js 18 or later | Archify | When used |
| Chrome or Chromium | Archify browser checks | For native diagram finalisation |
| CodeGraph CLI | Code intelligence | Optional; verify availability and compatibility when used |

Required tools and compatible versions are verified
during project initialisation or when a relevant
capability is requested.

Missing tools are proposed for installation.
No installation is performed without user approval.

## Continuous Integration

The template includes:

- Repository integrity checks.
- Secret detection.
- GitHub Actions dependency update proposals.

The empty `.github/workflows/ci.yml.template` is a placeholder, not an active workflow.
Project-specific CI is configured during initialisation
according to the selected technology stack.

Deployment and release automation are introduced
only when required.

Environment example files must contain placeholders, never real secrets.

## Maintenance

External skills are tracked in `.agents/skills.json`
using their official sources and installed revisions.

Dependency and skill updates should be reviewed
before being applied.

Use `$stack-context` to review the technical environment,
compatibility and available dependency updates.

Use an explicit skill maintenance request to review
externally sourced skills.

## Development Principles

- Technology and agent independence.
- Simplicity and maintainability.
- Security and privacy by design.
- Accessibility by design.
- Reproducible development environments.
- Proportionate testing and verification.
- Human oversight of significant decisions.

Detailed agent instructions are available in `AGENTS.md`.

## Version Control

The project follows Conventional Commits.

Agent-generated commit messages are suggestions
and require human approval before execution.

## Licensing

This template is intended for private use. Externally sourced skills retain
their respective licences and copyright notices.

Archify includes third-party resources with differing terms, including
non-commercial and share-alike restrictions on some brand marks. Review
its [third-party notices](.agents/skills/archify/THIRD_PARTY_NOTICES.md)
before commercial use or redistribution of restricted resources or the
bundled package. Generic shapes and icons are the default for diagrams.

The licence of each derived project should be
defined according to its own requirements.
