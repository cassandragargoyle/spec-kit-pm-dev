---
name: create-issue
description: >-
  Create a new issue GitHub-first — the GitHub issue is created first (GitHub
  assigns the number), then the long-form write-up goes to
  `docs/issues/NNN-<slug>.md` and the GitHub body links to it. No list of
  issues in `docs/issues/README.md`. Triggers: "create issue", "new issue",
  "/create-issue", "založ issue", "vytvoř issue".
argument-hint: "[short issue description]"
user-invocable: true
---

# Create Issue (GitHub-first)

**Argument:** $ARGUMENTS

## Principle

Issue tracking mode: **`github`** — code and issues live on GitHub
(`CassandraGargoyle/spec-kit-pm-dev`).

**GitHub is the single source of truth for the issue list.** GitHub assigns the
number. The GitHub issue holds only the **basics** (title, short description,
link to the detail file). Details live in `docs/issues/NNN-<slug>.md`, where
`NNN` is the GitHub number zero-padded to three digits.

**No list of issues in `docs/issues/README.md`** and no mapping file.

Full methodology: `docs/contributing/ISSUE-MANAGEMENT.md`.

## STEP 1: Gather inputs

From the argument and the context (ask the user when something is missing):

- **Title** — short, descriptive, English, no number
- **Slug** — lowercase kebab-case for the file name, derived from the title
- **Type label**: `bug` | `enhancement` | `documentation` | `task`
- **Priority label**: `critical` | `high` | `medium` | `low`
- **Short description** (1–3 sentences) — goes into the GitHub body
- **Detailed content** — problem, acceptance criteria, testing — goes into the
  `.md` file

Check for duplicates first:

```bash
gh issue list --repo CassandraGargoyle/spec-kit-pm-dev --state all --search "<keywords>"
```

## STEP 2: Preflight — `gh`

```bash
gh --version && gh auth status
```

If `gh` is not logged in, stop and ask the user to run `gh auth login`.

## STEP 3: Create the GitHub issue (GitHub assigns the number)

Ask the user to confirm the title, labels and short description first — the
issue is visible on GitHub at once.

```bash
gh issue create --repo CassandraGargoyle/spec-kit-pm-dev \
  --title "<TITLE>" \
  --body "<SHORT DESCRIPTION>

Full details: docs/issues/<NNN>-<slug>.md" \
  --label "<type>,<priority>"
```

Take **`N`** from the printed URL (`.../issues/231` → `N=231`, `NNN=231`).
**Never invent a number** — issues and pull requests share one counter.

## STEP 4: Write the detail file

Create `docs/issues/<NNN>-<slug>.md`:

```markdown
# Issue #<N>: <Title>

**Status**: Open
**Type**: <Bug | Enhancement | Documentation | Task>
**Priority**: <priority>
**Created**: <YYYY-MM-DD>
**GitHub**: #<N>
**Related**: #<...>

## Summary

## Problem Description

## Acceptance Criteria

1. ...

## Testing
```

**Do not edit `docs/issues/README.md`.**

## STEP 5: Link the detail file from GitHub

```bash
gh issue edit <N> --repo CassandraGargoyle/spec-kit-pm-dev --body "<SHORT DESCRIPTION>

Full details: https://github.com/CassandraGargoyle/spec-kit-pm-dev/blob/main/docs/issues/<NNN>-<slug>.md"
```

The link works once the file reaches `main`.

## STEP 6: Commit (after user confirmation)

```text
docs(<NNN>): add issue file
```

NEVER add `Co-Authored-By: Claude` or "Generated with Claude Code" to the
commit message. Run `git push` as a separate command and check its result.

## STEP 7: Summary

```text
Issue #<N> created.

GitHub:  https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues/<N>
Detail:  docs/issues/<NNN>-<slug>.md
Labels:  <type>, <priority>

Next steps:
  /implement-issue <NNN>
  branch: feature/<NNN>-<slug>, commits: feat(<NNN>): …  (closes #<N>)
```
