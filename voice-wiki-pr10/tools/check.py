#!/usr/bin/env python3
"""Validate the local snapshot.

Checks that the concept graph (data/wiki-graph.json) is well formed and that it
matches data/MANIFEST.json. When data/pages/ is present (after tools/sync.py),
it also checks that every concept has a page file.

It also enforces that the agent instructions stay in sync with the tooling:
CLAUDE.md must import AGENTS.md (a line "@AGENTS.md") and name tools/check.py,
and every script tools/<name>.py must be mentioned in AGENTS.md.

Exit code 0 = ok, 1 = problems found.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GRAPH = DATA / "wiki-graph.json"
MANIFEST = DATA / "MANIFEST.json"
PAGES = DATA / "pages"
TOOLS = ROOT / "tools"
AGENTS_MD = ROOT / "AGENTS.md"
CLAUDE_MD = ROOT / "CLAUDE.md"


def check_instructions() -> list[str]:
    """AGENTS.md / CLAUDE.md must reference the tooling (see 'Regel' in AGENTS.md)."""
    errors: list[str] = []
    for f in (AGENTS_MD, CLAUDE_MD):
        if not f.is_file():
            errors.append(f"{f.name} missing")
    if errors:
        return errors

    agents = AGENTS_MD.read_text(encoding="utf-8")
    claude = CLAUDE_MD.read_text(encoding="utf-8")

    if "@AGENTS.md" not in {line.strip() for line in claude.splitlines()}:
        errors.append("CLAUDE.md: line '@AGENTS.md' missing (Claude Code would not load AGENTS.md)")
    if "tools/check.py" not in claude:
        errors.append("CLAUDE.md: 'tools/check.py' not listed in the checks")

    unmentioned = sorted(
        f"tools/{p.name}" for p in TOOLS.glob("*.py") if f"tools/{p.name}" not in agents
    )
    if unmentioned:
        errors.append(f"AGENTS.md does not mention: {', '.join(unmentioned)}")
    return errors


def main() -> int:
    graph = json.loads(GRAPH.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    nodes = graph["nodes"]
    links = graph["links"]
    errors: list[str] = []

    if len(nodes) != manifest.get("node_count"):
        errors.append(f"node_count: graph={len(nodes)} manifest={manifest.get('node_count')}")
    if len(links) != manifest.get("link_count"):
        errors.append(f"link_count: graph={len(links)} manifest={manifest.get('link_count')}")

    ids = [n["id"] for n in nodes]
    idset = set(ids)
    if len(ids) != len(idset):
        errors.append("duplicate node ids")

    unknown = [e for e in links if e["source"] not in idset or e["target"] not in idset]
    if unknown:
        errors.append(f"{len(unknown)} links reference unknown nodes")

    # Pages exist only after sync; in CI they are absent (gitignored).
    if PAGES.is_dir():
        files = {p.stem for p in PAGES.glob("*.md")}
        if files:
            missing = sorted(idset - files)
            if missing:
                errors.append(f"{len(missing)} concepts without a page file (run tools/sync.py): {missing[:5]}")

    errors.extend(check_instructions())

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print(f"OK: {len(nodes)} nodes, {len(links)} links, manifest consistent, instructions in sync")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
