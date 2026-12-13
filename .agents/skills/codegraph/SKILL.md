---
name: codegraph
description: Use the local CodeGraph CLI to understand codebase
  structure, symbol relationships, dependencies and change impact.
  Use for complex debugging, cross-file changes, refactoring,
  architecture investigations and targeted codebase exploration.
---

# CodeGraph

## Purpose

Use CodeGraph to improve codebase understanding, reduce redundant
file exploration and identify potential regression risks.

Use the local CLI exclusively. Do not require MCP servers,
external accounts, hosted services or paid APIs.

## Operating Principles

- Prefer targeted graph queries over broad repository exploration.
- Use CodeGraph only when it provides meaningful value.
- Treat the graph as an analytical aid, not the source of truth.
- Verify important findings against the actual source code.
- Respect the project's security, privacy and approval rules.
- Do not require CodeGraph for the project to function.

## 1. Activation

Use this skill when:

- Investigating unfamiliar or complex code.
- Tracing function calls and symbol relationships.
- Assessing cross-file changes.
- Preparing significant refactoring.
- Investigating architectural dependencies.
- Identifying potential regression risks.
- Identifying potentially affected tests.
- Explicitly requested by the user.

Do not use CodeGraph systematically for isolated or trivial changes.

## 2. Environment Verification

Check whether CodeGraph is available:

    command -v codegraph
    codegraph version

If unavailable, propose installation from the official source:

    npm install -g @colbymchenry/codegraph

Verify that npm is available before proposing this method.
Otherwise, consult the official installation documentation.

Request user authorisation before installing or updating the tool.

Official sources:

- https://github.com/colbymchenry/codegraph
- https://colbymchenry.github.io/codegraph/

Do not run the interactive agent installer or configure MCP
integrations.

Never execute `codegraph` without arguments or
`codegraph install`.

Check telemetry status and keep telemetry disabled.
Request authorisation before changing user-level settings.

    codegraph telemetry
    codegraph telemetry off

## 3. Project Initialisation

Determine whether the project contains application code
that would benefit from indexing.

Do not initialise an empty project template.

Inspect the repository scope and identify generated files,
vendored dependencies, bundled skills and sensitive files
that should not be indexed.

Exclude irrelevant content using supported CodeGraph
configuration mechanisms.

Verify the available exclusion options before initialisation.

Initialise the local graph when appropriate:

    codegraph init --local-only

Keep generated graph data outside version control.
Do not commit the `.codegraph/` directory.

## 4. Index Management

Check the graph state before relying on its results:

    codegraph status

When the index is outdated or automatic synchronisation
is unavailable, update it incrementally:

    codegraph sync

Avoid rebuilding the entire graph unless required.

Use a full rebuild when incremental synchronisation is
insufficient or the installed engine requires it:

    codegraph index

Report indexing errors, unsupported languages and
incomplete symbol resolution when relevant.

## 5. Targeted Exploration

Select only the commands relevant to the task.

### Understand a feature or investigate an issue

    codegraph context "<task>"
    codegraph explore "<query>"

### Locate symbols

    codegraph query "<symbol>"
    codegraph node "<symbol>"

### Trace relationships

    codegraph callers "<symbol>"
    codegraph callees "<symbol>"

### Assess change impact

    codegraph impact "<symbol>"

### Inspect architectural dependencies

    codegraph cycles

### Identify potentially affected tests

    codegraph affected

Use appropriate filters, depth limits and result limits
to avoid excessive output.

Consult `codegraph help <command>` when command syntax
or available options are uncertain.

## 6. Implementation and Verification

Before significant changes:

- Identify relevant symbols and dependencies.
- Assess potential downstream effects.
- Inspect the source code needed to confirm graph findings.
- Identify relevant tests and validation requirements.

After changes:

- Synchronise the graph when necessary.
- Reassess relevant relationships if the change affects them.
- Run appropriate existing tests and validation commands.
- Report unresolved risks.

Do not interpret the absence of graph findings as proof
that no dependencies or regressions exist.

CodeGraph does not replace code review, security analysis,
accessibility assessment or testing.

## 7. Maintenance

When explicitly reviewing development tools or dependencies,
check whether a newer CodeGraph version is available:

    codegraph upgrade --check

Evaluate relevant release notes before recommending an update.

Do not upgrade automatically.

After an authorised update, verify the installed version
and rebuild existing indexes if required.

## 8. Fallback

If CodeGraph is unavailable, unsupported or unreliable:

- Report the limitation.
- Use native repository exploration and search tools.
- Continue the task when possible.

Never make CodeGraph a mandatory dependency of the application.

## Reporting

Keep reports concise and relevant.

Report significant dependencies, affected components,
regression risks and verification limitations.

Avoid reproducing complete graph outputs when a targeted
summary is sufficient.

Follow the project's Git and approval rules.
