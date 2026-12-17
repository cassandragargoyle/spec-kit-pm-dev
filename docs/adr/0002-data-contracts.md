# ADR-0002: Publish data contracts with the kit

- **Status**: Accepted
- **Date**: 2026-12-17
- **Deciders**: Kit maintainer

## Context

[ADR-0001](0001-allow-reference-scripts.md) makes the template normative and the script
replaceable. Prose alone does not fix field names and types, so the first script would
define the format in practice, and `portunix specpm` would have to copy it from code.

## Decision

Machine-readable artifacts of the kit have a **contract** in `contracts/`, written as JSON
Schema. The template owns meaning and rules, the contract owns structure, and scripts
implement both. Markdown artifacts without a machine reader need no contract.

## Alternatives considered

- **Schema embedded in the script.** Other tools could not use it without the script.
- **Schema next to each template.** Harder to find for tools, which need contracts only.

## Consequences

- Portunix, scripts, and adopters' own tools can share data files.
- Changing a format becomes a visible, versioned change.
- Reference scripts depend on a JSON Schema validator.
