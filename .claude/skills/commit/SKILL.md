---
name: commit
description: >-
  Create a git commit for the current changes — analyze the changes, stage the
  relevant files by name, draft a conventional commit message in the style of
  the repository, and commit. Never adds AI attribution. Triggers: "commit",
  "commit the changes", "/commit", "commitni", "udělej commit".
argument-hint: "[commit message override]"
user-invocable: true
---

# Commit

Create a git commit for the current changes.

**Argument:** $ARGUMENTS (optional commit message override)

## Rules

- NEVER add AI attribution to the commit message: no `Co-Authored-By: Claude`,
  no "Generated with Claude Code" or similar markers — not even in a proposed
  message
- Keep commit messages clean and professional, in English
- Do not stage files that contain secrets (`.env`, credentials, tokens,
  `.claude/settings.local.json`, `CLAUDE.local.md`)

## STEP 1: Analyze the changes

Run `git status`, `git diff --staged` and `git diff` to understand what
changed.

## STEP 2: Check the commit style

Run `git log --oneline -10` and follow the existing style of commit messages.

## STEP 3: Stage the relevant files

Add the changed and new files **by name** (avoid `git add -A` and
`git add .`).

## STEP 4: Draft the commit message

Follow the conventional commit style of the repository:

- Format: `type(scope): description`; the scope is the issue number when the
  change belongs to an issue (`feat(042): add export API`)
- Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`
- First line under 72 characters
- Add a body with the key changes when they are not obvious

If an argument was given, use it as the commit message instead of drafting
one.

## STEP 5: Commit

Create the commit with a HEREDOC, so that line breaks stay intact:

```bash
git commit -F - <<'MSG'
<type>(<scope>): <description>

- key change 1
MSG
```

## STEP 6: Verify

Run `git status` after the commit to confirm that it succeeded. Do not push
unless the user asks for it.
