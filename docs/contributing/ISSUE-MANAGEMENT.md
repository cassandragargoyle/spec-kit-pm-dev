# Issue Management for spec-kit-pm-dev

## Overview

This document defines how issues are created, tracked, and archived in the
spec-kit-pm-dev project.

> **Issue tracking mode: `github`.** Code and issues both live on GitHub
> (`https://github.com/CassandraGargoyle/spec-kit-pm-dev`). **GitHub is the single source of truth for the issue
> list**: number, status, labels, and assignee live on GitHub. The repository
> keeps only the long-form write-up of each issue.

- Open issues: <https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues>
- Closed issues: <https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues?q=is%3Aissue+is%3Aclosed>

## No List of Issues

`docs/issues/README.md` **does not list the issues** — there are no overview
tables. A shared Markdown table that every branch edits when it creates or
closes an issue causes frequent merge conflicts. Use the GitHub issue list
instead.

## GitHub-First Workflow

The issue is **created on GitHub first**, so **GitHub assigns the number
`N`**. The GitHub issue carries only the basics (title, a short description,
and a link to the detail file). The full write-up lives in
`docs/issues/NNN-<slug>.md`, where `NNN` is the GitHub issue number
zero-padded to three digits.

The `create-issue` skill (`/create-issue`) automates steps 1–3.

### 1. Create the GitHub issue

```bash
gh issue create --repo CassandraGargoyle/spec-kit-pm-dev \
  --title "Short descriptive title" \
  --body "One-line summary. Full details: docs/issues/NNN-<slug>.md" \
  --label enhancement,medium
```

Take `N` from the URL that `gh` prints. **Never invent a number.**

### 2. Write the detail file

Create `docs/issues/NNN-<slug>.md` with the `# Issue #N: Title` heading,
problem description, acceptance criteria, and testing notes (see
[Detail File Template](#detail-file-template)).

### 3. Link the detail file from GitHub

```bash
gh issue edit N --repo CassandraGargoyle/spec-kit-pm-dev --body "One-line summary.

Full details: https://github.com/CassandraGargoyle/spec-kit-pm-dev/blob/main/docs/issues/NNN-<slug>.md"
```

The link works once the file reaches `main`.

### 4. Reference the number

- Branches: `feature/NNN-<short-name>`, `fix/NNN-<short-name>`
- Commits: `feat(NNN): …`, `fix(NNN): …`; `refs #N` or `closes #N` in the body

### 5. Archive on completion

When the issue reaches `Implemented` or `Closed`:

```bash
git mv docs/issues/NNN-<slug>.md docs/issues/done/
gh issue close N --repo CassandraGargoyle/spec-kit-pm-dev --comment "Implemented in <version/commit>."
```

Update the GitHub body link to the `done/` path. Run `git push` and
`gh issue close` as separate commands and check the result of each.

## Numbering

- GitHub issues and pull requests share one counter, so numbers skip where
  a pull request used one.
- Files use three-digit zero padding (`009-…`, `150-…`); GitHub references
  do not (`#9`, `#150`).

## File Structure

```text
docs/
├── issues/
│   ├── README.md          # layout and workflow notes only — NO list of issues
│   ├── NNN-<slug>.md      # active issue write-up (NNN = GitHub issue number)
│   └── done/              # archived issues (Implemented / Closed / Moved)
│       └── NNN-<slug>.md
└── testing/
    └── acceptance-NNN.md  # tester acceptance protocol
```

Any tool that resolves an issue by number must look in both
`docs/issues/` and `docs/issues/done/`.

## File Naming

- **Pattern**: `NNN-<slug>.md`, lowercase kebab-case (see
  [NAMING-CONVENTIONS.md](NAMING-CONVENTIONS.md))
- **`<slug>`**: lowercase ASCII letters and digits, words separated by a
  single hyphen; no spaces, underscores, uppercase, or diacritics

## Detail File Template

```markdown
# Issue #N: Title

**Status**: Open
**Type**: Bug | Enhancement | Documentation | Task
**Priority**: Critical | High | Medium | Low
**Created**: YYYY-MM-DD
**GitHub**: #N
**Related**: #...

## Summary

## Problem Description

## Acceptance Criteria

1. ...

## Testing
```

## Status Values

- Open — needs work
- In Progress — actively worked on (GitHub label `in-progress`)
- Implemented — completed (file in `done/`, GitHub issue closed as completed)
- Closed — closed without implementation (file in `done/`, closed as not planned)
- Moved — moved to another project (file in `done/`)
- On Hold — temporarily paused

## Labels

- **Type**: `bug`, `enhancement`, `documentation`, `task`
- **Priority**: `critical`, `high`, `medium`, `low`
- **Status**: `in-progress`

Assign one type label and one priority label to every issue.

## Claiming an Issue

GitHub holds the assignee. Before starting work, check that the issue is
open and not assigned to someone else, then assign it to yourself:

```bash
gh issue view N --repo CassandraGargoyle/spec-kit-pm-dev --json state,assignees
gh issue edit N --repo CassandraGargoyle/spec-kit-pm-dev --add-assignee @me
```

## Pull Requests

```markdown
**Related Issues:** Fixes #N

**Description:** Brief description of changes

**Acceptance:** docs/testing/acceptance-NNN.md
```

See [ISSUE-DEVELOPMENT-METHODOLOGY.md](ISSUE-DEVELOPMENT-METHODOLOGY.md) for
the phased development, testing, and acceptance process.
