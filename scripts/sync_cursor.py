#!/usr/bin/env python3
"""Generate .cursor/ from plugin/skills/ so there is one source of truth.

    python3 scripts/sync_cursor.py          # rewrite .cursor/
    python3 scripts/sync_cursor.py --check  # exit 1 if .cursor/ is out of date

Edit skills in plugin/skills/<name>/SKILL.md only. Never edit .cursor/ by hand.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugin" / "skills"
CURSOR = ROOT / ".cursor"
BANNER = "<!-- Generated from plugin/skills/{name}/SKILL.md by scripts/sync_cursor.py. Do not edit. -->\n"


def frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    out = {}
    for line in (m.group(1) if m else "").splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def expected() -> dict[Path, str]:
    files: dict[Path, str] = {}
    index = []
    for skill in sorted(SKILLS.glob("*/SKILL.md")):
        name = skill.parent.name
        text = skill.read_text()
        fm = frontmatter(text)
        # Keep the frontmatter first so Cursor can read it; banner goes right after.
        head, sep, body = text.partition("\n---\n")
        files[CURSOR / "skills" / name / "SKILL.md"] = head + sep + BANNER.format(name=name) + body
        index.append(f"| `{name}` | {fm.get('description', '')} | `.cursor/skills/{name}/SKILL.md` |")

    rule = "\n".join([
        "---",
        "description: practice-not-perfect job-search skills and the session handoff",
        "alwaysApply: true",
        "---",
        BANNER.format(name="*").rstrip(),
        "",
        "# practice-not-perfect",
        "",
        "This repo is a job search. Records live in `data/`, practice material in `prep/`.",
        "",
        "**Bare greeting** (\"hi\", \"hey\", \"catch me up\") with no task: follow the *Read* part of",
        "`.cursor/skills/handoff/SKILL.md` before anything else. If the message has a real task, skip this.",
        "",
        "**Pasted job-search material** (notes, a JD, a recruiter email, an unsorted dump): file it with",
        "`file-interview-notes`, even if the user doesn't say how.",
        "",
        "When a request matches one of these, read that skill file first and follow it:",
        "",
        "| Skill | When | File |",
        "|---|---|---|",
        *index,
        "",
    ])
    files[CURSOR / "rules" / "practice-not-perfect.mdc"] = rule
    return files


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    want = expected()
    stale = [f for f, body in want.items() if not f.exists() or f.read_text() != body]
    extra = [f for f in CURSOR.glob("skills/*/SKILL.md") if f not in want]
    if args.check:
        for f in stale + extra:
            print(f"out of date: {f.relative_to(ROOT)}")
        return 1 if stale or extra else 0
    for f, body in want.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(body)
    for f in extra:
        f.unlink()
        f.parent.rmdir()
    print(f"Wrote {len(want)} files under .cursor/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
