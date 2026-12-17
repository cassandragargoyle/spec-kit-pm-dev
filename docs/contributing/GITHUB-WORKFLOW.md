# GitHub Workflow for spec-kit-pm-dev

## Overview

spec-kit-pm-dev uses the repository hosting and issue tracking mode **`github`**.
The mode decides where the code lives, where the issue list lives and whether GitHub is used at all:

| Mode | Code (`origin`) | Issue list | GitHub publish scripts |
| ---- | --------------- | ---------- | ---------------------- |
| `github` | GitHub | GitHub | no |
| `gitea` | Gitea | local files only | no |
| `hybrid` | Gitea, published to GitHub | GitHub | yes (`scripts/github-*.sh`) |

The sections [Daily Workflow](#daily-workflow) and
[What Must Not Be Committed](#what-must-not-be-committed) hold for every mode.
Of the mode sections, only the section of mode `github` applies to this project.
Issue handling is described in [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md).

## Daily Workflow

1. Create the issue as described in [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md)
   (or with the `/create-issue` skill)
2. Work on `feature/<NNN>-<short-name>` or `fix/<NNN>-<short-name>`
   (see [GIT-WORKFLOW.md](GIT-WORKFLOW.md))
3. Commit with `feat(<NNN>): ...` or `fix(<NNN>): ...`, without AI attribution
4. Push the branch: `git push -u origin feature/<NNN>-<short-name>`
5. Testing and acceptance follow
   [ISSUE-DEVELOPMENT-METHODOLOGY.md](ISSUE-DEVELOPMENT-METHODOLOGY.md)
6. Merge into `main` only after the acceptance protocol shows PASS, directly or
   through a pull request

Run `git push`, `gh pr create`, `gh issue close` and deleting a branch one at a time,
each as its own command, and check the result before the next step. Never chain them
with `&&` or `;`.

## What Must Not Be Committed

Also a private repository must not hold secrets in its git history.
`.gitignore` excludes them; check `git status` before each commit.

- Environment files (`.env*`), keys and certificates (`*.key`, `*.pem`, `*.p12`)
- Personal configuration: `CLAUDE.local.md`, `.mcp.json`, `.claude/settings.local.json`
- Runtime data and real customer data; use synthetic examples instead

## Mode `github`

GitHub is the single home of the project: code, issue write-ups and the issue list.
There is no internal server and there are no sync or publish scripts.

```text
origin  -> https://github.com/CassandraGargoyle/spec-kit-pm-dev (code + issues)
```

A pull request is created with:

```bash
gh pr create --repo CassandraGargoyle/spec-kit-pm-dev --base main
```

## Mode `gitea`

The code lives on Gitea and the issues are local files. GitHub is not used.

```text
origin  -> git@gitea:CassandraGargoyle/spec-kit-pm-dev (code; issues are files in docs/issues/)
```

When the project is published on GitHub later, the mode changes to `hybrid` or `github`.
This is a separate decision, and the generator does not do the migration.

## Mode `hybrid`

Local development runs on Gitea (`origin`), and the issue list is on GitHub. The code is
published to GitHub with sync scripts, so the public repository gets a clean history while
Gitea keeps the full development history.

The publish scripts `scripts/github-*.sh` exist only in a project generated in mode `hybrid`.

### Git Remote Structure

```text
origin  -> git@gitea:CassandraGargoyle/spec-kit-pm-dev (development)
github  -> https://github.com/CassandraGargoyle/spec-kit-pm-dev (publishing + issues)
```

### One-time Setup

```bash
# Add the GitHub remote and check the Gitea remote
./scripts/github-setup.sh
```

### Sync and Publish to GitHub

```bash
# When ready to publish
./scripts/github-sync-publish.sh
```

The script guides you through these steps:

1. **GitHub Sync** - downloads the current state from GitHub into a separate directory
2. **Change Analysis** - analyzes the local changes
3. **Branch Creation** - creates a branch with a good name
4. **File Sync** - copies the files from the local repository, without the private files
5. **Commit Message** - creates a descriptive commit
6. **Publishing** - pushes the branch to GitHub (a feature branch, not `main`)
7. **Cleanup** - optional removal of the sync directory

For a quick publish as one squashed commit, pushed directly to `main` on GitHub:

```bash
./scripts/github-quick-publish.sh
```

### Files Removed Before Publishing

The list is the `PRIVATE_FILES` section of `scripts/github-sync-publish.sh` and
`scripts/github-quick-publish.sh`. By default it contains:

- AI assistant and private files: `AGENTS.md`, `CLAUDE.md`, `CLAUDE.local.md`, `.claude/`,
  `GEMINI.md`, `NOTES.md`, `TODO.md`, `docs/notes/`, `.translated/`, `.venv/`
- `bin/`, `*.exe`
- `docs/private/`, `config/dev/`, `config/internal/`
- Build and packaging scripts (`scripts/build-*`, `scripts/package-*`, `scripts/cleanup-*`)
- Test fixtures with private data (`test/fixtures/private/`)
- Environment files (`.env*`), secrets, keys and certificates (`*.key`, `*.pem`)

Review this list before the first publish and keep it the same in both scripts.

### Best Practices

- **Development**: Commit frequently to Gitea; WIP commits are fine there
- **Release**: Use the scripts for clean GitHub commits
- **Security**: Review the private files list; the scripts remove only what is in the list
- **History**: GitHub gets a clean history, Gitea keeps everything
- **Testing**: Test the publishing workflow with a small, non-critical change first

### Troubleshooting

#### GitHub Remote Does Not Exist

```bash
git remote add github https://github.com/CassandraGargoyle/spec-kit-pm-dev
```

#### Push Conflicts

The quick publish script uses `--force-with-lease`. If someone committed to GitHub in the
meantime, the script stops.

#### Incorrect Private Files

Edit the `PRIVATE_FILES` section of both publish scripts.

#### Setup Script Fails

- Verify you have access to both the Gitea and the GitHub repository
- Check that the GitHub repository exists and you have push permissions
- Ensure Git credentials are configured

### Checklist for a New Project

- [ ] Run the initial setup: `./scripts/github-setup.sh`
- [ ] Verify that both remotes are configured
- [ ] Review and customize the private files list
- [ ] Test the publishing workflow with a small change
- [ ] Document any project-specific publishing requirements
