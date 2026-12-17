# Issue #5: Check required Charter sections and principle preconditions in the PM agent preflight

**Status**: Open
**Type**: Enhancement
**Priority**: medium
**Created**: 2026-12-17
**GitHub**: #5
**Related**: #1 (found in [acceptance-001.md](../testing/acceptance-001.md), N4)

## Summary

The preflight of the PM agent in `submodule/spec-kit-pm/agents/pm.md` checks only `status`,
`project_manager` and `authoring_party`. It should also check what the Charter template and the
named principles require before the Charter is active.

## Problem Description

- The Charter template requires the section *Principles* when the field `principles` is used
  (and *Project profile* when `project_profile` is used). In the acceptance test of #1, an active
  Charter without the section *Principles* passed the preflight.
- The principle `ai-dominant` requires its checks 1–3 (for example a stop threshold, a baseline,
  a legal classification) before the Charter is active. The preflight does not ask for them.

## Acceptance Criteria

1. The preflight lists the Charter sections required by the fields used, and reports a missing one.
2. The preflight runs the checks a named principle requires "before the Charter is active", or
   the principles say clearly where these checks happen.
3. The decision whether a failed check refuses the artifact or only warns is written in
   `agents/pm.md`.
4. `workflows/project-initiation.md` and `commands/init.md` stay consistent with the preflight.

## Testing

- `markdownlint-cli2` on the changed files
- Manual test: a PM agent with an active Charter that lacks the section *Principles* reports it
