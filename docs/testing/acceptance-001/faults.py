"""Failure injection for issue 001: every fault must make the test suite of the kit fail"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

from common import SUB, WORK, export_branch, log, source_state, summary

BASE = WORK / "faults"


def edit_json(path: Path, change: Callable[[dict], None]) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} not in {path}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


BOK, PROF = Path("body-of-knowledge"), Path("project-profiles/ai-innovation")
PM = BOK / "techniques/pre-mortem"


def f(root: Path, p: Path) -> Path:
    return root / p


FAULTS: dict[str, Callable[[Path], None]] = {
    "F01-profile-unknown-module": lambda r: edit_json(f(r, PROF / "manifest.json"), lambda d: d["techniques"].append("no-such-module")),
    "F02-profile-wrong-type-key": lambda r: edit_json(f(r, PROF / "manifest.json"), lambda d: d["frameworks"].append("pre-mortem")),
    "F03-module-in-wrong-type-dir": lambda r: shutil.move(f(r, PM), f(r, BOK / "frameworks/pre-mortem")),
    "F04-documented-without-instructions": lambda r: f(r, PM / "instructions.md").unlink(),
    "F05-catalogued-with-instructions": lambda r: f(r, BOK / "techniques/swot/instructions.md").write_text("# SWOT Analysis\n", encoding="utf-8"),
    "F06-instructions-missing-section": lambda r: replace(f(r, PM / "instructions.md"), "## Checks\n", "## Verification\n"),
    "F07-readme-row-missing": lambda r: replace(f(r, BOK / "README.md"), "| [SWOT Analysis](techniques/swot/) |", "| [SWOT](techniques/swot/) |"),
    "F08-summary-differs-from-readme": lambda r: edit_json(f(r, BOK / "techniques/swot/manifest.json"), lambda d: d.update(summary="Changed summary.")),
    "F09-invalid-license-kind": lambda r: edit_json(f(r, BOK / "standards/iso-21502/manifest.json"), lambda d: d["license"].update(kind="copied")),
    "F10-compatible-with-unknown": lambda r: edit_json(f(r, PM / "manifest.json"), lambda d: d["compatibleWith"].append("no-such-module")),
    "F11-gate-after-unknown-phase": lambda r: edit_json(f(r, PROF / "lifecycle.json"), lambda d: d["gates"][0].update(after="no-such-phase")),
    "F12-phase-module-not-in-profile": lambda r: edit_json(f(r, PROF / "lifecycle.json"), lambda d: d["phases"][0]["modules"].append("swot")),
    "F13-duplicate-alias": lambda r: edit_json(f(r, BOK / "techniques/swot/manifest.json"), lambda d: d.update(aliases=["premortem"])),
    "F14-kit-reference-missing": lambda r: edit_json(f(r, BOK / "approaches/copy-and-adapt/manifest.json"), lambda d: d.update(kitReferences=["principles/no-such.md"])),
    "F15-extra-profile-file": lambda r: f(r, PROF / "gates.json").write_text("{}\n", encoding="utf-8"),
    "F16-empty-module-directory": lambda r: f(r, PM / "examples").mkdir(),
    "F17-project-profile-in-org-profiles": lambda r: shutil.copy(f(r, PROF / "manifest.json"), f(r, Path("profiles/example-company/manifest.json"))),
    "F18-kit-item-not-in-wheel": lambda r: replace(f(r, Path("pyproject.toml")), '"body-of-knowledge" = "specify_cli/core_pack/body-of-knowledge"\n', ""),
    "F19-duplicate-module-id": lambda r: shutil.copytree(f(r, BOK / "techniques/swot"), f(r, BOK / "approaches/swot")),
    "F20-profile-unknown-principle": lambda r: edit_json(f(r, PROF / "manifest.json"), lambda d: d["principles"].append("no-such-principle")),
    # round 2: finding R2
    "F21-artifacts-differ-from-outputs": lambda r: edit_json(f(r, BOK / "methodologies/crisp-dm/manifest.json"), lambda d: d["artifacts"].remove("decisions.md")),
}


def run_suite(root: Path) -> subprocess.CompletedProcess[str]:
    command = ["uv", "run", "--project", str(SUB), "--no-sync", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
               "tests/test_body_of_knowledge.py", "tests/test_cli.py"]
    return subprocess.run(command, cwd=root, capture_output=True, text=True, check=False)


def main() -> int:
    log(f"source: {source_state()}")
    shutil.rmtree(BASE, ignore_errors=True)
    baseline = export_branch(BASE / "baseline")
    result = run_suite(baseline)
    log(f"baseline without fault: exit {result.returncode}, {result.stdout.strip().splitlines()[-1]}")
    if result.returncode != 0:
        print(result.stdout, flush=True)
        print("faults::baseline FAILED", flush=True)
        return 1
    results = {}
    for name, inject in FAULTS.items():
        root = BASE / name
        shutil.copytree(baseline, root)
        inject(root)
        result = run_suite(root)
        failed_tests = [line.split(" ")[1] for line in result.stdout.splitlines() if line.startswith("FAILED ")]
        log(f"{name}: exit {result.returncode}, failing tests: {failed_tests or 'none'}")
        results[name] = result.returncode != 0 and bool(failed_tests)
        print(f"faults::{name} {'PASSED' if results[name] else 'FAILED'}", flush=True)
        shutil.rmtree(root)
    shutil.rmtree(BASE)
    return summary(results)


if __name__ == "__main__":
    sys.exit(main())
