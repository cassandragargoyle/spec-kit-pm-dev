# Issue #3: Define the risk analyst agent

**Status**: Open
**Type**: Enhancement
**Priority**: medium
**Created**: 2026-12-17
**GitHub**: #3
**Related**: #1 (found in [acceptance-001.md](../testing/acceptance-001.md), N2), #2

## Summary

Finish the instructions of the risk analyst agent in `submodule/spec-kit-pm/agents/risk-analyst.md`:
identification, classification and tracking of risks.

## Problem Description

- The file is marked `planned — content TBD`. Issue #1 added only the identification of risks
  with the techniques of the body of knowledge (for example Pre-mortem).
- Classification and tracking of risks are TBD, so the agent cannot keep `risks.md` current
  during the project.

## Acceptance Criteria

1. *Responsibilities*, *Inputs* and *Outputs* are complete, as the kit's `CLAUDE.md` requires for
   agent prompts.
2. The agent classifies and tracks risks in the risk register of #2.
3. The agent says when to repeat an identification (before a decision gate, after a large change
   of the plan) and uses the modules of the project profile.
4. The status line `planned` is removed.

## Testing

- `markdownlint-cli2` on the changed files
- Manual test: the agent identifies, rates and updates risks in a trial project with the profile
  `ai-innovation`
