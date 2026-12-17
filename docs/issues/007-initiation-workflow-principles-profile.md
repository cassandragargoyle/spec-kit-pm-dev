# Issue #7: Add the principles and project profile steps to the initiation workflow

**Status**: Open
**Type**: Bug
**Priority**: medium
**Created**: 2026-12-18
**GitHub**: #7
**Related**: #1 (delivery gap), cassandragargoyle/portunix#272

## Summary

The kit has two descriptions of the initiation: the command specification `commands/init.md`
and the workflow `workflows/project-initiation.md`. Only the command asks for principles
(input 8) and a project profile (input 9). The workflow has no such steps, so the two
descriptions differ.

## Problem Description

- Issue #1 added the input "Project profile" only to `commands/init.md`. The principles step was
  already missing from the workflow before #1.
- `portunix specpm` installs its own embedded `/specpm.init`, which sends the agent to
  `workflows/project-initiation.md`, not to `commands/init.md`. A Portunix user is never offered
  principles or a project profile.
- The Charter template has the fields `principles` and `project_profile`, but the workflow does
  not say when they are filled.

## Acceptance Criteria

1. `workflows/project-initiation.md` has a step for the principles and a step for the project
   profile, consistent with inputs 8 and 9 of `commands/init.md` (the same rules, by link, not
   copied text).
2. The step for the project profile fills the Charter field `project_profile` and offers the
   principles the profile proposes; "none" is a valid answer.
3. The step for the principles creates the records in `<artifact_directory>/principles/<id>.md`,
   as in `commands/init.md`.
4. *Inputs* and *Outputs* of the workflow name the project profile and the principles.
5. The numbering of the later steps and all references to them (for example "step 5" in step 1)
   stay correct.
6. Portunix issue cassandragargoyle/portunix#272 is told when the workflow changes.

## Testing

- `uv run pytest` in `submodule/spec-kit-pm`
- `markdownlint-cli2` on the changed workflow
- Manual: an agent that follows only `workflows/project-initiation.md` for an AI project asks
  for the profile and proposes `ai-innovation`
