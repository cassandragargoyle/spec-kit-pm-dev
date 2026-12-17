"""Shared paths and helpers of the acceptance tests of issue 001"""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

DEV = Path(__file__).resolve().parents[3]
SUB = DEV / "submodule" / "spec-kit-pm"
WORK = Path.home() / ".cache" / "spec-kit-pm-dev-test" / "001"
STARTED = time.monotonic()


def log(message: str) -> None:
    print(f"[{time.monotonic() - STARTED:7.2f}s] {message}", flush=True)


def export_branch(target: Path, ref: str = "HEAD") -> Path:
    """Copy the committed tree of the submodule at ref into target (not the working tree)"""
    target.mkdir(parents=True, exist_ok=True)
    archive = subprocess.run(["git", "-C", str(SUB), "archive", ref], check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", str(target)], input=archive, check=True)
    return target


def source_state() -> str:
    """Branch, commit and local changes of the submodule, written to the log before a comparison"""
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(SUB), *args], check=True, capture_output=True, text=True).stdout.strip()
    dirty = git("status", "--porcelain")
    return f"{git('rev-parse', '--abbrev-ref', 'HEAD')} @ {git('rev-parse', '--short', 'HEAD')}, local changes: {'yes' if dirty else 'no'}"


def summary(results: dict[str, bool]) -> int:
    failed = [name for name, ok in results.items() if not ok]
    log(f"SUMMARY: {len(results) - len(failed)} passed, {len(failed)} failed")
    for name in failed:
        print(f"FAILED SCENARIO: {name}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit("helper module, not a job")
