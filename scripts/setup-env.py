#!/usr/bin/env python3
# Generated from bootstrap-scripts template (scripts/setup-env.py)
#
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Setup wizard: prepare the development environment of spec-kit-pm-dev.

The wizard goes through the setup steps one by one. Every step shows what it does
and the current state, and asks before it changes anything:

1. Prerequisites: git, uv and the git working copy
2. Portunix (optional, recommended): the ``portunix`` command, for example for
   ``portunix system info``; the wizard does not install it, it shows where to get it
3. Development environment: ``uv sync --inexact`` when the project has a
   ``pyproject.toml`` (packages installed by hand stay); without it nothing is to do
4. Git hooks: the hooks of ``scripts/git-hooks/`` become the hooks of the working
   copy (``git config core.hooksPath scripts/git-hooks``); the hooks stay files of the
   repository, so a change of a hook is active after the next pull

Usage::

    make setup
    uv run scripts/setup-env.py [--check] [--yes] [--no-color]

``--check`` shows the state and changes nothing; ``--yes`` accepts every step without
a question. The exit code is 0 when every step is done (an optional step may stay
open), 1 otherwise.

A project adds its own steps (for example an optional extra with large packages) to
``build_steps()``.
"""

from __future__ import annotations

import argparse
import ast
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parent.parent
PROJECT_NAME = "spec-kit-pm-dev"
HOOKS_DIR = "scripts/git-hooks"
PORTUNIX_URL = "https://github.com/cassandragargoyle/portunix"

# State of a step
DONE = "done"
TODO = "todo"
FAILED = "failed"
SKIPPED = "skipped"


class Ui:
    """Terminal output of the wizard: colours, headings, questions"""

    _COLOURS = {"bold": "1", "dim": "2", "red": "31", "green": "32", "yellow": "33", "blue": "34", "cyan": "36"}
    _MARKS = {DONE: ("✔", "green"), TODO: ("•", "yellow"), FAILED: ("✘", "red"), SKIPPED: ("–", "dim")}

    def __init__(self, *, colour: bool, assume_yes: bool, read: Callable[[str], str] = input) -> None:
        self.colour = colour
        self.assume_yes = assume_yes
        self.read = read

    def style(self, text: str, *names: str) -> str:
        """Return the text in the given styles, plain without colours"""
        if not self.colour or not names:
            return text
        codes = ";".join(self._COLOURS[name] for name in names)
        return f"\033[{codes}m{text}\033[0m"

    def banner(self, title: str, subtitle: str) -> None:
        """Print the title of the wizard"""
        line = "═" * 64
        print(self.style(line, "cyan"))
        print(self.style(f"  {title}", "bold", "cyan"))
        print(self.style(f"  {subtitle}", "dim"))
        print(self.style(line, "cyan"))

    def step(self, number: int, total: int, title: str) -> None:
        """Print the heading of a step"""
        print()
        print(self.style(f"Step {number}/{total}: {title}", "bold", "blue"))
        print(self.style("─" * 64, "dim"))

    def text(self, message: str) -> None:
        """Print an explanation, indented"""
        for line in message.splitlines():
            print(f"  {line}")

    def state(self, status: str, message: str) -> None:
        """Print one line of state with a mark"""
        mark, colour = self._MARKS[status]
        print(f"  {self.style(mark, colour, 'bold')} {message}")

    def warn(self, message: str) -> None:
        """Print a warning"""
        print(f"  {self.style('!', 'yellow', 'bold')} {self.style(message, 'yellow')}")

    def confirm(self, question: str, *, default: bool = True) -> bool:
        """Ask a yes/no question; the default answers an empty line, --yes answers yes

        Without input (end of input, for example stdin from a pipe or /dev/null) the
        answer is no: the wizard changes nothing that nobody confirmed.
        """
        hint = "[Y/n]" if default else "[y/N]"
        if self.assume_yes:
            print(f"  {question} {hint} {self.style('yes (--yes)', 'dim')}")
            return True
        while True:
            try:
                answer = self.read(f"  {self.style('?', 'cyan', 'bold')} {question} {hint} ").strip().lower()
            except EOFError:
                print(self.style("no (no input)", "dim"))
                return False
            if not answer:
                return default
            if answer in ("y", "yes"):
                return True
            if answer in ("n", "no"):
                return False
            print(f"  {self.style('Please answer y or n.', 'dim')}")


def run(command: list[str], *, cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
    """Run a command, return its output as text"""
    return subprocess.run(command, cwd=cwd, check=False, capture_output=True, text=True)


@dataclass
class Step:
    """One step of the wizard

    Attributes:
        title: Heading of the step
        explanation: What the step does and why
        inspect: Print the current state; return True when nothing is to do
        apply: Make the change; return True on success
        question: Question before the change; without a question the step is done
            by hand, apply() shows how
        required: A failed required step ends the wizard
        optional: A step that may stay open; it does not change the exit code
    """

    title: str
    explanation: str
    inspect: Callable[[Ui], bool]
    apply: Callable[[Ui], bool]
    question: str
    required: bool = False
    optional: bool = False
    result: str = field(default=TODO, init=False)


# ---------------------------------------------------------------------------
# Step 1: prerequisites
# ---------------------------------------------------------------------------


def _inspect_prerequisites(ui: Ui) -> bool:
    ok = True
    for tool, hint in (("git", "https://git-scm.com/downloads"), ("uv", "https://docs.astral.sh/uv/")):
        if shutil.which(tool):
            version = run([tool, "--version"]).stdout.strip()
            ui.state(DONE, f"{tool}: {version}")
        else:
            ui.state(FAILED, f"{tool} not found on PATH; install it: {hint}")
            ok = False
    if shutil.which("git"):
        if run(["git", "rev-parse", "--is-inside-work-tree"]).stdout.strip() == "true":
            ui.state(DONE, f"git working copy: {ROOT}")
        else:
            ui.state(FAILED, f"{ROOT} is no git working copy; clone the repository first")
            ok = False
    return ok


def _cannot_fix_prerequisites(ui: Ui) -> bool:
    ui.text("Install the missing tools and run the wizard again.")
    return False


# ---------------------------------------------------------------------------
# Step 2: Portunix (optional)
# ---------------------------------------------------------------------------


def system_summary(info: str) -> str:
    """Return the OS of the output of 'portunix system info' as one line, empty when not found"""
    values: dict[str, str] = {}
    for line in info.splitlines():
        key, _, value = line.partition(":")
        if value.strip() and key.strip() not in values:
            values[key.strip()] = value.strip()
    parts = [values.get(key, "") for key in ("Distribution", "OS", "Version", "Architecture")]
    if parts[0]:
        parts[1] = ""
    return " ".join(part for part in parts if part)


def all_on_path(name: str, path: str | None = None) -> list[Path]:
    """Return every executable of the name on PATH, in the order of PATH (the first one runs)"""
    found: list[Path] = []
    for directory in (path if path is not None else os.environ.get("PATH", "")).split(os.pathsep):
        if not directory:
            continue
        executable = shutil.which(name, path=directory)
        if executable and Path(executable).resolve() not in [p.resolve() for p in found]:
            found.append(Path(executable))
    return found


def _inspect_portunix(ui: Ui) -> bool:
    if not shutil.which("portunix"):
        ui.state(TODO, "portunix not found on PATH")
        return False
    version = run(["portunix", "--version"]).stdout.strip()
    ui.state(DONE, f"portunix: {version or 'version unknown'}")
    copies = all_on_path("portunix")
    if len(copies) > 1:
        ui.warn(f"{len(copies)} copies of portunix on PATH; the first one runs:")
        for copy in copies:
            other = run([str(copy), "--version"]).stdout.strip()
            ui.warn(f"  {copy}: {other or 'version unknown'}")
    try:
        info = subprocess.run(["portunix", "system", "info"], cwd=ROOT, capture_output=True, text=True,
                              timeout=30, check=False).stdout
    except (OSError, subprocess.TimeoutExpired):
        info = ""
    summary = system_summary(info)
    if summary:
        ui.state(DONE, f"portunix system info: {summary}")
    else:
        ui.warn("'portunix system info' gave no system information")
    return True


def _show_portunix(ui: Ui) -> bool:
    ui.text(f"Get Portunix from {ui.style(PORTUNIX_URL, 'bold')}, put 'portunix' on PATH")
    ui.text("and run the wizard again. Without Portunix the project works, but the")
    ui.text("instructions of the project use it, for example 'portunix system info'.")
    return False


# ---------------------------------------------------------------------------
# Step 3: development environment
# ---------------------------------------------------------------------------


def _inspect_environment(ui: Ui) -> bool:
    if not (ROOT / "pyproject.toml").is_file():
        ui.state(DONE, "no pyproject.toml: no Python environment to prepare")
        return True
    venv = ROOT / ".venv"
    if not venv.is_dir():
        ui.state(TODO, ".venv does not exist yet")
        return False
    ui.state(DONE, f".venv exists: {venv}")
    check = run(["uv", "sync", "--check", "--inexact"]) if shutil.which("uv") else None
    if check is not None and check.returncode == 0:
        ui.state(DONE, "the packages are in sync with uv.lock")
        return True
    ui.state(TODO, "the packages are not in sync with uv.lock")
    return False


def _apply_environment(ui: Ui) -> bool:
    ui.text(ui.style("$ uv sync --inexact", "dim"))
    # Never a plain uv sync: --inexact keeps the packages installed by hand and the
    # optional extras; the output of uv goes to the terminal, so the user sees the progress
    result = subprocess.run(["uv", "sync", "--inexact"], cwd=ROOT, check=False)
    if result.returncode != 0:
        ui.state(FAILED, f"uv sync failed (exit code {result.returncode})")
        return False
    ui.state(DONE, "development environment ready")
    return True


# ---------------------------------------------------------------------------
# Step 4: git hooks
# ---------------------------------------------------------------------------


def hook_summary(path: Path) -> str:
    """Return the first line of the docstring of a Python hook, else an empty string

    A hook that is a shell and Python file starts with a string of shell lines (':' first);
    the docstring is the next string.
    """
    try:
        module = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError):
        return ""
    for node in module.body:
        if not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
                and isinstance(node.value.value, str)):
            break
        text = node.value.value.strip()
        if text and not text.startswith(":"):
            return text.splitlines()[0]
    return ""


def project_hooks(root: Path = ROOT) -> list[Path]:
    """Return the hooks of the repository, sorted by name"""
    directory = root / HOOKS_DIR
    return sorted(p for p in directory.iterdir() if p.is_file()) if directory.is_dir() else []


def hooks_path() -> str:
    """Return the configured core.hooksPath, an empty string when not set"""
    return run(["git", "config", "--get", "core.hooksPath"]).stdout.strip()


def _inspect_hooks(ui: Ui) -> bool:
    hooks = project_hooks()
    if not hooks:
        ui.state(FAILED, f"no hooks in {HOOKS_DIR}/")
        return False
    for hook in hooks:
        ui.text(f"{ui.style(hook.name, 'bold')}: {hook_summary(hook) or 'no description'}")
    if hooks_path() == HOOKS_DIR:
        ui.state(DONE, "active")
        return True
    ui.state(TODO, "not active")
    return False


def _run_commit_msg_hook(hook: Path, message_file: Path) -> int:
    """Run the commit-msg hook through git; without 'git hook run' (git < 2.36) run it directly"""
    result = run(["git", "hook", "run", "commit-msg", "--", str(message_file)])
    if result.returncode in (0, 1):
        return result.returncode
    # The hook is also a valid Python file
    return run([sys.executable, str(hook), str(message_file)]).returncode


def _verify_commit_msg_hook(ui: Ui) -> bool:
    """Check the commit-msg hook on a good and on a forbidden message"""
    hook = ROOT / HOOKS_DIR / "commit-msg"
    if not hook.is_file():
        return True
    results = []
    with tempfile.TemporaryDirectory() as directory:
        sample = Path(directory) / "COMMIT_EDITMSG"
        for message, expected in (("docs: test\n", 0), ("docs: test\n\nCo-Authored-By: Claude <x@y>\n", 1)):
            sample.write_text(message, encoding="utf-8")
            results.append(_run_commit_msg_hook(hook, sample) == expected)
    if all(results):
        ui.state(DONE, "commit-msg hook tested: it accepts a normal message and rejects the attribution")
        return True
    ui.state(FAILED, "commit-msg hook test failed; run it by hand: git hook run commit-msg -- <message file>")
    return False


def _apply_hooks(ui: Ui) -> bool:
    if os.name != "nt":
        for hook in project_hooks():
            hook.chmod(hook.stat().st_mode | 0o111)
    result = run(["git", "config", "core.hooksPath", HOOKS_DIR])
    if result.returncode != 0:
        ui.state(FAILED, f"git config failed: {result.stderr.strip()}")
        return False
    ui.state(DONE, f"core.hooksPath = {HOOKS_DIR}")
    ui.text(ui.style("Undo with: git config --unset core.hooksPath", "dim"))
    return _verify_commit_msg_hook(ui)


def build_steps() -> list[Step]:
    """Return the steps of the wizard in order"""
    return [
        Step(
            title="Prerequisites",
            explanation="The project needs git and uv (https://docs.astral.sh/uv/).",
            inspect=_inspect_prerequisites,
            apply=_cannot_fix_prerequisites,
            question="",
            required=True,
        ),
        Step(
            title="Portunix (optional, recommended)",
            explanation=(
                "Portunix detects the system ('portunix system info') and installs the\n"
                "development tools ('portunix install <package>')."
            ),
            inspect=_inspect_portunix,
            apply=_show_portunix,
            question="",
            optional=True,
        ),
        Step(
            title="Development environment",
            explanation=(
                "uv installs the package and the dev tools (pytest, linters) into .venv.\n"
                "Packages installed by hand stay (uv sync --inexact)."
            ),
            inspect=_inspect_environment,
            apply=_apply_environment,
            question="Run 'uv sync --inexact' now?",
        ),
        Step(
            title="Git hooks",
            explanation=f"Git runs the hooks of the project ({HOOKS_DIR}/) on every commit.",
            inspect=_inspect_hooks,
            apply=_apply_hooks,
            question="Activate the git hooks of the project?",
        ),
    ]


def run_wizard(steps: list[Step], ui: Ui, *, check_only: bool) -> int:
    """Go through the steps; return the exit code"""
    ui.banner(f"{PROJECT_NAME} setup", "Prepares the development environment step by step." if not check_only
              else "Shows the state of the development environment; nothing is changed.")
    for number, step in enumerate(steps, 1):
        ui.step(number, len(steps), step.title)
        ui.text(ui.style(step.explanation, "dim"))
        print()
        if step.inspect(ui):
            step.result = DONE
            continue
        if check_only:
            step.result = TODO
        elif not step.question:
            # A step done by hand: apply() shows how
            step.apply(ui)
            step.result = FAILED if step.required else TODO
        elif ui.confirm(step.question):
            step.result = DONE if step.apply(ui) else FAILED
        else:
            step.result = SKIPPED
            ui.state(SKIPPED, "skipped; run the wizard again to do it later")
        if step.required and step.result != DONE:
            break
    print()
    print(ui.style("Summary", "bold"))
    print(ui.style("─" * 64, "dim"))
    for step in steps:
        ui.state(step.result, step.title + ("" if step.result == DONE else f" ({step.result})"))
    print()
    return 0 if all(step.result == DONE or step.optional for step in steps) else 1


def _enable_terminal(colour: bool) -> bool:
    """Prepare the terminal for UTF-8 and colours; return whether colours are used"""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", errors="replace")
    if not colour or os.environ.get("NO_COLOR") or not sys.stdout.isatty():
        return False
    if os.name == "nt":
        # Turns on the escape sequences in the Windows console
        os.system("")
    return True


def main(argv: list[str] | None = None) -> int:
    """Parse the arguments and run the wizard"""
    parser = argparse.ArgumentParser(description=f"Prepare the development environment of {PROJECT_NAME}.")
    parser.add_argument("--check", action="store_true", help="show the state, change nothing")
    parser.add_argument("--yes", action="store_true", help="accept every step without a question")
    parser.add_argument("--no-color", action="store_true", help="plain output without colours")
    args = parser.parse_args(argv)
    ui = Ui(colour=_enable_terminal(not args.no_color), assume_yes=args.yes)
    try:
        return run_wizard(build_steps(), ui, check_only=args.check)
    except KeyboardInterrupt:
        print()
        ui.warn("Setup cancelled.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
