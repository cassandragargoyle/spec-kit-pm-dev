"""Real data of issue 001: every item of the Source Material of the issue has a module of the right type and group"""

from __future__ import annotations

import json
import re
import sys

from common import DEV, SUB, log, source_state, summary

ISSUE = DEV / "docs/issues/001-pm-body-of-knowledge-and-profiles.md"
SECTIONS = {
    "Project Management Standards": "standard",
    "Methodologies and Complete Methods": "methodology",
    "Frameworks": "framework",
    "Approaches, Philosophies and Process Models": "approach",
    "Project Management Techniques": "technique",
    "Agile (Adaptive) Project Management": "group:agile",
    "Innovative and Experimental Approaches": "group:innovative",
}

HEADERS = {"Standard", "Methodology / method", "Framework", "Approach", "Technique", "Method / framework"}


def key(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def main() -> int:
    log(f"source: {source_state()}; issue file: {ISSUE.relative_to(DEV)}")
    modules = [json.loads(p.read_text(encoding="utf-8")) for p in (SUB / "body-of-knowledge").glob("*/*/manifest.json")]
    log(f"{len(modules)} manifests")
    index = {}
    for m in modules:
        for name in (m["id"], m["name"], *m.get("aliases", [])):
            index[key(name)] = m
            index[key(re.sub(r"\s*\(.*\)", "", name))] = m
    text = ISSUE.read_text(encoding="utf-8").split("## Source Material", 1)[1]
    results, section = {}, None
    for line in text.splitlines():
        heading = re.match(r"#{3,4} (.+)", line)
        if heading:
            section = SECTIONS.get(heading.group(1))
            continue
        if not section or not line.startswith("| ") or line.startswith("| --"):
            continue
        item = line.split("|")[1].strip()
        if item in HEADERS:
            continue
        candidates = [item, *re.split(r"\s*[/–]\s*", item), re.sub(r"\s*\(.*\)", "", item)]
        module = next((index[key(c)] for c in candidates if key(c) in index), None)
        if module is None:
            ok, detail = False, "no module"
        elif section.startswith("group:"):
            ok = section[6:] in module.get("approachGroups", [])
            detail = f"{module['id']} groups={module.get('approachGroups', [])}"
        else:
            ok, detail = module["type"] == section, f"{module['id']} type={module['type']}"
        log(f"{section:18} {item!r:45} -> {detail}")
        name = f"{section}::{item}"
        results[name] = ok
        print(f"catalogue::{name} {'PASSED' if ok else 'FAILED'}", flush=True)
    return summary(results)


if __name__ == "__main__":
    sys.exit(main())
