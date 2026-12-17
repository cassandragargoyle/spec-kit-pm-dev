# Testing Methodology - spec-kit-pm-dev

## Overview

This document defines standard procedures for testing in the spec-kit-pm-dev project
with emphasis on detailed logging, structured test output, and reproducible results.

## Verbose Testing Framework

### Core Principles

All tests should provide:

- **Detailed logging** with clear indicators for success/error/warning
- **Verbose mode** for debugging, activated by test runner flags
- **Structured steps** with sequential numbering
- **Timing information** and summary at test completion
- **Clear differentiation** for success and error states

### Test Output Standards

**Minimal output (default):**

```text
=== RUN   TestFeature
--- PASS: TestFeature (2.34s)
PASS
```

**Verbose output (debugging):**

```text
================================================================================
STARTING: FeatureName
Description: Test feature functionality with detailed logging
Time: 2026-01-15T10:30:00Z
================================================================================

STEP 1: Setup test environment
   Binary/service found
   Configuration loaded

STEP 2: Test main functionality
   Executing: command --flag value
   Output: (truncated to relevant portion)
   Assertion passed

================================================================================
COMPLETED: FeatureName
Duration: 2.345s
Steps: 3
================================================================================
```

## Test Structure

### Recommended Pattern

Every test should follow this structure:

1. **Setup** - Prepare test environment, dependencies, and test data
2. **Execution** - Run the functionality under test
3. **Verification** - Assert expected outcomes
4. **Cleanup** - Restore state if necessary (prefer using test framework teardown)

### Test Naming Convention

- Test names should describe what is being tested
- Use descriptive names: `TestUserLogin_WithInvalidPassword_ReturnsError`
- Group related tests logically

## Container-Based Testing

### Isolation Policy

Software installation and integration testing SHOULD be performed in isolated containers when possible, to protect the host development system.

#### Benefits

- **Host protection**: Prevents contamination of development environment
- **Isolation**: Each test runs in clean, reproducible environment
- **Safety**: Eliminates risk of conflicts with existing host software
- **Consistency**: Standardized testing environment across all developers

#### Recommended Base Images

- **Ubuntu**: `ubuntu:22.04` or `ubuntu:24.04` (primary testing)
- **Debian**: `debian:bookworm` (compatibility testing)
- **Alpine**: `alpine:latest` (minimal environment testing)

#### Container Testing Workflow

1. **Environment preparation** - Create fresh container instance
2. **Dependency setup** - Install required dependencies in container
3. **Test execution** - Run tests inside isolated container
4. **Result collection** - Capture output and artifacts
5. **Cleanup** - Destroy container after test completion

## Parallel Test Execution

Testing MUST prefer parallel execution. A sequential run is used only when
the tests are not independent, and the reason is written in the acceptance
protocol.

### Rules

- Run the unit suite on several workers, for example `uv run pytest -n <workers>`
  in a Python project (needs `pytest-xdist` as a dev dependency)
- Start independent test jobs at the same time, not one after the other:
  the full suite, the tests of the issue, the comparison with `main`,
  failure injection and performance measurements
- Compare the branch with `main` from a separate working copy
  (`git worktree add <dir> main`), so both versions run at the same time and
  the working tree is not switched during a test
- Every parallel job writes to its own output directory and its own log file
- Do not change or stash the working tree while a test job is running
- Performance measurements are the exception: they run alone, because other
  jobs on the same machine change the measured times

### Live Log

- Write the log of every test job to a file and follow it live, for example
  `<command> 2>&1 | tee .test-runs/<time>-<name>.log` in one terminal and
  `tail -f .test-runs/<time>-<name>.log` in another one
- Keep the logs in a directory that git ignores (for example `.test-runs/`,
  added to `.gitignore`)
- Give parallel jobs different names, so each job has its own log
- Keep the logs after the run; they are the evidence for the acceptance protocol

### Every Job Is Visible

The user must be able to follow every test job, not only the unit tests.

- Run every job with a live log, also a job without the test framework
  (comparison scripts, synthetic cases, failure injection, performance measurements)
- A job in a git worktree writes its log to the log directory of the main
  repository, so all logs are in the same place
- Before the start, tell the user the names of the runs. Use the number of the
  issue as prefix: `<NNN>-full`, `<NNN>-real`
- A job prints its progress as it goes, one line for each step, and flushes the
  output (in Python: `python -u` or `PYTHONUNBUFFERED=1`)
- Do not hide the output of a running job: no `| tail`, and no redirect to a
  private log. A job that is only in a private log is not visible, and a job
  that stops cannot be seen
- A job that is not run by the test framework prints one result line for each
  scenario, for example `<suite>::<scenario-id> PASSED` or
  `<suite>::<scenario-id> FAILED`, and at the end one summary line for each failed
  scenario. Print the steps and the measured values before the result line, so a
  failure can be read in the log without running the job again

### Memory Limit

Parallel jobs add up. A worker that loads large libraries or models can take more
than 1 GB, and on a machine without swap a global out-of-memory kill can pick a
victim outside the tests, for example the editor of the user.

- Before a run check the free memory (`free -g`) and keep enough memory free for
  the desktop (several GB)
- Count the workers of all jobs together, not per job: `-n 10` in two jobs is 20 workers
- On Linux run every heavy job in a cgroup, so the limit stops the test and not the editor:
  `systemd-run --user --scope -p MemoryMax=<N>G -p MemorySwapMax=0 <command>`
- Stay parallel, but with fewer workers when the memory is short

### Test Environments and Disk Space

`/tmp` (and the scratchpad of an AI assistant in it) can be a `tmpfs` in RAM.
Several test environments with large dependencies fill it quickly.

- Build test environments and git worktrees on a disk, not in `/tmp`, for example
  in `~/.cache/<project>-test/<task>`
- For Python environments, put them on the same filesystem as the uv cache and
  set `UV_LINK_MODE=hardlink`, so uv links the packages and does not copy them
- Set `TMPDIR` (and in Python the pytest `--basetemp`) into that directory, not into `/tmp`
- Check the free space before every environment build and stop when the disk or
  `/tmp` is almost full
- Delete a throw-away environment right after its use and all environments at the
  end; keep the logs

### Result Check

- A test that fails only in the parallel run is run again alone. When it
  passes alone, the dependency between the tests is reported as a finding
- The acceptance protocol records which jobs ran in parallel and the number
  of workers

## Test Scripts

Python is the preferred language for test and job scripts (comparison jobs, failure
injection, mutants, helpers of an acceptance protocol). Python scripts run on Linux and
Windows, and they avoid the traps of shell scripts, such as quoting and positional
parameters that change inside a function.

- Write a new script in Python and run it with `uv run python <script>`
- Use a shell script only for a task that needs the shell itself, and write the reason in
  the script
- Helper scripts of different acceptance protocols can use the same module names
  (for example `common.py`). A script that imports a helper of another issue appends
  that directory to `sys.path` (never `insert(0, ...)`) and checks where the module
  came from (`module.__file__`). Otherwise it can silently run the helper of the
  wrong issue

## Acceptance Protocol

### Location and Markers

- Save the protocol as `docs/testing/acceptance-<NNN>.md` (`<NNN>` = number of the
  issue) and commit it to the feature branch
- Keep the two decision lines exactly in the form `STATUS: <value>` and
  `Approval for merge: <value>`, without bold text: the skills `implement-issue` and
  `finish-branch` look for `STATUS: PASS` and `Approval for merge: YES` before a merge
- `STATUS` is one of `PASS`, `FAIL`, `CONDITIONAL`; `Approval for merge` is `YES` or `NO`

### Template

When testing is completed, create an acceptance protocol document:

```markdown
# Acceptance Protocol - Issue #{number}

**Issue**: {issue-title}
**Branch**: feature/{number}-{short-name}
**Tester**: {tester-name}
**Date**: {test-date}
**Testing OS**: {operating-system} (host/container/VM)
**Test runs**: {jobs run in parallel and number of workers}

## Test Summary
- Total test scenarios: {count}
- Passed: {count}
- Failed: {count}
- Skipped: {count}

## Test Results
### Functional Tests
- [ ] Feature works as specified
- [ ] Acceptance criteria met
- [ ] Edge cases handled

### Regression Tests
- [ ] Existing functionality unaffected
- [ ] Cross-platform compatibility verified

## Findings
- {finding, or link to the new issue for a real gap}

## Final Decision

STATUS: {PASS|FAIL|CONDITIONAL}

Approval for merge: {YES|NO}

**Date**: {approval-date}
**Tester signature**: {tester-name}
```

## Recommended Practices

### 1. Test Early, Test Often

- Write tests alongside implementation, not after
- Run the full test suite before committing
- Use CI/CD to enforce test execution on every push

### 2. Clear Error Messages

- When a test fails, the message should explain what was expected vs what happened
- Include relevant context (input values, configuration state)
- Avoid generic messages like "test failed"

### 3. Independent Tests

- Tests should not depend on execution order
- Each test should set up its own prerequisites
- Clean up any state changes after each test

### 4. Coverage Targets

- Aim for meaningful coverage, not just high percentages
- Focus on critical paths and error handling
- Test boundary conditions and edge cases

### 5. Check a Copy Against Its Intended Source

- When a test compares a copy (schemas, fixtures, generated files) with its source, read the
  source the way the copy is meant to be made: a commit or a released version, not the working
  tree of a checkout that may be on a feature branch or have local changes
- Before you compare, write down where the source is (branch, commit, local changes) in the log

## Process Enforcement

### Developer Responsibilities

- Add tests for all new functionality
- Ensure all tests pass before requesting review
- Document any manual testing steps required

### Tester Responsibilities

- Execute tests in clean environment
- Create acceptance protocol with detailed results
- Report issues with reproduction steps

---

**Created**: 2026-12-17
**Version**: 1.0
