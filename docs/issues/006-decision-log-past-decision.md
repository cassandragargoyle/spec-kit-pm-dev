# Issue #6: Allow recording a past decision with unknown details in the decision log

**Status**: Open
**Type**: Enhancement
**Priority**: low
**Created**: 2026-12-17
**GitHub**: #6
**Related**: #1 (found in [acceptance-001.md](../testing/acceptance-001.md), N5)

## Summary

The decision log template of the kit (`submodule/spec-kit-pm/templates/decisions/decision-log.md`)
should allow recording a decision that was already made, when its decider or basis is not yet
known.

## Problem Description

- Rule 7 of the template says to add an entry when somebody refers to a decision; rule 3 forbids
  the agent to accept an entry without a named decider and a basis.
- In the acceptance test of #1, the Charter referred to decision `D-001` (gate *go*), but the
  agent could not record it and left it as a gap.
- Projects adopted retroactively ([Gradual adoption](../../submodule/spec-kit-pm/workflows/gradual-adoption.md))
  meet this case often.

## Acceptance Criteria

1. The template defines how a referenced past decision is recorded while its details are missing
   (for example a state or a marker of missing fields), without the agent inventing them.
2. Rules 3 and 7 do not contradict each other.
3. The PM agent knows how to complete such an entry when the details become known.

## Testing

- `markdownlint-cli2` on the changed files
- Manual test: a PM agent records a decision the Charter refers to, without a known decider
