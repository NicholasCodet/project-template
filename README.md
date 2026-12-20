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

Initialisation discovers the project's goals and constraints, checks
the proposed stack and local tools, and presents an architecture and
setup for approval. After approval, it configures the environment and
stack-specific CI where useful, reviews relevant skills, and verifies
the result. Installations and external skill integrations need approval.
Existing work is preserved and incomplete setup is reported.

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

| Skill | Responsibility and activation |
| --- | --- |
| Project Init | Discover and initialise a project when explicitly requested. |
| Stack Context | Verify the stack, tools and compatibility during initialisation, adoption, migrations or maintenance reviews. |
| Ponytail | Challenge unnecessary complexity in relevant implementation, architecture and refactoring work. |
| CodeGraph | Explore complex code relationships and impact using the optional local CLI. |
| Find Skills | Discover and evaluate specialised skills on request or during project initialisation. |
| SkillSpector | Review external skills before integration or updates, or on explicit request. |
| Security Audit | Audit security when explicitly requested or needed for a release review. |
| Task Routing | Assess execution strategy when explicitly requested or when complexity, risk or uncertainty warrants it. |
| Test and Debug | Investigate non-trivial defects and verify behaviour changes and regressions. |
| Code Review | Review changes when requested or when substantial work needs a dedicated assessment. |
| Release Check | Assess readiness before important deliveries, release candidates or publication. |
| Architecture Map | Map or diagnose architecture on request or when a substantial architecture investigation warrants it. |

Skills are used selectively according to the project's
requirements and the current task.

Architecture Map offers **MAP** for understanding structure,
**DIAGNOSE** for structural risks, and **FULL** for both. It prefers
editable Mermaid diagrams and can produce standalone HTML reports when
requested. Saved diagrams retain their Mermaid source; HTML reports
embed local assets and do not require external rendering services.

## Environment Requirements

The template does not require a specific application
runtime, language or framework.

Git is needed for version control. The local integrity checks use
Python 3.9 or later; the workflow's skill metadata check uses Ruby.
GitHub Actions runs these checks and downloads its pinned, verified
Gitleaks CLI for secret detection.

Optional agent tooling is separate from application dependencies:

- CodeGraph CLI is used only for relevant code exploration; disable
  telemetry with `CODEGRAPH_TELEMETRY=0` for each command.
- SkillSpector CLI is used for external skill reviews in static-only
  mode. Its skill documents the supported version and installation
  prerequisites; static scans can contact OSV.dev.
- Mermaid CLI (`mmdc`) can render architecture diagrams locally for
  standalone HTML reports. Rendering may require Node.js and a compatible
  local headless browser. None is required for ordinary initialisation;
  Markdown and editable Mermaid remain available as a fallback.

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

Each external skill's `integrity` maps every bundle-relative POSIX file
path, sorted by path, to its SHA-256 digest. CI checks the complete local
file set and rejects symlinks; custom skills are not in this registry.
For an approved update, verify the upstream revision, review all changes
and licences, then explicitly update the revision and the sorted file
digests together. Run `python3 scripts/verify_skill_integrity.py` and
`python3 scripts/test_skill_integrity.py` afterwards. Never refresh
digests merely to make a failed check pass.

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

## Intended Use

This template is intended for private use. Externally sourced skills
retain their own licences and notices; review distribution terms before
sharing the template or a derived project.
