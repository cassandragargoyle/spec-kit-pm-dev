---
name: finish-branch
description: >-
  Finish work on a feature branch — check the acceptance protocol, merge into
  the main branch (direct merge or pull request), delete the feature branch,
  and optionally close the issue by archiving it to
  `docs/issues/done/` and closing it on GitHub. Stops at defined points and waits for user
  confirmation. Triggers: "finish branch", "merge feature branch",
  "/finish-branch", "dokonči branch", "zmerguj branch".
user-invocable: true
---

# Finish Feature Branch

Finish work on a feature branch — merge into the main branch, clean up the
branch, and optionally update the issue status.

Issue tracking mode: **`github`** — code and issues live on GitHub
(`CassandraGargoyle/spec-kit-pm-dev`). GitHub is the single source of truth for the issue list;
`docs/issues/` holds only the long-form write-ups.

**IMPORTANT:** NEVER add `Co-Authored-By: Claude` or "Generated with Claude
Code" to code files, commit messages, or pull request descriptions.

## STEP 1: Determine the context

Ask the user for:

1. The feature branch name (or use the current branch)
2. The target branch of the merge (e.g. main, develop)

Verify that the branch exists and contains commits.

## STEP 2: Check the acceptance protocol (MANDATORY)

> **Project exception:** if `CLAUDE.md` (or `AGENTS.md`) of the project
> defines an exception to the acceptance protocol, follow it: tell the user
> that the protocol is skipped under that exception, record this in the
> closing note of the issue, and continue with STEP 3.

1. Take the issue number from the branch name
   (`feature/015-user-management-auth` → issue `015`)
2. Check that `docs/testing/acceptance-<NNN>.md` exists
3. **If the file DOES NOT exist**:
   - Tell the user: *"The acceptance protocol is missing. A merge into main
     is forbidden without an acceptance protocol."*
   - Offer: *"Switch to the Tester role (`/role tester`) and create the
     acceptance protocol."*
   - **STOP** — Do not continue until the protocol exists with STATUS: PASS
4. **If the file exists**: check that it contains `STATUS: PASS` (or
   `**STATUS**: PASS`) and `Approval for merge: YES` (or
   `**Approval for merge**: YES`)
5. If STATUS is not PASS → **STOP** and tell the user

## STEP 3: Merge and cleanup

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

## STEP 4: Update the issue (optional)

Ask the user: "Is this issue completely done?"

### If YES

1. Find the issue file in `docs/issues/` (active) or
   `docs/issues/done/` (already archived)
2. Edit the issue file:
   - Set the status to `Implemented` (for example `**Status**: Implemented`)
   - Add the closing date
3. **Archive the issue to `done/`** (if it is not there yet):

   ```bash
   git mv docs/issues/<NNN>-<slug>.md docs/issues/done/
   ```

   Update the link in the GitHub issue body to the `done/` path.

4. **Do not edit `docs/issues/README.md`**: it has no list of issues (a
   shared table causes merge conflicts); GitHub is the list
5. Commit all changes in one commit:

   ```text
   docs(<NNN>): close issue — archive to done/
   ```

6. Close the GitHub issue — as a separate command, after the commit:

   ```bash
   gh issue close <N> --repo CassandraGargoyle/spec-kit-pm-dev --comment "Implemented in <commit/version>."
   ```

### If NO

Skip the status update. The issue stays open for further work.

## STEP 5: Summary

Show a summary:

- Merge performed into branch: `<name>`
- Feature branch deleted: yes/no
- Issue status updated: yes/no/skipped
- Next steps (if any)
