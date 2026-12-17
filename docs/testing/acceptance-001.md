# Acceptance Protocol - Issue #1

**Issue**: Composable PM body of knowledge and project profiles in spec-kit-pm
**Branch**: feature/001-pm-body-of-knowledge (spec-kit-pm @ c473fa6 in round 1, @ 7f49950 in round 2; spec-kit-pm-dev @ e1434a2)
**Tester**: Claude Code in the Tester role, session of Zdenek
**Date**: 2026-12-17
**Testing OS**: Linux, Ubuntu 26.04, amd64, physical host (`portunix system info`)
**Test runs**: 6 jobs in parallel (`001-full`, `001-main`, `001-faults`, `001-catalogue`,
`001-wheel`, `001-lint`), then `001-sources` and `001-agent`; logs in `.test-runs/20261217-*-001-*.log`.
Each pytest run is sequential (1 worker): the project has no `pytest-xdist` and the suite runs in
under 1 s. The comparison with `main` ran from a separate git worktree. Helper scripts:
[acceptance-001/](acceptance-001/).

## Test Summary

- Total test scenarios: 319 (215 pytest, 20 fault injections, 66 catalogue items, 8 wheel and
  install checks, 6 source checks, 4 agent checks) and markdownlint of 53 files
- Passed: 317
- Failed: 2 (`001-sources`: Stage-Gate trademark, IPMA ICB4 access)
- Skipped: 0

| Job | Result | What it checks |
| --- | ------ | -------------- |
| `001-full` | 215 passed | Full suite of spec-kit-pm on the branch |
| `001-main` | 45 passed | Suite on `main` (601c631); all 45 tests also pass on the branch |
| `001-faults` | 20 / 20 detected | Each injected fault makes the suite fail (unknown module in a profile, wrong type key, wrong type directory, missing or extra `instructions.md`, missing section, README row missing or different, invalid licence kind, unknown `compatibleWith`, gate after unknown phase, phase module outside the profile, duplicate alias or id, missing `kitReferences` file, extra profile file, empty directory, project profile in `profiles/`, kit item missing in the wheel, unknown principle) |
| `001-catalogue` | 66 / 66 | Every item of the *Source Material* of the issue has a module of the right type, and the right `approachGroups` for the overview by approach |
| `001-wheel` | 8 / 8 | Built wheel holds all 53 manifests, the instructions, the profile and the three contracts; `specpm init` from the wheel in a clean venv installs them and keeps `profiles/` |
| `001-lint` | 0 issues | markdownlint of the 23 changed files of spec-kit-pm and the issue files |
| `001-sources` | 4 passed, 2 failed | Licence and trademark data of the manifests against the web |
| `001-agent` | 4 / 4 | Manual test: an independent PM agent in a trial project with `project_profile: ai-innovation` |

The first run of `001-catalogue` checked 64 items: its filter of table headers also dropped two
rows (a defect of the helper script, not of the kit). Fixed and run again: 66 / 66
(`20261217-214514-001-catalogue.log`).

## Test Results

### Functional Tests

- [x] Feature works as specified
- [x] Acceptance criteria met — criterion 5 only after the fixes of round 2, see [Round 2](#round-2)
- [x] Edge cases handled (20 injected faults detected)

Acceptance criteria of the issue:

1. Body of knowledge with a manifest for every item and the full Pre-mortem module: met
   (`001-catalogue`, `001-full`)
2. Profile `ai-innovation` composes modules by `id` without copying: met
3. JSON Schemas in `contracts/` and tests that validate the manifests: met
4. A test detects a profile with an unknown module: met (`test_profile_with_unknown_module_is_detected`, F01)
5. No copied text; licensed modules name the source, the licence and how to obtain it: not
   met in round 1 — no copied text was found, but two licence statements were wrong (B1, B2) and
   the licence rule contradicted the modules (B3); met in round 2
6. `specpm init` installs `body-of-knowledge/`: met (`test_cli.py`, `001-wheel`)
7. README, CLAUDE.md and README.cs.md describe the feature; markdownlint passes: met
8. Open questions decided and written in the issue file: met (section *Decisions*)

Manual test (`001-agent`): asked only to "identify the risks of the next stage before the
go-to-build gate", the agent read the Charter, found the profile, took Pre-mortem as the risk
technique of the current lifecycle phase by the order of *Finding a module*, and prepared the
session from the module's template. It reproduced no text of a licensed source and changed
nothing in the kit.

### Regression Tests

- [x] Existing functionality unaffected (45 / 45 tests of `main` pass on the branch)
- [ ] Cross-platform compatibility verified — Windows not tested; the change adds data files and
  Python tests without platform code

## Findings

All findings B1–B3 and R1–R4 were fixed in spec-kit-pm commit 7f49950 and checked in
[Round 2](#round-2). The text below is the record of round 1.

### Blocking — Defects of This Branch

- **B1 Stage-Gate trademark owner is wrong.** `frameworks/stage-gate/manifest.json` and its
  `instructions.md` name "Stage-Gate International". The official trademark notice
  (<https://www.stage-gate.com/trademark-notice/>) names Stage-Gate Inc. and asks for the text
  "Stage-Gate® is a registered trademark of Stage-Gate Inc.".
- **B2 IPMA ICB4 access is not confirmed.** `standards/ipma-icb4/manifest.json` says
  `free-access` and "download from the IPMA website". A free download of the full English text
  was not confirmed; the volumes are sold by Van Haren Publishing. State the access as unconfirmed
  or `paid`, with both routes.
- **B3 The licence rule contradicts the modules.** `body-of-knowledge/README.md`, *Not a Copy of
  the Sources*, rule 4: "A licensed module stays catalogued". Stage-Gate and Lean Startup have
  `license.kind: paid` and are `documented`. Found by the agent on real use. The rule must say
  which modules stay catalogued (those whose use needs the licensed text, such as ISO standards
  and PRINCE2) and which may be documented (practices widely described, even when the defining
  book is sold).

### Required in This Round — Defects of This Branch

- **R1 Scope of the Pre-mortem scenario.** `pre-mortem/instructions.md` step 1 fixes the
  scenario at the end of the project; `stage-gate/instructions.md` step 4 asks for a pre-mortem
  on the next stage. Step 1 should allow the end of the stage under review.
- **R2 `artifacts` does not match the instructions.** `crisp-dm` lists `spec.md`, `gantt.md` but
  also writes `risks.md`, `decisions.md`; `stage-gate`, `lean-startup` and `scrum` list none or
  too few, although their steps write `decisions.md` and others.
- **R3 The gate brief has no defined place.** `stage-gate/instructions.md` names a gate brief as an
  output, without a file name in the artifact directory (the agent chose `gate-go-to-build.md`).

### Recommendation (Does Not Block)

- **R4 Profile `ai-innovation` and the principle `ai-dominant`.** The profile proposes the
  principle, but does not map its steps (Frame, Data, Prove, Build) to the phases, nor its
  decisions (go, reframe, stop) to the gate decisions. The gate name "Go to build" closes
  Discovery, while the build itself starts after *Plan approval*; a sentence in the profile
  README would remove the doubt.

### Real Gaps Outside This Branch — Proposed New Issues

The same gaps exist on `main`; the agent met them on a real use case. They do not block the
merge. Each one is a new issue:

- **N1** [#2](https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues/2): No risk register template: `templates/risks/` holds only `.gitkeep`, while Pre-mortem
  and the PM agent refer to "the scale of the project's risk register".
- **N2** [#3](https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues/3): `agents/risk-analyst.md` is still `planned`: classification and tracking of risks are TBD.
- **N3** [#4](https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues/4): `README.md` and `commands/README.md` mention `/specpm.risks`, but only
  `commands/init.md` exists.
- **N4** [#5](https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues/5): The PM agent preflight does not check the Charter sections required by its fields
  (*Principles*) nor the checks the principle `ai-dominant` requires before the Charter is active.
- **N5** [#6](https://github.com/CassandraGargoyle/spec-kit-pm-dev/issues/6): The decision log has no way to record a past decision whose details are not known
  (rule 3 against rule 7 of the decision log template).

### Observations

- `decidedBy` in `lifecycle.json` names a role (`sponsor`); the decision log names the person in
  that role. Consistent, no change needed.
- The agent could not put all gates into `gantt.md` because the trial Charter knows only one gate
  date; expected behaviour.

## Round 2

**Date**: 2026-12-17
**Tested commit**: spec-kit-pm 7f49950 (`fix(001): correct licence data and align modules after
acceptance review`), committed tree without local changes
**Test runs**: 5 jobs in parallel (`001-r2-full`, `001-r2-main`, `001-r2-faults`, `001-r2-fixes`,
`001-r2-lint`); logs in `.test-runs/20261217-2227*-001-r2-*.log`. The comparison with `main` ran
from a separate git worktree.

| Job | Result | What it checks |
| --- | ------ | -------------- |
| `001-r2-full` | 268 passed | Full suite on the branch (215 in round 1, plus 53 checks of `artifacts`) |
| `001-r2-main` | 45 passed | Suite on `main` (601c631); all 45 tests also pass on the branch |
| `001-r2-faults` | 21 / 21 detected | The 20 faults of round 1 and F21: `artifacts` differs from the *Outputs* of the instructions (R2) |
| `001-r2-fixes` | 6 / 6 | B1 owner Stage-Gate Inc. everywhere and no old owner left; B2 ICB4 `paid` with both access routes; B3 rule with 5 points in English and Czech, documented paid modules name their source; R1 scope of the pre-mortem; R3 gate brief template and file name; R4 mapping of all steps of `ai-dominant` and the gates |
| `001-r2-lint` | 0 issues | markdownlint of 24 files of spec-kit-pm and the issue and protocol files |

The values of B1 and B2 were checked against the web sources found in round 1 (`001-sources`),
not searched again. `001-r2-fixes` ran three times: the first two runs failed on defects of the
check itself (a wrapped line of the instructions, then the counting of the rules after joining the
lines). The kit was not changed between the runs.

Per [ISSUE-DEVELOPMENT-METHODOLOGY.md](../contributing/ISSUE-DEVELOPMENT-METHODOLOGY.md), round 2
added one new synthetic case (F21) and no further round: round 1 found no regression against
`main`. The manual agent test was not repeated; the fixes do not change how a module is found.

## Final Decision

STATUS: PASS

Approval for merge: YES

Round 1 was CONDITIONAL; all conditions (B1, B2, B3, R1, R2, R3) are met in round 2, and the
recommendation R4 is implemented. The open gaps outside this branch are issues #2–#6 and do not
block the merge.

**Date**: 2026-12-17
**Tester signature**: Claude Code (Tester role), session of Zdenek
