#!/usr/bin/env python3
"""Smoke test: run the whole kit on the made-up sample and check the results.

    python3 tests/smoke_test.py

Takes a few seconds. Needs Python 3.11+ and nothing else.
Prints one line per check and exits non-zero if any check fails.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable
failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail and not ok else ""))
    if not ok:
        failures.append(name)


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([PY, *args], cwd=ROOT, capture_output=True, text=True)


def rows(path: Path) -> dict[str, dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return {r["company"]: r for r in csv.DictReader(f)}


EXPECTED_COMPANIES = {
    "Stakeholder Health", "Magic Box Software", "Scythe Security", "Bronze Analytics",
    "Slayground", "Garlic Press", "Mayor's Office Digital", "Crossfunctional", "Sunnyday Scheduling",
}
EXPECTED_LOOPS = {  # company: (round_guess, outcome_guess)
    "Stakeholder Health": ("offer", "offer"),
    "Magic Box Software": ("technical", "rejected"),
    "Scythe Security": ("hiring manager", "withdrew"),
    "Bronze Analytics": ("recruiter", "rejected"),
    "Slayground": ("recruiter", "rejected"),
    "Garlic Press": ("recruiter", "ghosted"),
    "Mayor's Office Digital": ("recruiter", "withdrew"),
}


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "data"

        # 1. The sample mailbox is up to date with its generator.
        regen = Path(tmp) / "regen.mbox"
        code = (
            "import sys; sys.path.insert(0, 'examples'); import make_sample_mbox as m; "
            f"from pathlib import Path; m.build(Path({str(regen)!r}))"
        )
        subprocess.run([PY, "-c", code], cwd=ROOT, check=True)
        same = regen.read_bytes() == (ROOT / "examples/sample.mbox").read_bytes()
        check("examples/sample.mbox matches make_sample_mbox.py", same,
              "run: python3 examples/make_sample_mbox.py")

        # 2. One command runs the whole pipeline.
        r = run("scripts/run_all.py", "--config", "examples/config.sample.toml", "--out", str(out))
        check("run_all.py exits 0", r.returncode == 0, r.stderr.strip()[-300:])
        if r.returncode:
            return finish()
        for rel in ["tracker.csv", "loops.csv", "loops.md", "emails/analysis/summary.json",
                    "emails/analysis/companies.csv", "emails/by-company/stakeholder-health.md"]:
            check(f"wrote {rel}", (out / rel).exists())

        # The committed demo output (shown on GitHub) matches a fresh run.
        committed = ROOT / "examples/output"
        fresh = {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}
        shown = {p.relative_to(committed): p.read_bytes() for p in committed.rglob("*") if p.is_file()}
        check("examples/output/ matches a fresh run", fresh == shown,
              "run: python3 scripts/run_all.py --config examples/config.sample.toml")

        # 3. Tracker: the right companies, and the noise is gone.
        tracker = rows(out / "tracker.csv")
        check("tracker has the 9 sample companies", set(tracker) == EXPECTED_COMPANIES,
              f"got {sorted(tracker)}")
        for noise in ["Bea Winters", "Slayground - Senior Full-Stack Engineer", "Slayground : Bea Winters", "Watchtowerrecruiting", "Example"]:
            check(f"noise row '{noise}' is not in the tracker", noise not in tracker)
        check("domain override names Stakeholder Health (not 'Stakeholderhealth')",
              "Stakeholderhealth" not in tracker)

        # 4. Loop depth guesses follow the ladder and the noise rules.
        loops = rows(out / "loops.csv")
        check("loops.csv has the 7 companies with interview emails", set(loops) == set(EXPECTED_LOOPS),
              f"got {sorted(loops)}")
        for company, (rnd, outcome) in EXPECTED_LOOPS.items():
            got = (loops.get(company, {}).get("round_guess"), loops.get(company, {}).get("outcome_guess"))
            check(f"{company}: {rnd}, {outcome}", got == (rnd, outcome), f"got {got}")
        check("canceled call is flagged as not an interview",
              "canceled before the loop" in loops["Mayor's Office Digital"]["flags"])
        check("invite with no follow-up is flagged for the confirmation check",
              "check the call happened" in loops["Garlic Press"]["flags"])

        summary = json.loads((out / "emails/analysis/summary.json").read_text())
        funnel = [summary[k] for k in ["companies_applied", "had_a_real_interview", "got_past_recruiter",
                                       "reached_technical", "reached_onsite_or_final", "offer"]]
        check("funnel is 9 -> 6 -> 3 -> 2 -> 1 -> 1", funnel == [9, 6, 3, 2, 1, 1], f"got {funnel}")

        # 5. Re-running keeps what you typed by hand.
        text = (out / "loops.csv").read_text()
        text = re.sub(r"^(Garlic Press,.*),,,$", r"\1,recruiter,ghosted,call happened; no reply after",
                      text, flags=re.M)
        (out / "loops.csv").write_text(text)
        run("scripts/run_all.py", "--config", "examples/config.sample.toml", "--out", str(out))
        kept = rows(out / "loops.csv")["Garlic Press"]
        check("hand-filled loops.csv columns survive a re-run", kept["why"] == "call happened; no reply after")
        check("loops.md drops a row from 'Check these by hand' once you fill it in",
              "| Garlic Press |" not in (out / "loops.md").read_text().split("Check these by hand")[1])

        # 6. Config matters: without the alias, the misparse comes back.
        bare = Path(tmp) / "bare.toml"
        bare.write_text((ROOT / "examples/config.sample.toml").read_text().replace(
            '"Slayground - Senior Full-Stack Engineer" = "Slayground"', ""))
        out2 = Path(tmp) / "bare-out"
        run("scripts/run_all.py", "--config", str(bare), "--out", str(out2))
        check("without the alias, 'Slayground - Senior Full-Stack Engineer' shows up (config is doing the work)",
              "Slayground - Senior Full-Stack Engineer" in rows(out2 / "tracker.csv"))

        # 7. Fixing a name in config removes the stale row on the next run.
        run("scripts/run_all.py", "--config", "examples/config.sample.toml", "--out", str(out2))
        check("after the fix, the stale misparsed row is gone",
              "Slayground - Senior Full-Stack Engineer" not in rows(out2 / "tracker.csv"))
        check("after the fix, no stale per-company email file is left",
              not (out2 / "emails/by-company/slayground-senior-full-stack-engineer.md").exists())

    # 8. Plugin and Cursor copies.
    for f in [".claude-plugin/marketplace.json", "plugin/.claude-plugin/plugin.json"]:
        try:
            json.loads((ROOT / f).read_text())
            check(f"{f} is valid JSON", True)
        except Exception as e:  # noqa: BLE001
            check(f"{f} is valid JSON", False, str(e))
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    plugin = json.loads((ROOT / "plugin/.claude-plugin/plugin.json").read_text())
    entry = next((p for p in market.get("plugins", []) if p.get("name") == plugin.get("name")), {})
    check("marketplace entry matches plugin name and version",
          bool(entry) and entry.get("version") == plugin.get("version"))
    skills = sorted((ROOT / "plugin/skills").glob("*/SKILL.md"))
    check("plugin has 4 skills", len(skills) == 4, f"got {len(skills)}")
    for s in skills:
        head = s.read_text().split("---")[1] if s.read_text().startswith("---") else ""
        check(f"{s.parent.name}: has name + description", "name:" in head and "description:" in head)
    r = run("scripts/sync_cursor.py", "--check")
    check(".cursor/ is in sync with plugin/ (run scripts/sync_cursor.py)", r.returncode == 0,
          r.stdout.strip()[-300:])
    return finish()


def finish() -> int:
    print()
    print("All checks passed." if not failures else f"{len(failures)} check(s) failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
