# Issue #4: Add the /specpm.risks command or remove its references

**Status**: Open
**Type**: Bug
**Priority**: medium
**Created**: 2026-12-17
**GitHub**: #4
**Related**: #1 (found in [acceptance-001.md](../testing/acceptance-001.md), N3), #3, cassandragargoyle/portunix#272

## Summary

`README.md` and `commands/README.md` of the kit in `submodule/spec-kit-pm` mention the command
`/specpm.risks`, but `commands/` contains only `init.md`. Either add the command specification or
remove the references.

## Problem Description

- A reader, or an agent, follows the documentation and looks for a command that does not exist.
- An agent adapter is generated only for a specification in `commands/`, so `specpm init` installs
  no `risks` command.

## Acceptance Criteria

1. Decided and recorded in this file: add `commands/risks.md` or remove the references.
2. When added: the specification has an `## Intent` section, so `specpm init` generates its
   adapters, and it uses the risk analyst agent (#3) and the risk register (#2).
3. When removed: no file of the kit mentions `/specpm.risks`.
4. `portunix specpm` is considered: a follow-up issue in the Portunix repository when the
   specification changes.

## Testing

- `uv run pytest` in `submodule/spec-kit-pm` (adapter generation in `tests/test_cli.py`)
- `grep -rn "specpm.risks"` over the kit gives only valid references

## Note: Portunix Already Has the Command

Found on 2026-12-18 during the analysis for cassandragargoyle/portunix#272.

`portunix specpm` installs its own embedded `/specpm.risks`
(`src/helpers/ptx-specpm/internal/integration/assets/claude/specpm.risks.md` in Portunix). It
uses the risk analyst agent (`.specpm/agents/risk-analyst.md`), checks the preflight of
`agents/pm.md`, and writes `specs/project/<project-id>/risks.md` with the fields id, title,
owner, likelihood, impact, mitigation and residual.

So the references of the kit are not dead for Portunix users; the kit only lacks the
specification. This favours adding `commands/risks.md` (criterion 2) over removing the
references; the specification should start from the Portunix command and then be the source
for both implementations.
