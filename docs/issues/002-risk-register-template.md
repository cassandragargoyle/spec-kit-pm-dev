# Issue #2: Add a risk register template

**Status**: Open
**Type**: Enhancement
**Priority**: high
**Created**: 2026-12-17
**GitHub**: #2
**Related**: #1 (found in [acceptance-001.md](../testing/acceptance-001.md), N1)

## Summary

Add a template of the risk register (`risks.md`) to the kit in `submodule/spec-kit-pm`, with a
scale of likelihood and impact, the columns of a risk, and a format of the risk identifier.

## Problem Description

- `templates/risks/` holds only `.gitkeep`; `README.md` of the kit lists "Risk register" as a
  template.
- The PM agent produces `risks.md` (`agents/pm.md`, *Outputs*), and the Pre-mortem module rates
  reasons "on the scale of the project's risk register" (`body-of-knowledge/techniques/pre-mortem`).
- In the acceptance test of #1, a PM agent had to invent its own scale (1–5), columns and
  identifiers (`R-NNN`). Every project would do it differently.

## Acceptance Criteria

1. `templates/risks/risk-register.md` defines the scale of likelihood and impact, the columns
   (identifier, description, owner, response, warning sign, state, source) and the identifier
   format, following the style of the other templates.
2. The template says how a technique of the body of knowledge (for example Pre-mortem) adds
   risks, with a reference to its record.
3. `agents/pm.md` and the Pre-mortem instructions link to the template.
4. When the register gets a machine-readable form, it has a contract in `contracts/`.
5. `README.md` and `README.cs.md` of the kit link to the template; markdownlint passes.

## Testing

- `uv run pytest` in `submodule/spec-kit-pm`
- `markdownlint-cli2` on the changed files
- Manual test: a PM agent fills `risks.md` from the template after a pre-mortem

## Note: Fields Used by Portunix

Found on 2026-12-18 during the analysis for cassandragargoyle/portunix#272.

The embedded Portunix command `/specpm.risks` already writes `risks.md` with the fields id,
title, owner, likelihood, impact, mitigation and residual (see #4). The template should cover
these fields, or #4 must change the Portunix command to the columns of the template.
