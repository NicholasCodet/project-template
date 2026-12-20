---
name: architecture-map
description: Analyse, understand, visualise, and diagnose software architecture. Generate evidence-based architecture maps, dependency diagrams, data flows, structural diagnostics, impact assessments, and standalone HTML reports. Use for explicit architecture reviews, system understanding, architectural planning, or significant refactoring.
---

# Architecture Map

## Objective

Provide an accurate and actionable understanding of a system
through structural analysis, architecture diagnostics,
and clear visual representations.

Combine existing code intelligence with evidence-based
architectural reasoning.

## Principles

- Follow AGENTS.md and user approval boundaries.
- Remain technology and platform agnostic.
- Keep source code analysis read-only by default.
- Prefer existing tools and native capabilities.
- Do not require paid services, accounts, or MCP servers.
- Do not install dependencies or tools without approval.
- Never invent architectural relationships or diagnostic results.
- Distinguish observed, inferred, and proposed architecture.
- Do not disclose private source code to external rendering services.

## 1. Select analysis mode

### MAP

Understand and visualise the system or a selected part of it.

### DIAGNOSE

Investigate architectural health, structural risks,
and opportunities for improvement.

### FULL

Combine architecture mapping and diagnostics
into a unified report.

Adapt analysis depth to the project size, maturity,
and requested scope.

## 2. Establish context

Identify:

- Project purpose and system boundaries.
- Technology stack and runtime.
- Entry points and major components.
- Existing architectural decisions and conventions.
- External systems and dependencies.
- Storage mechanisms and data flows.
- Relevant deployment and execution environments.

Inspect existing documentation before drawing conclusions.

If the project is not yet implemented,
label the architecture as proposed rather than observed.

## 3. Analyse the codebase

Use the codegraph skill and its local capabilities
when available and relevant.

Verify index freshness, language support, and coverage
before relying on its results.

Otherwise inspect source code, manifests,
configuration files, and available native analysis tools.

Identify applicable:

- Modules and component responsibilities.
- Imports and dependency relationships.
- Call paths and execution flows.
- Shared state and data ownership.
- External services and interfaces.
- Persistence and communication boundaries.

Cross-check important relationships against source evidence.

Do not mistake an incomplete graph for the complete system.

## 4. Architecture diagnostics

Evaluate applicable structural concerns:

- Circular dependencies.
- Excessive coupling.
- Low cohesion.
- Architectural boundary violations.
- Inconsistent dependency direction.
- Unnecessary abstractions.
- Duplicated responsibilities.
- Complexity hotspots.
- Unnecessary shared state.
- Fragile initialisation and lifecycle dependencies.
- Architectural drift.
- Potential refactoring impact.
- Missing or unclear component responsibilities.

Prefer deterministic graph checks when sufficient
dependency information is available.

Use existing analysis tools where appropriate.
Do not invent metrics, thresholds, or issue counts.

Distinguish measurable structural findings
from qualitative design concerns.

Consider project constraints before classifying a pattern
as a defect.

## 5. Validate findings

For each material finding:

- Identify affected components and source locations.
- Provide supporting evidence.
- Explain the dependency or behaviour involved.
- Evaluate practical consequences.
- Consider existing architectural decisions and safeguards.
- Assign severity and confidence.
- Recommend the smallest proportionate improvement.
- Identify affected components and verification requirements.

Mark incomplete or uncertain findings explicitly.

Do not treat architectural preferences as confirmed defects.

## 6. Generate visual representations

Select only diagrams relevant to the requested scope:

- System context.
- Component architecture.
- Dependency graph.
- Data flow.
- Sequence.
- State machine.
- Entity relationships.
- Lifecycle.
- Deployment architecture.

Prefer Mermaid as the editable diagram source.

Group components by meaningful system boundaries.

Use consistent relationship directions, labels, and legends.
Avoid unnecessary detail and decorative complexity.

Split large systems into multiple readable views.

Verify that diagram relationships match the available evidence.

Clearly differentiate:

- Observed architecture.
- Inferred relationships.
- Proposed architecture.
- Unverified components.

## 7. Generate HTML reports

When HTML output is requested, produce a standalone
architecture report suitable for local browser consultation.

Include applicable sections:

- Architecture overview.
- Component and dependency maps.
- Relevant data and execution flows.
- Diagnostic findings.
- Evidence and source references.
- Recommended improvements.
- Analysis limitations.

Keep presentation accessible, readable, and responsive.
Support light and dark colour schemes.

Prefer locally available Mermaid rendering tools
to generate static diagram assets.

Use self-contained HTML with embedded assets where possible.

Do not require external scripts, fonts, CDNs, tracking,
or remote resources to display the report.

Escape source-derived text and reject unsafe executable content.

If a suitable renderer is unavailable,
request approval to install an appropriate tool
or provide Markdown and Mermaid as the fallback.

Do not claim HTML rendering succeeded without verifying it.

## 8. Recommend improvements

Prioritise recommendations according to:

- Risk and impact.
- Architectural clarity.
- Maintainability.
- Implementation complexity.
- Migration and regression risks.
- Existing project constraints.

Apply ponytail principles.

Use task-routing for substantial architectural investigations.

Recommend incremental improvements over speculative rewrites.

Do not modify architecture or source code
without explicit user approval.

## 9. Report and maintenance

Summarise:

- Analysis scope and available evidence.
- Tools and checks performed.
- Architecture diagrams.
- Confirmed and suspected findings.
- Recommended actions.
- Coverage limitations and unverified areas.

When saving diagrams, retain an editable source
and identify the analysed revision or working tree state.

Do not generate permanent architecture documentation
unless requested or justified by an approved project need.

Do not continuously regenerate diagrams by default.

## 10.Visual design guidelines

Treat visualisations as tools for understanding,
not decorative illustrations.

- Prioritise diagrams over introductory text.
- Use clear hierarchy, readable labels, and balanced spacing.
- Keep diagram themes consistent with the report theme.
- Group components by meaningful architectural boundaries.
- Minimise overlapping edges and unnecessary complexity.
- Use consistent visual semantics across diagrams.
- Highlight circular dependencies and boundary violations.
- Associate diagnostic findings with affected components.
- Use labels and line styles alongside colour.
- Provide legends when visual encodings require explanation.
- Include navigation for lengthy reports.
- Avoid redundant explanations and decorative elements.

For complex systems, prefer multiple focused diagrams
over an overcrowded global representation.