"""Issue 001: the built wheel carries the new kit directories and specpm init installs them in a clean environment"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from common import SUB, WORK, export_branch, log, source_state, summary

BASE = WORK / "wheel"


def run(command: list[str], cwd: Path, env: dict[str, str] | None = None) -> str:
    log("$ " + " ".join(command))
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, env=env, check=False)
    for line in (result.stdout + result.stderr).strip().splitlines()[-6:]:
        log(f"  {line}")
    result.check_returncode()
    return result.stdout


def main() -> int:
    log(f"source: {source_state()}")
    shutil.rmtree(BASE, ignore_errors=True)
    tree = export_branch(BASE / "src")
    env = {**os.environ, "UV_LINK_MODE": "hardlink", "TMPDIR": str(BASE)}
    run(["uv", "build", "--wheel", "--out-dir", str(BASE / "dist")], tree, env)
    wheel = next((BASE / "dist").glob("*.whl"))
    names = zipfile.ZipFile(wheel).namelist()
    expected = len(list((tree / "body-of-knowledge").glob("*/*/manifest.json")))
    in_wheel = [n for n in names if n.startswith("specify_cli/core_pack/body-of-knowledge/") and n.endswith("/manifest.json")]
    results = {
        "wheel-has-all-manifests": len(in_wheel) == expected,
        "wheel-has-instructions": "specify_cli/core_pack/body-of-knowledge/techniques/pre-mortem/instructions.md" in names,
        "wheel-has-project-profile": "specify_cli/core_pack/project-profiles/ai-innovation/lifecycle.json" in names,
        "wheel-has-contracts": all(f"specify_cli/core_pack/contracts/{c}.schema.json" in names
                                   for c in ("bok-module", "project-profile", "project-profile-lifecycle")),
    }
    log(f"wheel {wheel.name}: {len(in_wheel)} of {expected} manifests")
    run(["uv", "venv", str(BASE / "venv")], BASE, env)
    python = BASE / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    run(["uv", "pip", "install", "--python", str(python), str(wheel)], BASE, env)
    project = BASE / "project"
    project.mkdir()
    specpm = python.parent / ("specpm.exe" if os.name == "nt" else "specpm")
    run([str(specpm), "init", "demo", "--agent", "claude"], project, env)
    kit = project / "demo/.pm-spec"
    results["init-installs-all-manifests"] = len(list((kit / "body-of-knowledge").glob("*/*/manifest.json"))) == expected
    results["init-installs-pre-mortem-template"] = (kit / "body-of-knowledge/techniques/pre-mortem/templates/pre-mortem-record.md").is_file()
    results["init-installs-project-profile"] = (kit / "project-profiles/ai-innovation/manifest.json").is_file()
    results["init-keeps-org-profile"] = (kit / "profiles/example-company/identity.yml").is_file()
    for name, ok in results.items():
        print(f"wheel::{name} {'PASSED' if ok else 'FAILED'}", flush=True)
    keep = WORK / "agent-project"
    shutil.rmtree(keep, ignore_errors=True)
    shutil.copytree(project / "demo", keep)
    log(f"kept the installed project for the agent job: {keep}")
    shutil.rmtree(BASE)
    return summary(results)


if __name__ == "__main__":
    sys.exit(main())
