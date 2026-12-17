# Git Workflow for spec-kit-pm-dev

## Overview

This document describes the Git workflow and branching strategy for spec-kit-pm-dev.

## Branch Structure

### Main Branch

- `main` - Production-ready code; changes reach it only through a merge of a
  tested branch (see [ISSUE-DEVELOPMENT-METHODOLOGY.md](ISSUE-DEVELOPMENT-METHODOLOGY.md))

### Supporting Branches

- `feature/<NNN>-<short-name>` - New features and enhancements (`<NNN>` = issue number)
- `fix/<NNN>-<short-name>` - Bug fixes
- `hotfix/<short-name>` - Critical fixes of a release
- `release/<version>` - Release preparation

Branch names use lowercase letters and hyphens only.

## Workflow Process

### 1. Feature Development

```bash
# Start new feature
git checkout main
git pull origin main
git checkout -b feature/<NNN>-user-authentication

# Work on feature
git add <files>
git commit -m "feat(<NNN>): add login functionality"
git push -u origin feature/<NNN>-user-authentication
```

Merge into `main` only after the acceptance protocol shows PASS, directly or
through a pull request.

### 2. Release Process

```bash
# Create release branch
git checkout main
git checkout -b release/v1.2.0

# Prepare release (version, changelog), then build and test
git commit -m "chore: prepare release v1.2.0"

# Merge to main and tag
git checkout main
git merge release/v1.2.0
git tag -a v1.2.0 -m "Release version 1.2.0"
```

### 3. Hotfix Process

```bash
# Create hotfix from main
git checkout main
git checkout -b hotfix/critical-security-fix

# Apply fix
git commit -m "fix: resolve security vulnerability"

# Merge to main
git checkout main
git merge hotfix/critical-security-fix
```

### 4. Actions That Leave the Machine

Run `git push`, deleting a branch (`git push origin --delete <branch>`,
`git branch -D <branch>`), `gh pr create` and similar actions one at a time,
each as its own command. Never chain them with `&&` or `;`, and check the result
of each step before the next one.

## Branch Changes

The user decides what belongs together and on which branch the work is done.

- Stay on the current branch; ask before any branch change, also a short one with a return
  to the same branch. Announcing the change is not enough
- This holds also when the next request looks like separate work and the change seems cheap
- A short request such as "commit" or "push" covers only the current branch; a commit or push
  to another branch needs the user to name that branch, or a direct question and a yes
- Test worktrees outside the repository (see
  [TESTING_METHODOLOGY.md](TESTING_METHODOLOGY.md#test-environments-and-disk-space)) do not
  change the working tree and need no approval

## Commit Guidelines

### Message Format

```text
<type>(<scope>): <description>

<body>

<footer>
```

- `<scope>` is the issue number when the commit belongs to an issue: `feat(<NNN>): ...`
- No AI attribution: no `Co-Authored-By:` line of an AI assistant and no "Generated
  with ..." line, also not in a proposed commit message or in a PR body

### Types

- `feat` - New feature
- `fix` - Bug fix
- `docs` - Documentation changes
- `style` - Code formatting
- `refactor` - Code restructuring
- `test` - Adding tests
- `chore` - Maintenance tasks

### Examples

```bash
git commit -m "feat(042): add OAuth2 integration"
git commit -m "fix(057): handle null values in user data"
git commit -m "docs: update API documentation"
```

## Pull Request Process

### Requirements

- [ ] Feature branch is up to date with target branch
- [ ] All tests pass
- [ ] Code follows style guidelines
- [ ] Documentation is updated
- [ ] Changes are reviewed by at least one team member
- [ ] Acceptance protocol `docs/testing/acceptance-<NNN>.md` shows PASS

### Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Acceptance protocol: docs/testing/acceptance-<NNN>.md
- [ ] Unit tests added/updated
- [ ] Integration tests pass
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
```

## Git Configuration

### User Setup

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Aliases

```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.unstage 'reset HEAD --'
git config --global alias.last 'log -1 HEAD'
```

### Hooks

The git hooks of the project are files of the repository in `scripts/git-hooks/`.
The setup wizard sets `core.hooksPath` to this directory, so a changed hook is active
after the next pull:

```bash
git config core.hooksPath scripts/git-hooks
```

The `commit-msg` hook rejects a `Co-Authored-By: Claude` line.

## Best Practices

### Do

- Write clear commit messages
- Keep commits atomic and focused
- Rebase feature branches before merging
- Use meaningful branch names
- Review your own changes before requesting review

### Don't

- Commit directly to main
- Push broken code
- Mix multiple features in one branch
- Use generic commit messages
- Force push to shared branches
- Switch to another branch without asking the user (see [Branch Changes](#branch-changes))

## Troubleshooting

### Common Issues

```bash
# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes - the changes are lost, ask first)
git reset --hard HEAD~1

# Fix commit message
git commit --amend -m "New message"

# Merge conflicts
git status
# Edit conflicted files
git add <files>
git commit
```

---

*Follow this workflow to maintain clean Git history and efficient collaboration.*
