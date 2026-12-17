# ADR-0003: Ship a Python CLI with the kit

- **Status**: Accepted
- **Date**: 2026-12-17
- **Deciders**: Kit maintainer
- **Amends**: [ADR-0001](0001-allow-reference-scripts.md), point 2

## Context

`commands/README.md` specifies an installer that unpacks the kit and generates the commands of
an AI agent. `portunix specpm` provides it, but only to those who have Portunix, and so far only
for Claude Code. Everyone else copies files and writes adapters by hand. [github/spec-kit](https://github.com/github/spec-kit),
whose model the kit follows, solves this with a Python CLI in its own repository.

## Decision

1. The kit contains a Python CLI, `specpm`, in `src/specify_cli/`, built on Typer and laid out
   like spec-kit's `specify`.
2. It is the **reference implementation** of the commands the kit specifies: `init`, `check`,
   and `version`. Portunix users keep using `portunix specpm`, which has the same main options
   (`init`, `check`, `version`, `--integration`, `--here`, `--force`).
3. It installs and checks the kit. Work with project artifacts stays with the AI agents and
   the reference scripts; the CLI never drafts a Charter.
4. It never changes a kit kept as a git checkout or submodule, and never overwrites other
   files without `--force`.
5. The package directory keeps the name `specify_cli` for easy comparison with spec-kit.

## Consequences

- The kit can be installed and tried without Portunix.
- Two installers exist; the specification in `commands/` decides between them. As of this
  decision they differ, and the differences should be removed:

  | | `specpm` | `portunix specpm` 2.8.1 |
  | --- | -------- | ----------------------- |
  | Kit directory | `.pm-spec/` | `.specpm/` |
  | Claude Code adapter | Skill `/specpm-<cmd>` | Slash command `/specpm.<cmd>` |
  | Commands generated | Those specified in `commands/` | Eight built-in ones |
  | Existing command files | Kept without `--force` | Replaced |
  | Charter | Drafted by the agent | Empty draft created by `init` |

- `specpm` and spec-kit's `specify` share the module name, so they must not be installed into
  one Python environment. `uv tool install` and `uvx` keep them apart.
