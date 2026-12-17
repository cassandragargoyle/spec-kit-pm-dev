# Contributing to spec-kit-pm-dev

Thank you for considering a contribution to spec-kit-pm-dev. This file is the entry
point; the workflow and language-specific guidelines live in
[docs/contributing/](docs/contributing/README.md). The instructions for AI agents are in
[AGENTS.md](AGENTS.md).

## Quick Start

1. **Pick or open an issue**: non-trivial changes need an issue first, so the scope is
   agreed before code is written. Where issues live and how they are numbered is
   described in [Issue Management](docs/contributing/ISSUE-MANAGEMENT.md) (mode
   `github`)

2. **Clone**

   ```bash
   git clone --recurse-submodules https://github.com/CassandraGargoyle/spec-kit-pm-dev.git
   cd spec-kit-pm-dev
   ```

3. **Set up the development environment**: prerequisites, Portunix (optional), uv and the
   git hooks

   ```bash
   make setup                 # or: uv run scripts/setup-env.py
   ```

4. **Create a branch** following the project convention:

   ```bash
   git checkout -b feature/<NNN>-<short-name>   # features and enhancements
   git checkout -b fix/<NNN>-<short-name>       # bug fixes
   ```

5. **Test**: run the tests and linters of the project before every commit (see
   [Testing Methodology](docs/contributing/TESTING_METHODOLOGY.md) and the code style
   guide of the language); `make help` lists the targets

6. **Commit and push** with Conventional-Commit-style messages and the issue number:
   `feat(<NNN>): ...`, `fix(<NNN>): ...`, `docs(<NNN>): ...`

7. **Merge**: a branch is merged into `main` only after the acceptance protocol
   (`docs/testing/acceptance-<NNN>.md`) shows PASS, see the
   [Issue Development Methodology](docs/contributing/ISSUE-DEVELOPMENT-METHODOLOGY.md)

## Ground Rules

- All code, comments, commit messages, and pull request descriptions are written in English
- Follow existing conventions; explore the codebase before introducing new patterns
- Write tests for new features and bug fixes
- No AI attribution in commits or pull requests (no `Co-Authored-By: Claude`); the
  `commit-msg` hook rejects it
- Keep [CHANGELOG.md](CHANGELOG.md) current: add an entry under `[Unreleased]` for every
  user-visible change
- Markdown files follow the [Markdown Style](docs/contributing/MARKDOWN-STYLE.md) and
  pass `make lint-md`

## Detailed Guidelines

- [Issue Management](docs/contributing/ISSUE-MANAGEMENT.md) and
  [Issue Development Methodology](docs/contributing/ISSUE-DEVELOPMENT-METHODOLOGY.md)
- [Git Workflow](docs/contributing/GIT-WORKFLOW.md) and
  [GitHub Workflow](docs/contributing/GITHUB-WORKFLOW.md)
- [Testing Methodology](docs/contributing/TESTING_METHODOLOGY.md)
- [Bug Reporting](docs/contributing/BUG-REPORTING.md)
- [Translation Workflow](docs/contributing/TRANSLATION-WORKFLOW.md)
- All documents: [docs/contributing/](docs/contributing/README.md)

## Security

For security-sensitive reports, do not open a public issue; contact the maintainers
privately (see [GOVERNANCE.md](GOVERNANCE.md)).

## License

By contributing to spec-kit-pm-dev you agree that your contributions will be licensed under the [MIT License](LICENSE).
