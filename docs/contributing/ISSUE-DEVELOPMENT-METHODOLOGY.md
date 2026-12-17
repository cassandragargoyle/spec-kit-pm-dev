# Issue Development Methodology

## Overview

This document defines the mandatory workflow for issue development in the spec-kit-pm-dev project.
This methodology ensures quality, traceability, and proper testing before code integration into the main branch.

## Development Workflow

### Phase 1: Issue Creation & Planning

#### Role: Architect / Product Owner

1. **Issue Creation**
   - Follow the creation steps in [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md)
     (issue tracking mode `github`; the mode decides who assigns
     the number)
   - Create file `docs/issues/{number}-{slug}.md`
     (use lowercase kebab-case slug per
     [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md#file-naming))
   - Do not add the issue to a list in `docs/issues/README.md`: the README
     has no list of issues (a shared table causes merge conflicts)
   - Define acceptance criteria and requirements
   - Assign appropriate labels and priority

2. **Technical Planning**
   - Define technical requirements
   - Identify affected components
   - Estimate implementation complexity
   - Branch naming convention: `feature/{number}-{short-name}` (features/enhancements),
     `fix/{number}-{short-name}` (bug fixes)

### Phase 2: Implementation

#### Role: Developer

1. **Branch Setup**
   - When the issue list is on GitHub (issue tracking mode `github` or `hybrid`), assign
     the issue to yourself: `gh issue edit {number} --repo CassandraGargoyle/spec-kit-pm-dev --add-assignee @me`
   - Create feature branch from main: `git checkout -b feature/{number}-{short-name}`
   - Ensure branch is up-to-date with main before starting
   - Ask the user before any later branch change, see
     [GIT-WORKFLOW.md](GIT-WORKFLOW.md#branch-changes)

2. **Development Process**
   - Follow existing code conventions and patterns
   - Implement minimal diffs with maximum impact
   - Add appropriate tests for new functionality
   - Document changes in code comments (English only)
   - Commit frequently with descriptive messages (`feat({number}): ...`, `fix({number}): ...`;
     no AI attribution, see [GIT-WORKFLOW.md](GIT-WORKFLOW.md#commit-guidelines))

3. **Verbatim Requirements Capture**
   - During implementation, record verbatim user requirements and feedback
   - Create file `docs/issues/{number}-{slug}-verbatims.md` next to the issue file
   - Include exact user quotes (as blockquotes) with brief notes on how each was addressed
   - This ensures traceability from user intent to implementation decisions

4. **Pre-Testing Validation**
   - Run local tests and verify build
   - Verify no breaking changes to existing functionality
   - Self-review code changes

5. **Merge Restriction**
   - **CRITICAL**: Developer MUST NOT merge to main branch at this stage
   - Feature branch remains separate until tester approval
   - Push feature branch to repository for tester access (one `git push` at a time,
     never chained with other actions that leave the machine)

### Phase 3: Testing & Validation

#### Role: Tester

1. **Test Environment Setup**
   - Checkout feature branch: `git checkout feature/{number}-{short-name}`
   - Build and deploy in test environment
   - Prepare test data and scenarios
   - **OS Validation**: Verify testing environment matches tester role (Linux tester -> Linux tests, Windows tester -> Windows tests)
   - For container/VM testing: Accept tests based on container/VM OS, not host OS

2. **Testing Execution**
   - Execute functional tests based on acceptance criteria
   - Perform regression testing on related components
   - Test cross-platform compatibility (Windows/Linux)
   - Validate edge cases and error handling

3. **Acceptance Protocol Creation**
   - Create acceptance protocol document: `docs/testing/acceptance-{number}.md`
     from the template in [TESTING_METHODOLOGY.md](TESTING_METHODOLOGY.md#acceptance-protocol)
   - Document all test scenarios and results
   - Include screenshots/logs where applicable
   - Record any issues or recommendations
   - **MANDATORY**: Document testing OS (host OS for local tests, container/VM OS for containerized tests)

4. **Acceptance Decision**
   - **PASS**: Issue ready for merge - create approval document
   - **FAIL**: Document blocking issues, return to developer
   - **CONDITIONAL**: List required changes before approval

5. **Findings: Issue or Observation**
   - A real gap is not recorded as a "known limitation": it becomes a new issue
     (see [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md)) and the finding of the protocol links to it
   - A finding is a real gap only when it is seen on real data or real use cases, or
     is a regression against `main`
   - A synthetic edge case made up by the tester that behaves the same as on `main` is an
     observation of the protocol: no new issue, and it does not block the merge
   - Scope of a round: acceptance criteria, real data, regression tests of earlier issues and
     ONE round of new synthetic edge cases. A second round only when the first one found a
     regression against `main`

### Phase 4: Integration

#### Role: Developer (with Tester approval)

1. **Pre-Merge Validation**
   - Verify acceptance protocol exists and shows PASS status
   - Ensure all tester recommendations are addressed
   - Rebase feature branch on current main if needed

2. **Merge Process**
   - Create merge request/pull request with acceptance protocol reference
   - Merge feature branch to main: `git merge feature/{number}-{short-name}`
   - Close the issue as described in [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md),
     with a reference to the acceptance protocol

3. **Issue Closure & Archival**
   - Set the final status in the issue file (the status values are in
     [ISSUE-MANAGEMENT.md](ISSUE-MANAGEMENT.md))
   - Archive the file into `done/`:
     `git mv docs/issues/{number}-{slug}*.md docs/issues/done/`
     (the `*` also moves the `-verbatims.md` file)
   - Commit both changes (status change + archival) in a single commit,
     e.g. `docs({number}): close issue — archive to done/`
   - Run each action that leaves the machine (`git push`, closing the issue on the
     server, deleting a remote branch) as its own command, and check its result
     before the next one

4. **Post-Merge Cleanup**
   - Delete feature branch after successful merge
   - Update any related documentation
   - Notify team of completed feature

### Issue Reference Resolution

Any tooling, slash command, or script that resolves an issue reference
by number (e.g. `/implement-issue 042`) **must look in both locations**:

1. `docs/issues/{number}-*.md` (active)
2. `docs/issues/done/{number}-*.md` (archived)

New issues are always created in `docs/issues/`; archival into `done/`
happens only at closure. A tool that only checks the active directory will fail
to find any historical issue after it has been archived.

## Quality Gates

### Mandatory Requirements

- Issue must have defined acceptance criteria
- Code must pass all automated tests
- Feature branch must build successfully
- Tester must create acceptance protocol
- Acceptance protocol must show PASS status
- No merge to main without tester approval

### Acceptance Protocol Template

The template of the acceptance protocol is in
[TESTING_METHODOLOGY.md](TESTING_METHODOLOGY.md#acceptance-protocol); keep one copy only.
The protocol is saved as `docs/testing/acceptance-{number}.md` and contains the two decision
lines `STATUS: PASS|FAIL|CONDITIONAL` and `Approval for merge: YES|NO` in exactly this form.

## Process Enforcement

### Developer Responsibilities

- Follow all development phases in order
- Never bypass testing phase
- Never merge without tester approval
- Maintain feature branch until approval received

### Tester Responsibilities

- Test within reasonable timeframe
- Provide detailed acceptance protocol
- Clearly communicate pass/fail status
- Document all findings and recommendations

### Architect/Product Owner Responsibilities

- Provide clear acceptance criteria
- Review acceptance protocols when needed
- Make final decisions on conditional approvals

## Exception Handling

### Critical Hotfixes

- May bypass normal workflow with architect approval
- Must be tested immediately after deployment
- Retroactive acceptance protocol required within 24 hours

### Testing Delays

- If tester unavailable, architect may designate alternate tester
- Testing deadline: 48 hours for normal issues, 24 hours for high priority
- Escalation to architect if testing timeline exceeded

## Benefits of This Methodology

1. **Quality Assurance**: Every change is thoroughly tested before integration
2. **Traceability**: Clear documentation trail from issue to implementation
3. **Risk Reduction**: No untested code reaches main branch
4. **Team Coordination**: Clear roles and responsibilities
5. **Documentation**: Comprehensive testing records for future reference

---

**Version**: 1.0
**Status**: Active
