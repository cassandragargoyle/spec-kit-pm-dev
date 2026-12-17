# ADR-0001: Allow reference scripts in the kit

- **Status**: Accepted
- **Date**: 2026-12-17
- **Deciders**: Kit maintainer
- **Amended by**: [ADR-0003](0003-python-cli.md), point 2

## Context

The kit was described as Markdown only, with every executable part living in Portunix as
`portunix specpm`. That described the initial state; no decision record backed it.

Some rules are hard to keep by hand. A register that issues permanent codes, for example,
needs something to assign the next number and to find references to unknown codes. The
`portunix specpm` subcommand installs the kit and does not cover such rules, so they have no tooling.

## Decision

The kit MAY contain scripts, but only as **reference tools for its templates**:

1. **The template is normative, the script is not.** Every methodology MUST be usable without
   its script. Where the two disagree, the template or its schema wins.
2. **`portunix specpm` remains the only CLI of the kit.** A script does one job on one
   artifact type. Portunix may adopt or call it.
3. **Nothing organisation-specific.** Directories, code prefixes and display language come
   from configuration or a profile.
4. **Python run through `uv`**, with minimal dependencies, working on Linux and Windows.
5. **Every script has automated tests.**

The operative rules are kept in `CLAUDE.md`, section *Scripts*.

## Alternatives considered

- **Keep the kit Markdown only.** Simplest to maintain, but leaves rules unenforced until
  `portunix specpm` covers them.
- **Put all tooling in Portunix.** One distribution channel, but every experiment with a
  template would wait for a Portunix change and release.
- **Allow scripts without limits.** Would create a second CLI next to `portunix specpm`.

## Consequences

- Rules can be checked by a tool as soon as their template exists.
- The kit takes on tests and compatibility for adopters, not just documentation.
- Adopters that vendor the kit as a submodule receive a script fix by updating the submodule.
- Organisation-specific scripts must be generalised before they can move into the kit.
