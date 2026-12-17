# Markdown Style Guide

## Overview

This document defines formatting rules for Markdown files in spec-kit-pm-dev.
All documentation — specifications, component READMEs, contributing guides, ADRs — MUST
follow these conventions so that documents are consistent and machine-parseable.

## Document Categories

Different document types use different header structures. Pick the matching template.
The paths are the usual locations; a project creates them only when it needs them.

### Specification (`docs/architecture/specifications/`)

```markdown
# Specification: Short Title

## Status

**Draft** — one-line explanation of current status

## Metadata

- **Created**: YYYY-MM-DD
- **Author**: Name
- **Target**: repository or module path (if applicable)
- **Related**:
  - [Link 1](relative-path.md)
  - [Link 2](relative-path.md)

---

## 1. Overview

Body starts here with numbered top-level sections.
```

Status values: **Draft**, **Active**, **Deprecated**, **Superseded by [link]**

### Component README (`docs/architecture/components/*/README.md`)

```markdown
# Component Name

## Overview

**Repository**: `repo-name`
**Language**: Language + version
**Status**: Early | Active | Stable | Deprecated

Description paragraph.

## Architecture Components

### Sub-component A

...
```

### Contributing Guide (`docs/contributing/`)

```markdown
# Guide Title

## Overview

Description paragraph.

## Section Heading

Content.
```

### ADR (`docs/adr/`)

Follow the standard ADR format: `# Context`, `# Decision`, `# Consequences`.

### Issue (`docs/issues`)

Issues follow the format in [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md).

## Heading Rules

- **H1** (`#`): Document title only, exactly one per file
- **H2** (`##`): Major sections — use numbered form (`## 1. Overview`) in specifications, unnumbered in guides and READMEs
- **H3** (`###`): Subsections — numbered (`### 1.1`) in specifications, named in guides
- **H4** (`####`): Rarely needed, avoid deeper nesting
- Blank line before and after every heading

## Text Formatting

- One blank line between paragraphs
- No trailing whitespace
- Line length is not checked (MD013 is off, see [Rule Rationale](#rule-rationale)); wrap prose
  at about 100-120 characters in source so that diffs stay readable
- Use `**bold**` for key terms on first mention, field names in prose, and status labels
- Use `` `backticks` `` for code identifiers, file paths, CLI commands, field values
- Use `*italic*` sparingly for emphasis in prose
- No icons or emoji — not in headings (`## Priority`, not `## 🎯 Priority`), status fields (`Open`, not `📋 Open`),
  table cells or lists; quoted literal program output is the only exception

## Lists

- Use `-` (hyphen) for unordered lists, not `*` or `+`
- Number ordered lists sequentially (`1.`, `2.`, `3.`); markdownlint checks this (MD029)
- One blank line before and after a list block
- Nested items indented by 2 spaces
- No blank lines between list items within the same level

```markdown
- First item
- Second item
  - Nested item
  - Another nested item
- Third item
```

## Tables

- Header separator row MUST use as many hyphens per column as the header cell has
  characters (backticks included), so the separator has the same width as the header
- Never use the compact form without spaces (`|---|---|`)
- Align columns with spaces for readability in source
- Keep cell content short — move details to footnotes or subsections

**Correct:**

```markdown
| Field | Type | Required | Description |
| ----- | ---- | -------- | ----------- |
| `name` | string | yes | Plugin identifier |
| `version` | string | yes | Semantic version |
```

**Wrong** (compact separators that do not follow the header width):

```markdown
| Field | Type | Required | Description |
|---|---|---|---|
```

## Code Blocks

- Always specify the language after opening backticks: ` ```json `, ` ```go `, ` ```bash `
- **Never use bare ` ``` ` without a language tag.** When the content has no specific
  language (plain-text diagrams, command output, pseudo-code), use ` ```text `
- Keep code blocks focused — show only the relevant fragment
- Indent code inside list items by 2 spaces to maintain list continuity

## Links

- Use relative paths for internal links: `[Plugin Manifest](plugin-manifest.md)`
- Use full URLs for external resources
- Multi-line Related lists use nested bullet form:

```markdown
  - **Related**:
    - [Link A](a.md)
    - [Link B](b.md)
```

- Single Related reference can be inline: `- **Related**: [Link A](a.md)`

## Metadata Block

Specifications and formal documents use a Metadata section with dash-prefixed bold labels:

```markdown
## Metadata

- **Created**: 2026-03-29
- **Author**: Name
- **Target**: `spec-kit-pm-dev` repository
- **Priority**: Medium
- **Related**:
  - [Doc A](a.md)
```

Only include fields that are relevant. Common fields:

| Field | When to use |
| ----- | ----------- |
| Created | Always |
| Author | Always |
| Target | Specs targeting a specific repo or module |
| Priority | When triaging or scheduling work |
| Related | Cross-references to other specs, ADRs, components |

## Frontmatter

Documents have no YAML frontmatter. The exception is a file whose tool reads it, for
example a Claude Code skill (`.claude/skills/<name>/SKILL.md`) or a skill translation
(see [TRANSLATION-WORKFLOW.md](TRANSLATION-WORKFLOW.md#skill-translations)).

## Section Numbering

- Specifications MAY use numbered sections: `## 1. Overview`, `### 1.1 Sub-topic`
  - Recommended for short, stable specs (up to ~8 sections) where it aids navigation
  - Optional for larger or frequently changing specs — descriptive headings are more
    maintainable because inserting a section does not force renumbering
  - When used, numbering starts at 1, subsections use dot notation (1.1, 1.2, 2.1)
  - Be consistent within a single document — either all H2 sections are numbered or none
- Contributing guides, READMEs, and ADRs use descriptive headings without numbers

## File Naming

- Contributing guides: `SCREAMING-KEBAB-CASE.md` (e.g. `MARKDOWN-STYLE.md`, `CODE-STYLE-GO.md`)
- Specifications: `kebab-case.md` (e.g. `plugin-manifest.md`, `task-platform-grpc.md`)
- Component READMEs: `README.md` inside the component directory
- PlantUML diagrams: `kebab-case.puml` alongside the referencing document
- Translations: see [TRANSLATION-WORKFLOW.md](TRANSLATION-WORKFLOW.md)

## PlantUML Files

- Use `@startuml Title` with a descriptive title
- Include `title` directive for rendered output
- Place in the same directory as the referencing spec or component README
- Name with `kebab-case.puml` suffix

## Footer

Specifications and component READMEs end with a creation/update line at the bottom,
separated by `---`:

```markdown
---

**Created**: 2026-03-29
**Last Updated**: 2026-03-29
```

Contributing guides do not need a footer.

## Linting

All Markdown files MUST pass `markdownlint-cli2` with the project configuration.
The same rule set is used in VS Code (via the markdownlint extension) and on the command line.

### Setup

`markdownlint-cli2` needs [Node.js](https://nodejs.org/). Run it with `npx` (no install
step) or install it once:

```bash
npm install -g markdownlint-cli2
```

### Usage

```bash
# Lint all Markdown files of the project (globs come from .markdownlint-cli2.jsonc)
npx --yes markdownlint-cli2

# Lint a single file
npx --yes markdownlint-cli2 docs/contributing/MARKDOWN-STYLE.md

# Fix the violations that can be fixed automatically
npx --yes markdownlint-cli2 --fix docs/contributing/MARKDOWN-STYLE.md
```

### Configuration

The configuration lives in two files at the repository root. VS Code and the command line
read both, so a rule change applies to both environments.

| File | Content |
| ---- | ------- |
| `.markdownlint.jsonc` | The rules and their settings |
| `.markdownlint-cli2.jsonc` | The files to lint (`globs`) and the files to skip (`ignores`) |

Not linted: issue files (`docs/issues/NNN-*.md`, `docs/issues/done/`), ADRs (`docs/adr/`), acceptance protocols
(`docs/testing/`), private notes, `CLAUDE.md`, `.claude/` and `.translated/`. See
`.markdownlint-cli2.jsonc` for the full list.

#### Rule Rationale

All rules not listed here use the markdownlint defaults.

| Rule | Setting | Why |
| ---- | ------- | --- |
| MD013 | off | Long URLs and tables make the line length check noisy |
| MD029 | `ordered` | Ordered lists use sequential numbering (1, 2, 3) |
| MD010 | tabs allowed in code blocks | Java and Go code style uses tabs for indentation |

When you change `.markdownlint.jsonc`, update this table in the same commit.

#### Editor Integration

Install the VS Code extension `davidanson.vscode-markdownlint`. It picks up the
configuration automatically.

### AI Assistant Integration

When creating or editing Markdown files, AI assistants SHOULD run
`markdownlint-cli2` on the changed files and fix any reported violations
before considering the task complete.
