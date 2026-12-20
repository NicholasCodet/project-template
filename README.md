# Project Template

A reusable, technology-agnostic foundation for AI-assisted software development. It supports different languages, platforms and development environments while prioritising simplicity, security, accessibility and maintainability.

The template does not impose an application stack, orchestration system or paid agent tooling.

## Getting started

1. Create a repository using this GitHub template.
2. Clone the new repository to your local environment.
3. Open it in your agent-compatible development environment.
4. Invoke `$project-init` and provide the project brief, requirements and constraints.
5. Review and approve the proposed stack, architecture and setup.

If native skill discovery or dollar-sign invocation is unavailable, ask the agent to read `.agents/skills/project-init/SKILL.md` and follow it explicitly.

Project initialisation establishes the project context, checks tools and compatibility, identifies useful specialised skills and proposes an appropriate structure and validation strategy. Only after approval does it configure the project and any applicable stack-specific CI. Missing tools and external skill integrations require authorisation.

Existing work is preserved. Any incomplete setup or unavailable validation is reported. Opening a new session does not automatically initialise the project.

## Repository structure

```text
.
├── .agents/
│   ├── skills/
│   └── skills.json
├── .github/
│   ├── workflows/
│   │   ├── ci.yml.template
│   │   └── repository-checks.yml
│   └── dependabot.yml
├── docs/
├── scripts/
│   ├── test_skill_integrity.py
│   └── verify_skill_integrity.py
├── .editorconfig
├── .gitignore
├── AGENTS.md
└── README.md
```

- `.agents/skills/` — Universal and project-specific agent capabilities.
- `.agents/skills.json` — Registry of approved external skill bundles.
- `.github/` — Repository automation and maintenance.
- `docs/` — Additional documentation when justified.
- `scripts/` — Repository integrity checks and other utility scripts when needed.
- `AGENTS.md` — Agent collaboration, engineering and approval rules.

Application-specific files and dependencies are introduced during initialisation, not in the template.

## Agent capabilities

The template provides 12 universal skills. Use them selectively; they are not intended to run together on every task.

| Skill | Responsibility and activation |
| --- | --- |
| `project-init` | Discover and initialise a project when explicitly requested. |
| `stack-context` | Check stack compatibility, tool versions and relevant updates during initialisation or technical reviews. |
| `find-skills` | Discover and evaluate useful specialised skills on request or during initialisation. |
| `architecture-map` | Map, visualise and diagnose architecture on request or for substantial structural investigations. |
| `codegraph` | Explore complex code relationships and change impact through an optional local CLI. |
| `task-routing` | Recommend a proportionate execution strategy and reasoning effort when warranted by complexity, risk or uncertainty. |
| `ponytail` | Challenge unnecessary complexity in implementation, architecture and refactoring. |
| `test-and-debug` | Investigate defects, verify behaviour changes and prevent regressions. |
| `code-review` | Provide evidence-based quality reviews when requested or for substantial changes. |
| `skillspector` | Review external skills before integration or updates. |
| `security-audit` | Assess application security on request or when needed before release. |
| `release-check` | Assess readiness before important deliveries, release candidates or publication. |

Architecture Map supports **MAP** (understand and represent), **DIAGNOSE** (investigate structural risks) and **FULL** (combine both). It can produce editable Mermaid diagrams and standalone HTML reports with locally rendered assets. Rendering is optional; Markdown and Mermaid sources remain available as a fallback. Generated reports are created on demand, not committed by default.

## Environment and optional tooling

No application runtime, framework or package manager is required merely to start from this template.

Git is used for version control. The local integrity scripts require Python 3.9 or later; the workflow's skill metadata check uses Ruby. GitHub Actions runs repository checks and downloads the pinned Gitleaks CLI with checksum verification for secret detection.

Optional agent tooling is separate from application dependencies:

| Tool | Purpose and considerations |
| --- | --- |
| CodeGraph CLI | Code exploration when useful. Set `CODEGRAPH_TELEMETRY=0` for every command. |
| SkillSpector CLI | Static-only external skill reviews; see its skill for supported versions and prerequisites. Static scans can contact OSV.dev. |
| Mermaid CLI (`mmdc`) | Local diagram rendering for HTML reports. May require Node.js and a compatible headless browser. |

The initialisation skill or the relevant capability verifies required tools and compatible versions. Missing tools are proposed for installation, not installed without approval. Mermaid CLI and its rendering prerequisites are not required for ordinary initialisation.

## Continuous integration

The template provides repository integrity checks, secret detection and GitHub Actions dependency update proposals through Dependabot.

`.github/workflows/ci.yml.template` is an empty placeholder, not an active workflow. Suitable application-specific build, test and other checks are configured after the project stack and architecture are approved. Deployment and release automation are introduced only when justified and authorised.

Use placeholder values in environment example files. Never commit actual secrets.

Passing CI means its configured checks passed; it is not proof of complete security, accessibility or application correctness.

## Maintenance

External skills are recorded in `.agents/skills.json` with their authoritative source, approved revision and integrity information. Custom skills are versioned directly in the repository and are not listed in this external-skill registry.

Each external skill's `integrity` maps every bundle-relative POSIX path, sorted by path, to its SHA-256 file digest. The integrity verifier checks the complete local file set and rejects symlinks.

For approved external skill updates:

1. Verify the official source, exact revision and applicable licences.
2. Review the complete candidate bundle with SkillSpector before activating it.
3. Integrate only after a satisfactory assessment and user approval.
4. Preserve required notices and explicitly record approved intentional differences.
5. Update the revision and sorted integrity digests together.
6. Run the available validators, including the following checks from the repository root:

```bash
python3 scripts/verify_skill_integrity.py
python3 scripts/test_skill_integrity.py
```

Never refresh hashes merely to make a failed check pass. Review changes to bundle files and registry hashes together.

Use `$stack-context` to review technology versions, compatibility and available updates when relevant. Review external skill maintenance separately. A project created from the template can evolve independently.

## Development principles

- Technology independence and proportionate engineering.
- Security, privacy and accessibility by design.
- Reproducible environments and evidence-based verification.
- Minimal, focused changes and meaningful tests.
- Human oversight of significant decisions.
- Concise documentation and transparent reporting of limitations.

See `AGENTS.md` for detailed collaboration and approval rules.

## Version control

The project follows Conventional Commits. The agent proposes concise commit messages for meaningful changes; staging, committing, pushing and releasing require explicit user authorisation.

## Intended use

This template is intended for private use. Externally sourced skills retain their own licences and notices; review the applicable distribution terms before sharing the template or a derived project.
