---
name: setup-env
description: |
  Check and prepare the development environment of spec-kit-pm-dev with the setup wizard
  scripts/setup-env.py (prerequisites, Portunix, uv sync --inexact, git hooks): show the
  state, ask the user which open steps to do, run only those.
  Use when the user runs /setup-env or asks to set up, check or repair the development
  environment, the .venv or the git hooks.
---

# setup-env

Check and prepare the development environment with the setup wizard
[scripts/setup-env.py](../../../scripts/setup-env.py) (the same wizard as `make setup`).

The wizard has four steps. Every step first inspects the state and changes something only
after a yes:

| Step | Title | Kind | What a yes does |
| ---- | ----- | ---- | --------------- |
| 1 | Prerequisites | required | nothing: git, uv and the working copy are installed by hand |
| 2 | Portunix | optional | nothing: the wizard only shows where to get Portunix |
| 3 | Development environment | required | `uv sync --inexact` (done when there is no `pyproject.toml`) |
| 4 | Git hooks | required | `git config core.hooksPath scripts/git-hooks` |

The wizard asks a question only in steps 3 and 4, and only when the step is not done.
Without input (end of stdin) the answer is no: the wizard never changes anything that
nobody confirmed. When the project added its own steps to `build_steps()`, the check
output of STEP 1 shows them; handle them the same way.

## Rules

- Never run a plain `uv sync`: it removes every package outside the default groups, also
  the optional extras. The wizard uses `uv sync --inexact`; do not replace it
- Never run the wizard with `--yes` without the consent of the user
- Never answer a question of the wizard that the user did not confirm
- Do not run the wizard while a test job runs: `uv sync` changes the packages of `.venv`
  under the running tests
- Report the output of the wizard faithfully, also a failed step and its exit code

## Workflow

### STEP 1: Show the state

Run the wizard in the check mode; it changes nothing:

```bash
uv run scripts/setup-env.py --check --no-color
```

Show the user a short table of the steps with their state (`✔` done, `•` todo,
`✘` failed) and the important details, for example the warnings `!` of step 2 (several
copies of `portunix` on `PATH`, and which one runs).

When every step is done, say so and stop.

### STEP 2: Handle a failed required step

When step 1 (prerequisites) is not done, the wizard stops there. Tell the user what is
missing (git, uv from <https://docs.astral.sh/uv/>, the git working copy) and stop: the
skill does not install them.

When Portunix (step 2) is missing, tell the user where to get it; it is optional and does
not block the other steps.

### STEP 3: Ask which open steps to do

Ask the user with `AskUserQuestion` (`multiSelect: true`) which of the open steps the
wizard does. Offer only the steps that are not done, with the command each one runs.

### STEP 4: Run the selected steps

The wizard reads the answers from stdin, one line per question, in the order of the
open steps. Give `y` for a selected step and `n` for an unselected one, and give a line
only for a step that is open (a done step asks nothing).

Example: step 3 is done, step 4 is open and selected:

```bash
printf 'y\n' | uv run scripts/setup-env.py --no-color
```

- Check in the output that every question got the intended answer: the line of the
  question (`? ... [Y/n]`) continues with `– skipped` for `n` and with the command of the
  step for `y`. When a question belongs to another step than expected, the state changed
  between STEP 1 and STEP 4; report it and start again with STEP 1

### STEP 5: Check and report

Run the check mode again and compare it with STEP 1:

```bash
uv run scripts/setup-env.py --check --no-color
```

Report to the user:

- Which steps changed and the result of each (`done`, `failed` with the reason from the
  output, `skipped`)
- The exit code: 0 when every required step is done, 1 otherwise
- What stays open and how to do it later (`/setup-env` or `make setup`)

## Rollback

- Git hooks: `git config --unset core.hooksPath`
- Development environment: `uv sync --inexact` does not remove packages; there is nothing
  to roll back
