---
name: implement-issue
description: >-
  Guide for implementing an issue — from reading the issue file in
  `docs/issues/` (GitHub-first numbering), through confirming understanding, creating a feature
  branch, implementing the code, committing, the mandatory acceptance protocol
  and the merge into the main branch, up to archiving the issue to
  `docs/issues/done/` and closing it on GitHub. Stops at defined points and waits for user
  approval. Requires the Developer role. Triggers: "implement issue",
  "start working on issue", "/implement-issue", "implementuj issue",
  "začni pracovat na issue".
argument-hint: "[issue number]"
user-invocable: true
---

# Implement Issue

Guide for implementing an issue — from reading the issue through creating a
branch, implementing the code and committing, up to the acceptance protocol,
the merge into main and closing the issue.

Issue tracking mode: **`github`** — code and issues live on GitHub
(`CassandraGargoyle/spec-kit-pm-dev`). GitHub is the single source of truth for the issue list;
`docs/issues/` holds only the long-form write-ups.

**Argument:** $ARGUMENTS

## Context

- Communicate with the user in their preferred language, but **do not
  translate or modify** issue titles, code, commit messages, or technical
  terms — keep technical content in its original language
- Follow the existing code style and conventions of the project
- NEVER add `Co-Authored-By: Claude` or "Generated with Claude Code" to code
  files, commit messages, or pull request descriptions

## STEP 0: Role check

Check the current role in `CLAUDE.local.md`. If the role is not **Developer**:

1. Inform the user that implementation requires the Developer role
2. Offer to switch the role with the `/role developer` command
3. **STOP** — Do not continue until the Developer role is active

## STEP 1: Get the issue

If no issue number was given as an argument, ask the user for the name or
number of the issue. Wait for the answer.

## STEP 2: Confirm understanding

1. Read the issue file — first in `docs/issues/` (active issues);
   if it is not there, try `docs/issues/done/` (archived issues, for
   reference only); `NNN` is the GitHub issue number
2. Check the state on GitHub:
   `gh issue view <N> --repo CassandraGargoyle/spec-kit-pm-dev --json state,assignees`
   and assign the issue to yourself if it is free:
   `gh issue edit <N> --repo CassandraGargoyle/spec-kit-pm-dev --add-assignee @me`
3. Rephrase the issue in your own words
4. Explain the necessary code changes
5. Ask the user for confirmation

**STOP** — Wait for explicit confirmation before continuing.

## STEP 3: Create the branch

Create a git branch: `feature/<NNN>-<short-description>` or
`fix/<NNN>-<short-description>`

- Use lowercase letters and hyphens for the description
- Example: `feature/042-add-export-api`

Show the git command before running it.

## STEP 4: Implementation

- Make all code changes in one continuous phase
- DO NOT ask questions unless something is genuinely ambiguous
- Modify only the relevant files
- Follow the coding style of the project

At the end, provide a summary:

- Modified files
- Added functions/classes
- Removed code
- Key decisions

Ask the user what they want:

- a) Accept as is
- b) Adjust specific parts
- c) Rework completely

**STOP** — Wait for approval before continuing.

## STEP 5: Commit

Prepare the commit message:

```text
<type>(<NNN>): <short summary>

- key change 1
- key change 2
```

Allowed types: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`

**STOP** — Ask the user to confirm the commit message before committing.

## STEP 6: Acceptance protocol (MANDATORY)

**STOP** — A merge into main is FORBIDDEN without an acceptance protocol.

> **Project exception:** if `CLAUDE.md` (or `AGENTS.md`) of the project
> defines an exception to the acceptance protocol, follow it: tell the user
> that the protocol is skipped under that exception, record this in the
> closing note of the issue, and continue with STEP 7.

1. Tell the user: *"An acceptance protocol is required before the merge.
   Switch the role to Tester with `/role tester`."*
2. **Wait for the role switch** — do not continue until the role is Tester
3. As Tester:
   - Run the tests of the project (or the verification steps of the issue)
   - Create `docs/testing/acceptance-<NNN>.md` from the acceptance protocol
     template in `docs/contributing/TESTING_METHODOLOGY.md` (or
     `ISSUE-DEVELOPMENT-METHODOLOGY.md`); if neither exists, follow the
     latest `docs/testing/acceptance-*.md`
   - Fill in the test results, `STATUS` and `Approval for merge`
4. **If STATUS = PASS and Approval = YES**: continue with STEP 7
5. **If STATUS = FAIL or CONDITIONAL**: report the problems and go back to
   STEP 4
6. Commit the acceptance protocol to the feature branch

**STOP** — Ask the user to confirm the acceptance protocol.

## STEP 7: Merge and cleanup

Tell the user: *"The acceptance protocol is approved. Switch back to
Developer with `/role developer`."*

> **What is a PR (Pull Request)?** A request to integrate changes from a
> feature branch into the main branch, used for code review in teams. For solo
> development you can merge directly.

Ask the user for the preferred approach:

### Variant A: Direct merge (default for solo development)

Determine the source branch (the one the feature branch was created from) and
merge:

```bash
git checkout <source-branch>    # e.g. main, develop, release/v1.0
git merge feature/<NNN>-<description>
git branch -d feature/<NNN>-<description>
```

**STOP** — Wait for confirmation before the merge.

### Variant B: Pull Request (team collaboration)

Prepare the PR description:

- **Summary**: What this PR does
- **Motivation**: Why (link to the issue)
- **Changes**: List of changes
- **Testing**: Steps to verify (link to the acceptance protocol)

## STEP 8: Close and archive the issue

After a successful merge into main:

1. Edit the issue file in `docs/issues/`:
   - Set the status to `Implemented` (for example `**Status**: Implemented`)
   - Add the closing date
2. Archive the file to `done/` (keeps the git history):

   ```bash
   git mv docs/issues/<NNN>-<slug>.md docs/issues/done/
   ```

   Update the link in the GitHub issue body to the `done/` path.

3. **Do not edit `docs/issues/README.md`**: it has no list of issues (a
   shared table causes merge conflicts); GitHub is the list
4. Commit the status change and the move in one commit:

   ```text
   docs(<NNN>): close issue — archive to done/
   ```

5. Close the GitHub issue — as a separate command, after the commit:

   ```bash
   gh issue close <N> --repo CassandraGargoyle/spec-kit-pm-dev --comment "Implemented in <commit/version>."
   ```
