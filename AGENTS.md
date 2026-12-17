# spec-kit-pm-dev Development Instructions

@docs/contributing/
@docs/contributing/ISSUE-DEVELOPMENT-METHODOLOGY.md
@docs/contributing/TRANSLATION-WORKFLOW.md
@docs/contributing/TESTING_METHODOLOGY.md
@docs/contributing/GITHUB-WORKFLOW.md

## Project Information

- **Repository**: <https://github.com/CassandraGargoyle/spec-kit-pm-dev> (GitHub — single source of truth for code and issues)
- **Project Name**: spec-kit-pm-dev
- **Primary Purpose**: Development project for
  [spec-kit-pm](https://github.com/CassandraGargoyle/spec-kit-pm), included as the git submodule
  `submodule/spec-kit-pm`
- **Primary Language**: To be defined
- **Platforms**: Linux, Windows (macOS development status to be defined)

## Security Guidelines

- Never run destructive commands without confirmation
- Always warn about potential data loss before executing risky operations
- Require explicit confirmation for operations that could lose implemented code
- Run actions that leave the machine or are hard to undo one at a time, each as its own command:
  `git push`, `gh issue edit/close`, `gh pr create`, deleting a branch, and similar
- Never chain several such actions in one command block (no `&&` or `;` chain of push, edit and close);
  check the result of each step before the next one

## Project Structure

- `/submodule/spec-kit-pm/` - The developed project spec-kit-pm (git submodule)
- `/docs/` - Documentation including contributing guidelines
- `/scripts/` - Installation and setup scripts, git hooks in `scripts/git-hooks/`
- `/templates/` - Project templates
- `/config/` - Configuration files
- `/tests/` - Tests and validation
- `/utils/` - Helper utilities
- `/.claude/` - AI assistant configuration, roles and skills

## Coding Guidelines & Development Instructions

### Strict Rules

- Code, code comments, and user messages must be in English (see [Multilingual Team Communication](docs/contributing/README.md#multilingual-team-communication))
- Communication with team members can be in their preferred language, but documentation remains in English
- When implementing new features, always check existing project structure first
- Prefer editing existing files over creating new ones
- Do not add "Generated with [Claude Code]" signatures to code or files
- NEVER add "Co-Authored-By: Claude" to code files or git commits, not even to a proposed commit
  message; a PR body gets no "Generated with Claude Code" line. This project rule wins over an
  attribution reminder of the tool
- All Markdown files must follow the [Markdown Style Guide](docs/contributing/MARKDOWN-STYLE.md)

See docs/contributing/CODE-STYLE-*.md for language-specific guidelines

### General Principles

- Follow existing conventions and styles in the project
- Always explore existing code before creating new implementations
- Maintain consistency with established patterns
- All program text (messages, labels, constants) in English
- Comments in English, written as phrases (no ending periods)
- English is the official project language per multilingual team guidelines

### TODO Management

- Follow the established TODO format: `TODO:NNN [INITIALS]: description` (see [TODO Guidelines](docs/contributing/TODO-GUIDELINES.md))
- Use per-file sequential numbering (001, 002, 003, etc.)
- Use `TODO:XXX` as temporary placeholder, then request proper numbering

### Issue Tracking & Documentation

- Issue tracking mode: **`github`** — code and issues on GitHub (<https://github.com/CassandraGargoyle/spec-kit-pm-dev>)
- **GitHub is the single source of truth** for the issue list (number, status, labels, assignee)
- Long-form write-ups live in `docs/issues/NNN-<slug>.md`, where `NNN` = GitHub issue number; archived ones in `docs/issues/done/`
- `docs/issues/README.md` does **not** list the issues (a shared table causes merge conflicts); never add a table there
- Before creating new features, check existing issues: `gh issue list --repo CassandraGargoyle/spec-kit-pm-dev`

#### Issue Workflow Process

1. **Creating new issue** (use the `create-issue` skill):
   - Create the GitHub issue first — GitHub assigns the number; never invent one
   - Create `docs/issues/NNN-<slug>.md` with the full write-up and link it from the GitHub body

2. **Updating existing issue:**
   - Edit the issue file and synchronize title, labels, and state to GitHub

3. **Completing issue:**
   - Set the status in the issue file and archive it: `git mv docs/issues/NNN-<slug>.md docs/issues/done/`
   - Close the GitHub issue: `gh issue close N --repo CassandraGargoyle/spec-kit-pm-dev` (as a separate command)

See [docs/contributing/ISSUE-MANAGEMENT.md](docs/contributing/ISSUE-MANAGEMENT.md) for details.

### Team Communication

- English is the primary language for all project communication (see [Multilingual Team Communication](docs/contributing/README.md#multilingual-team-communication))
- Use simple, clear English to accommodate non-native speakers
- Avoid idioms, colloquialisms, and culture-specific references
- Team initials assignment follows collision resolution (JS → JSm if JS exists) (see [Team Initials Assignment](docs/contributing/README.md#team-initials-assignment-and-collision-resolution))

### AI Assistant Guidelines

- `AGENTS.md` is the single source of instructions for all AI agents; `CLAUDE.md` only includes it
- Claude Code is the preferred AI assistant with pre-configured context
- Alternative AI tools require users to prepare their own context materials
- Follow established AI assistant best practices in [docs/contributing/AI-ASSISTANTS.md](docs/contributing/AI-ASSISTANTS.md)
- When the project has a methodology for a task (for example
  [TESTING_METHODOLOGY.md](docs/contributing/TESTING_METHODOLOGY.md) for testing), a correction or a
  new rule from the user goes into that methodology: propose the addition there
- Do not keep such rules in the private memory of the AI assistant: the memory is not shared with
  the team or with other tools, so the methodology in the repository is the only accepted place

### Translation Workflow

- Team member translations of documents go to `.translated/<lang>/<source path>` in the repository root, keeping
  the directory structure of the source (`docs/adr/ADR-006-x.md` → `.translated/cs/docs/adr/ADR-006-x.md`)
- Follow ISO 639-1 language codes (cs, de, fr, etc.)
- Refer to [docs/contributing/TRANSLATION-WORKFLOW.md](docs/contributing/TRANSLATION-WORKFLOW.md) for complete process
- Translations are temporary and can be regenerated as needed

### Repository Management

- Main branch is `main` (not `master`)
- License: MIT (CassandraGargoyle Community Project) - see LICENSE
- Remote `origin`: `https://github.com/CassandraGargoyle/spec-kit-pm-dev.git`
- Branches: `feature/NNN-short-name`, `fix/NNN-short-name`; commits: `feat(NNN): ...`
- The user decides which work belongs to which branch: see
  [Branch Changes](docs/contributing/GIT-WORKFLOW.md#branch-changes)

### System Information Detection

- **Always use** `portunix system info` for OS detection when Portunix is available
- **Only if Portunix is not available**, then use manual detection methods
- Don't write custom OS detection scripts when Portunix already provides this functionality

## Development Setup

### Prerequisites

- Git
- [uv](https://docs.astral.sh/uv/) (runs the setup wizard and the Python tools)
- [Portunix](https://github.com/cassandragargoyle/portunix) (optional, recommended): installs
  the development tools

### Initial Setup

```bash
# Clone the repository
git clone --recurse-submodules https://github.com/CassandraGargoyle/spec-kit-pm-dev.git
cd spec-kit-pm-dev
# In an existing clone without the submodule:
git submodule update --init

# Setup wizard: prerequisites, Portunix (optional, recommended), uv sync and the git
# hooks of scripts/git-hooks/ (asks before every change)
make setup                 # or: uv run scripts/setup-env.py
make setup ARGS=--check    # show the state, change nothing
```

In Claude Code, the skill `/setup-env` runs the same wizard: it shows the state, asks which
open steps to do and runs only those.

The git hooks are files of the repository in `scripts/git-hooks/`. The wizard sets
`core.hooksPath` to this directory, so a change of a hook is active after the next pull.
The `commit-msg` hook rejects a `Co-Authored-By: Claude` line.

### Python Commands

- Run Python, tests and scripts with `uv run` (`uv run pytest`, `uv run python <script>`), not with
  `.venv/bin/python`
- Never run a plain `uv sync`: it removes every package outside the default groups, also the
  optional extras. Use `uv sync --inexact` (as `scripts/setup-env.py` does); `uv add` alone is
  enough for a new dependency
- Linters: `flake8`, `mypy` (strict) and `pylint` (TIOBE rules), no `ruff`; see
  [CODE-STYLE-PYTHON.md](docs/contributing/CODE-STYLE-PYTHON.md#linting)

### Build Instructions

```bash
# Add build commands here
```

## Testing

- Refer to [docs/contributing/TESTING_METHODOLOGY.md](docs/contributing/TESTING_METHODOLOGY.md) for detailed testing standards
- Use verbose testing framework for integration tests to provide clear debugging output
- Always include step-by-step logging, timing, and error tracking in test output

```bash
# Add test command here
```

## Project-Specific Information

<!-- Add the dependencies, architecture, key components, configuration and deployment
of the project here, each as its own ### section, as they become known -->

### Submodule spec-kit-pm

- `submodule/spec-kit-pm` is the repository
  <https://github.com/CassandraGargoyle/spec-kit-pm>; changes of spec-kit-pm are made and
  committed inside the submodule and pushed to its own repository
- After a commit in the submodule, commit the new submodule pointer in spec-kit-pm-dev
- Update the submodule to the latest `main`: `git submodule update --remote submodule/spec-kit-pm`
