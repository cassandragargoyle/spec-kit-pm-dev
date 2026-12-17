# ADR-0004: Support classically managed projects and gradual adoption

- **Status**: Accepted
- **Date**: 2026-12-17
- **Deciders**: Kit maintainer

## Context

The kit assumed a new project: no Charter, no planning artifact. Most projects an adopter has
are already running on a charter or contract, a task board, and meeting minutes. The Initiation
gate refuses them, and the kit offered nothing for minutes or tasks. Adoption meant switching
the method in the middle of a delivery, which no Project Manager can justify.

## Decision

1. Established practices are supported as they are, with templates for minutes and a convention
   for the task board.
2. A project moves through four stages, `anchored`, `traceable`, `spec-led`, and `spec-driven`,
   described in [`workflows/gradual-adoption.md`](../../submodule/spec-kit-pm/workflows/gradual-adoption.md). The stage
   decides whether the board or the specification leads.
3. The stage is an optional Charter field. Without it the project is `spec-driven`, so existing
   Charters keep their meaning.
4. The Initiation gate stays for every stage. A running project passes it with a Charter written
   retroactively; existing plans and boards are not planning artifacts produced by the kit.

## Alternatives considered

- **Only new projects.** Simple, but the kit would stay unused for years.
- **Skip the gate for running projects.** Faster entry, but loses the one thing every later
  stage depends on: a known mandate and one accountable person.
- **Migrate at once.** Two changes at the same time, of the method and of the data, in a live project.

## Consequences

- The kit is useful from the first day without changing the team's tools.
- Agents must read the stage before they generate or change anything.
- Spec-driven management remains the direction, not a condition.
