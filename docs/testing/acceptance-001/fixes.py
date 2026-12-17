"""Round 2 of issue 001: targeted checks of the fixes B1-B3 and R1-R4 in the committed tree"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

from common import WORK, export_branch, log, source_state, summary

BASE = WORK / "fixes"


def section(text: str, name: str) -> str:
    """Body of a section with whitespace joined, as Markdown renders a wrapped line"""
    return " ".join(text.split(f"## {name}", 1)[1].split("\n## ", 1)[0].split())


def main() -> int:
    log(f"source: {source_state()} (committed tree, git archive HEAD)")
    shutil.rmtree(BASE, ignore_errors=True)
    root = export_branch(BASE / "tree")
    bok = root / "body-of-knowledge"
    load = lambda p: json.loads((bok / p).read_text(encoding="utf-8"))  # noqa: E731
    read = lambda p: (root / p).read_text(encoding="utf-8")  # noqa: E731
    results: dict[str, bool] = {}

    def check(name: str, ok: bool, detail: str) -> None:
        log(f"{name}: {detail}")
        results[name] = ok
        print(f"fixes::{name} {'PASSED' if ok else 'FAILED'}", flush=True)

    stage_gate = load("frameworks/stage-gate/manifest.json")
    old_owner = [str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.suffix in (".md", ".json")
                 and "Stage-Gate International" in p.read_text(encoding="utf-8")]
    check("B1-stage-gate-owner", stage_gate["license"]["trademarks"] == ["Stage-Gate® is a registered trademark of Stage-Gate Inc."]
          and "Stage-Gate Inc." in section(read("body-of-knowledge/frameworks/stage-gate/instructions.md"), "Source") and not old_owner,
          f"trademarks={stage_gate['license']['trademarks']}, old owner left in {old_owner or 'no file'}")

    icb = load("standards/ipma-icb4/manifest.json")
    check("B2-icb4-access", icb["license"]["kind"] == "paid" and "products.ipma.world" in icb["access"] and "Van Haren" in icb["access"],
          f"kind={icb['license']['kind']}, access={icb['access']!r}")

    readme = section(read("body-of-knowledge/README.md"), "Not a Copy of the Sources")
    raw = read("body-of-knowledge/README.md").split("## Not a Copy of the Sources", 1)[1].split("\n## ", 1)[0]
    rules = re.findall(r"^\d\. ", raw, flags=re.M)
    documented_paid = []
    for path in sorted(bok.glob("*/*/manifest.json")):
        m = json.loads(path.read_text(encoding="utf-8"))
        if m["status"] == "documented" and m["license"]["kind"] == "paid":
            surname = re.split(r"[ ;(]", m["source"]["owner"].split(" and ")[0].strip())[-1] or m["source"]["owner"]
            named = surname in section((path.parent / "instructions.md").read_text(encoding="utf-8"), "Source")
            documented_paid.append((m["id"], surname, named))
    check("B3-licence-rule", "stays `catalogued`" in readme and "can be `documented`" in readme and len(rules) == 5
          and all(n for _, _, n in documented_paid) and "can be `documented`" in section(read("body-of-knowledge/README.cs.md"), "Žádná kopie zdrojů").replace("může být", "can be"),
          f"{len(rules)} rules; documented paid modules naming their source: {documented_paid}")

    pre = section(read("body-of-knowledge/techniques/pre-mortem/instructions.md"), "Steps")
    record = read("body-of-knowledge/techniques/pre-mortem/templates/pre-mortem-record.md")
    check("R1-pre-mortem-scope", "next stage" in pre.split(" 2. ", 1)[0] and "Reviewed: <the whole project / the stage after gate" in record,
          "step 1 allows the next stage; record names what is reviewed")

    gate = read("body-of-knowledge/frameworks/stage-gate/instructions.md")
    template = root / "body-of-knowledge/frameworks/stage-gate/templates/gate-brief.md"
    check("R3-gate-brief", template.is_file() and "`gate-<gate id>.md`" in section(gate, "Outputs") and "templates/gate-brief.md" in gate,
          f"template exists: {template.is_file()}")

    profile = read("project-profiles/ai-innovation/README.md")
    lifecycle = json.loads(read("project-profiles/ai-innovation/lifecycle.json"))
    mapping = section(profile, "Relation to the Principle AI-Dominant")
    steps = re.findall(r"^### \d\. (\w+)", read("principles/ai-dominant.md"), flags=re.M)
    gates = [g["name"] for g in lifecycle["gates"]]
    check("R4-ai-dominant-mapping", all(s in mapping for s in steps) and all(g in mapping for g in gates if g != "Plan approval")
          and "**reframe** is recycle" in mapping,
          f"steps {steps} and gates {gates} in the mapping")

    shutil.rmtree(BASE)
    return summary(results)


if __name__ == "__main__":
    sys.exit(main())
