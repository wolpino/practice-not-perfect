#!/usr/bin/env python3
"""Turn a Gmail Takeout mbox into a job-search funnel and a loop-depth table.

One command:

    python3 scripts/run_all.py

What it writes (under [output].dir, default data/):

    emails/analysis/summary.json     totals and funnel counts
    emails/analysis/companies.csv    one row per company the parser found
    emails/by-company/<slug>.md      every email for one company, as a table
    tracker.csv                      one row per company you applied to
    loops.csv                        one row per company with an interview (review this)
    loops.md                         funnel + loop-depth tables, built from loops.csv

Re-running is safe. Columns you fill by hand in tracker.csv (roles, notes)
and loops.csv (furthest_round, outcome, why) are kept. A row the script no longer
finds (say, after you fix a name in config) is removed unless you typed into it.

Needs Python 3.11+ and nothing else.
"""

from __future__ import annotations

import argparse
import csv
import json
import mailbox
import re
import sys
import tomllib
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from email.header import decode_header, make_header
from email.utils import parseaddr, parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Senders that are never the company itself: mail providers, job boards,
# applicant-tracking systems (ATS), and scheduling tools.
BUILTIN_NOISE_DOMAINS = {
    "gmail.com", "google.com", "googlemail.com", "calendar-notification.google.com",
    "linkedin.com", "indeed.com", "wellfound.com", "glassdoor.com",
    "greenhouse.io", "greenhouse-mail.io", "us.greenhouse-mail.io",
    "lever.co", "hire.lever.co", "ashbyhq.com", "workablemail.com",
    "smartrecruiters.com", "myworkday.com", "applytojob.com", "rippling.com",
    "goodtime.io", "modernloop.io", "calendly.com", "vimcal.com",
    "coderpad.io", "hackerrank.com", "codesignal.com",
}

SUBJECT_COMPANY = [
    r"thank you for (?:your )?(?:interest in|applying to)\s+(.+?)[!?.]*$",
    r"thanks for applying(?: to)?\s+(.+?)[!?.]*$",
    r"we received your application(?: to| for)?\s+(.+?)[!?.]*$",
    r"your application to\s+(.+?)[!?.]*$",
    r"your offer from\s+(.+?)[!?.]*$",
    r"(?:upcoming )?interview(?:s)?\s+(?:with|@|at)\s+(.+?)(?:\s+@|\s*[!?.(:]\s|\s*[!?.(]|$)",
    r"next steps with\s+(.+?)(?:\s*:\s|[!?.]*$)",
    r"intro call with\s+(.+?)[!?.]*$",
    r"assessment from\s+(.+?)[!?.]*$",
]
SUBJECT_COMPANY = [re.compile(p, re.I) for p in SUBJECT_COMPANY]

APPLICATION = re.compile(
    r"thank you for (?:your )?(?:interest|applying)|thanks for applying|"
    r"we received your application|application (?:has been )?received|application submitted",
    re.I,
)
REJECTION = re.compile(
    r"\bunfortunately\b|\bnot moving forward\b|\bother candidates\b|\bwill not be moving\b|"
    r"\bwon't be moving\b|\bposition has been filled\b|\bno longer under consideration\b|"
    r"\bnot selected\b|\bregret to (?:inform|say)\b",
    re.I,
)
INTERVIEW = re.compile(
    r"\binterview\b|\bphone screen\b|\brecruiter screen\b|\bintro call\b|\bonsite\b|"
    r"\btechnical screen\b|\bcoding\b|\btake[- ]home\b|\bnext steps with\b|"
    r"\bschedule (?:a |your )?(?:call|interview|screen)\b|\bfinal round\b|\boffer\b",
    re.I,
)
CANCELED = re.compile(r"^canceled event:|^cancelled event:|\bhas been cancel+ed\b", re.I)
WITHDREW = re.compile(
    r"\bwithdraw\b|\bwithdrawing\b|\baccepted another offer\b|\bno longer interested\b|"
    r"\bpull my application\b",
    re.I,
)

# The 5-step ladder. Checked from the top down; the first match wins.
LADDER = ["", "recruiter", "hiring manager", "technical", "onsite/final", "offer"]
ROUND_PATTERNS = [
    (5, re.compile(r"\boffer letter\b|\bextend(?:ing)? you an offer\b|\bpleased to offer\b|\byour offer\b", re.I)),
    (4, re.compile(r"\bonsite\b|\bon-site\b|\bfinal round\b|\bfinal interview\b|\bpanel\b", re.I)),
    (3, re.compile(r"\btechnical\b|\bcoding\b|\btake[- ]home\b|\bpair(?:ing| programming)\b|"
                   r"\bsystem design\b|\bassessment\b|\bdebugging\b", re.I)),
    (2, re.compile(r"\bhiring manager\b|\bengineering manager\b", re.I)),
    (1, re.compile(r".", re.S)),  # any other interview email = at least a recruiter call
]

TRACKER_FIELDS = [
    "company", "stage", "applications_est", "emails", "first_seen", "last_seen",
    "roles", "folder", "notes",
]
TRACKER_HAND = {"roles", "notes"}

LOOP_FIELDS = [
    "company", "round_guess", "outcome_guess", "confidence", "flags", "evidence",
    "furthest_round", "outcome", "why",
]
LOOP_HAND = {"furthest_round", "outcome", "why"}
OUTCOMES = ["offer", "rejected", "withdrew", "ghosted", "unknown"]


# ---------- config ----------

@dataclass
class Config:
    email: str
    name: str
    mbox: Path
    out: Path
    ghost_days: int
    domains: dict[str, str]
    aliases: dict[str, str]
    noise_domains: set[str]
    noise_names: set[str]


def load_config(path: Path) -> Config:
    raw = tomllib.loads(path.read_text())
    you = raw.get("you", {})
    noise = raw.get("noise", {})
    return Config(
        email=you.get("email", "").lower(),
        name=you.get("name", ""),
        mbox=ROOT / raw.get("gmail", {}).get("mbox", "data/emails/raw/extracted/job hunt.mbox"),
        out=ROOT / raw.get("output", {}).get("dir", "data"),
        ghost_days=int(raw.get("ghosting", {}).get("days", 30)),
        domains={k.lower(): v for k, v in raw.get("domains", {}).items()},
        aliases=dict(raw.get("aliases", {})),
        noise_domains=BUILTIN_NOISE_DOMAINS | {d.lower() for d in noise.get("domains", [])},
        noise_names={n.lower() for n in noise.get("names", [])},
    )


# ---------- parsing one email ----------

def header(msg, key: str) -> str:
    h = msg.get(key)
    if not h:
        return ""
    try:
        return str(make_header(decode_header(h)))
    except Exception:
        return str(h)


def body_text(msg) -> str:
    try:
        parts = msg.walk() if msg.is_multipart() else [msg]
        out = []
        for part in parts:
            if part.get_content_type() == "text/plain":
                payload = part.get_payload(decode=True) or b""
                out.append(payload.decode(part.get_content_charset() or "utf-8", errors="replace"))
        return "\n".join(out)[:6000]
    except Exception:
        return ""


def domain_of(addr: str) -> str:
    m = re.search(r"@([\w.-]+)", addr.lower())
    return m.group(1) if m else ""


def from_domain(domain: str, cfg: Config) -> str | None:
    if not domain or domain in cfg.noise_domains:
        return None
    if domain in cfg.domains:
        return cfg.domains[domain]
    label = domain.split(".")[0]
    return label.replace("-", " ").title() if len(label) > 2 else None


def clean(name: str) -> str:
    name = re.sub(r"\s+", " ", name.strip().strip("\"'"))
    name = re.sub(r"\s*[!?.]+$", "", name)
    return re.sub(r"\s*\(via .*?\)$", "", name, flags=re.I)


def find_company(subject: str, addr_field: str, cfg: Config) -> str | None:
    subject = re.sub(r"^(?:re|fwd?):\s*", "", subject, flags=re.I)
    subject = re.sub(r"^(?:invitation|updated invitation|canceled event|cancelled event):\s*", "", subject, flags=re.I)
    for rx in SUBJECT_COMPANY:
        m = rx.search(subject)
        if m:
            return clean(m.group(1))
    _, addr = parseaddr(addr_field)
    return from_domain(domain_of(addr or addr_field), cfg)


def normalize(name: str | None, cfg: Config) -> str | None:
    if not name:
        return None
    if name in cfg.aliases:
        name = cfg.aliases[name] or None
    if not name or len(name) < 2:
        return None
    if name.lower() in cfg.noise_names or (cfg.name and name.lower() == cfg.name.lower()):
        return None
    return name


def tags_for(subject: str, body: str, from_you: bool) -> set[str]:
    text = f"{subject}\n{body[:3000]}"
    tags = set()
    if APPLICATION.search(text):
        tags.add("application")
    if REJECTION.search(text):
        tags.add("rejection")
    if INTERVIEW.search(text) or re.match(r"invitation:", subject, re.I):
        tags.add("interview")
    if CANCELED.search(subject):
        tags.add("canceled")
    if from_you and WITHDREW.search(text):
        tags.add("withdrew")
    return tags


def round_of(subject: str, body: str) -> int:
    text = f"{subject}\n{body[:3000]}"
    for level, rx in ROUND_PATTERNS:
        if rx.search(text):
            return level
    return 1


# ---------- per-company rollup ----------

@dataclass
class Msg:
    day: str
    subject: str
    from_you: bool
    tags: set[str]
    level: int  # 0 if not an interview email


@dataclass
class Company:
    name: str
    msgs: list[Msg] = field(default_factory=list)

    def count(self, tag: str) -> int:
        return sum(1 for m in self.msgs if tag in m.tags)

    @property
    def first_seen(self) -> str:
        return min((m.day for m in self.msgs if m.day), default="")

    @property
    def last_seen(self) -> str:
        return max((m.day for m in self.msgs if m.day), default="")


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "unknown"


def parse_mbox(cfg: Config) -> tuple[dict[str, Company], dict]:
    companies: dict[str, Company] = {}
    total = unassigned = 0
    latest = ""
    for msg in mailbox.mbox(str(cfg.mbox)):
        total += 1
        subject = header(msg, "Subject")
        frm = header(msg, "From")
        to = header(msg, "To")
        try:
            day = parsedate_to_datetime(msg.get("Date") or "").date().isoformat()
        except Exception:
            day = ""
        latest = max(latest, day)
        from_you = bool(cfg.email) and cfg.email in frm.lower()
        name = normalize(find_company(subject, to if from_you else frm, cfg), cfg)
        if not name:
            unassigned += 1
            continue
        body = body_text(msg)
        tags = tags_for(subject, body, from_you)
        # Your own emails and application confirmations are not proof of a round.
        is_interview = "interview" in tags and "application" not in tags and not from_you
        level = round_of(subject, body) if is_interview else 0
        if level == 5 and "rejection" in tags:  # "we won't be extending an offer"
            level = 1
        companies.setdefault(name, Company(name)).msgs.append(
            Msg(day, subject[:140], from_you, tags, level)
        )
    meta = {"total_messages": total, "unassigned_messages": unassigned, "latest_email": latest}
    return companies, meta


def stage_of(c: Company) -> str:
    if any(m.level == 5 for m in c.msgs):
        return "offer"
    if c.count("withdrew"):
        return "withdrew"
    interviewed, rejected = c.count("interview") > 0, c.count("rejection") > 0
    if interviewed and rejected:
        return "interviewed_then_rejected"
    if interviewed:
        return "interviewing_or_open"
    if rejected:
        return "rejected_no_interview"
    if c.count("application"):
        return "applied_no_response"
    return "other"


def applications_est(n: int) -> int:
    # ATS systems often send 2-3 confirmations per real application.
    if n <= 1:
        return 1
    return max(1, round(n / 2)) if n <= 3 else min(3, round(n / 3))


def loop_guess(c: Company, latest: str, ghost_days: int) -> dict | None:
    """First-pass loop depth from email alone. A person reviews this."""
    interviews = sorted((m for m in c.msgs if m.level), key=lambda m: m.day)
    canceled = [m for m in c.msgs if "canceled" in m.tags]
    if not interviews:
        return None
    level = max(m.level for m in interviews)
    last_iv = interviews[-1].day
    flags, evidence = [], []
    top = [m for m in interviews if m.level == level]
    evidence.append(f"{top[-1].day} {top[-1].subject}")

    outcome, confidence = "unknown", "low"
    rejections = [m for m in c.msgs if "rejection" in m.tags and m.day >= last_iv]
    withdrawals = [m for m in c.msgs if "withdrew" in m.tags]
    later = [m for m in c.msgs if m.day > top[-1].day]

    if level == 5:
        outcome, confidence = "offer", "high"
    elif canceled and level == 1 and max(m.day for m in canceled) >= last_iv:
        outcome, confidence = "withdrew", "medium"
        flags.append("canceled before the loop: not an interview")
        evidence.append(f"{canceled[-1].day} {canceled[-1].subject}")
    elif withdrawals:
        outcome, confidence = "withdrew", "high"
        evidence.append(f"{withdrawals[-1].day} {withdrawals[-1].subject}")
    elif rejections:
        outcome, confidence = "rejected", "high"
        evidence.append(f"{rejections[-1].day} {rejections[-1].subject}")
    elif latest and c.last_seen and (date.fromisoformat(latest) - date.fromisoformat(c.last_seen)).days > ghost_days:
        outcome, confidence = "ghosted", "medium"

    if not later and outcome in ("ghosted", "unknown"):
        flags.append("last email was an invite: check the call happened")
        confidence = "low"
    return {
        "company": c.name,
        "round_guess": LADDER[level],
        "outcome_guess": outcome,
        "confidence": confidence,
        "flags": "; ".join(flags),
        "evidence": " | ".join(dict.fromkeys(evidence)),
    }


# ---------- writers ----------

def read_csv(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as f:
        return {r["company"]: r for r in csv.DictReader(f)}


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def md_cell(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def write_by_company(companies: dict[str, Company], out: Path) -> None:
    d = out / "emails" / "by-company"
    d.mkdir(parents=True, exist_ok=True)
    for old in d.glob("*.md"):  # rebuilt from scratch, so renamed companies don't leave stale files
        if "Generated by `scripts/run_all.py`" in old.read_text():
            old.unlink()
    for c in companies.values():
        lines = [
            f"# {c.name}: emails",
            "",
            "Generated by `scripts/run_all.py`. Do not edit; it is rewritten each run.",
            "",
            "| Date | From | Subject | Tags | Round |",
            "|---|---|---|---|---|",
        ]
        for m in sorted(c.msgs, key=lambda m: m.day):
            lines.append(
                f"| {m.day} | {'you' if m.from_you else 'them'} | {md_cell(m.subject)} | "
                f"{', '.join(sorted(m.tags))} | {LADDER[m.level]} |"
            )
        (d / f"{slug(c.name)}.md").write_text("\n".join(lines) + "\n")


def write_tracker(applied: list[Company], out: Path) -> None:
    path = out / "tracker.csv"
    old = read_csv(path)
    rows = []
    for c in applied:
        folder = out / "companies" / slug(c.name)
        row = {
            "company": c.name,
            "stage": stage_of(c),
            "applications_est": applications_est(c.count("application")),
            "emails": len(c.msgs),
            "first_seen": c.first_seen,
            "last_seen": c.last_seen,
            "roles": "",
            "folder": f"companies/{slug(c.name)}/" if folder.is_dir() else "",
            "notes": "",
        }
        for k in TRACKER_HAND:
            if old.get(c.name, {}).get(k):
                row[k] = old[c.name][k]
        rows.append(row)
    known = {r["company"] for r in rows}
    # Keep a row the script no longer finds only if you typed something into it.
    rows += [r for name, r in old.items() if name not in known and any(r.get(k) for k in TRACKER_HAND)]
    rows.sort(key=lambda r: r["company"].lower())
    write_csv(path, TRACKER_FIELDS, rows)


def write_loops(guesses: list[dict], out: Path) -> list[dict]:
    path = out / "loops.csv"
    old = read_csv(path)
    rows = []
    for g in guesses:
        row = {**g, "furthest_round": "", "outcome": "", "why": ""}
        for k in LOOP_HAND:
            if old.get(g["company"], {}).get(k):
                row[k] = old[g["company"]][k]
        rows.append(row)
    known = {r["company"] for r in rows}
    rows += [r for name, r in old.items() if name not in known and any(r.get(k) for k in LOOP_HAND)]
    rows.sort(key=lambda r: r["company"].lower())
    write_csv(path, LOOP_FIELDS, rows)
    return rows


def final(row: dict, key: str) -> str:
    """Your hand-filled value wins over the script's guess."""
    return row.get(key) or row.get(f"{'round' if key == 'furthest_round' else key}_guess", "")


def funnel(applied_count: int, loops: list[dict]) -> dict:
    real = [r for r in loops if final(r, "furthest_round") in LADDER[1:]]
    real = [r for r in real if "canceled before the loop" not in r.get("flags", "") or r.get("furthest_round")]
    depth = [LADDER.index(final(r, "furthest_round")) for r in real]
    return {
        "companies_applied": applied_count,
        "had_a_real_interview": len(real),
        "got_past_recruiter": sum(d >= 2 for d in depth),
        "reached_technical": sum(d >= 3 for d in depth),
        "reached_onsite_or_final": sum(d >= 4 for d in depth),
        "offer": sum(d >= 5 for d in depth),
        "outcomes": dict(Counter(final(r, "outcome") for r in loops)),
        "canceled_before_loop": sum("canceled before the loop" in r.get("flags", "") for r in loops),
    }


def write_loops_md(f: dict, loops: list[dict], out: Path) -> None:
    by_round: dict[str, list[str]] = {}
    real = [r for r in loops if "canceled before the loop" not in r.get("flags", "") or r.get("furthest_round")]
    for r in real:
        by_round.setdefault(final(r, "furthest_round"), []).append(r["company"])
    rejected_at = Counter(final(r, "furthest_round") for r in real if final(r, "outcome") == "rejected")
    review = [r for r in loops if not r.get("outcome") and (r["confidence"] != "high" or r["flags"])]

    lines = [
        "# How far each loop got",
        "",
        "Built by `scripts/run_all.py` from your email plus anything you typed into the",
        "`furthest_round` / `outcome` columns of `loops.csv`. Your typed values win.",
        "",
        "## Funnel",
        "",
        "| Step | Companies |",
        "|---|---|",
        f"| Applied | {f['companies_applied']} |",
        f"| Had a real interview | {f['had_a_real_interview']} |",
        f"| Got past the recruiter | {f['got_past_recruiter']} |",
        f"| Reached a technical round | {f['reached_technical']} |",
        f"| Reached an onsite / final round | {f['reached_onsite_or_final']} |",
        f"| Offer | {f['offer']} |",
        "",
        "## Furthest round",
        "",
        "| Furthest round | Companies |",
        "|---|---|",
    ]
    for rnd in reversed(LADDER[1:]):
        if by_round.get(rnd):
            lines.append(f"| {rnd} | {', '.join(sorted(by_round[rnd]))} |")
    lines += ["", "## How loops ended", "", "| Outcome | Count |", "|---|---|"]
    for o in OUTCOMES:
        if f["outcomes"].get(o):
            lines.append(f"| {o} | {f['outcomes'][o]} |")
    if f["canceled_before_loop"]:
        lines.append("")
        lines.append(f"{f['canceled_before_loop']} call(s) were canceled before the loop started. "
                     "They count as withdrew, not as interviews.")
    if rejected_at:
        lines += ["", "## Rejections by round", "", "| Round | Rejected there |", "|---|---|"]
        for rnd in LADDER[1:]:
            if rejected_at.get(rnd):
                lines.append(f"| {rnd} | {rejected_at[rnd]} |")
    lines += ["", "## Check these by hand", ""]
    if review:
        lines += ["| Company | Guess | Why to check |", "|---|---|---|"]
        for r in review:
            lines.append(f"| {r['company']} | {r['round_guess']}, {r['outcome_guess']} ({r['confidence']}) | "
                         f"{r['flags'] or 'medium/low confidence'} |")
    else:
        lines.append("Nothing flagged.")
    (out / "loops.md").write_text("\n".join(lines) + "\n")


# ---------- main ----------

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--config", default=str(ROOT / "scripts" / "config.toml"))
    p.add_argument("--mbox", help="override [gmail].mbox")
    p.add_argument("--out", help="override [output].dir")
    args = p.parse_args(argv)

    cfg_path = Path(args.config)
    if not cfg_path.exists():
        print(f"No config at {cfg_path}.\nRun: cp scripts/config.example.toml scripts/config.toml", file=sys.stderr)
        return 1
    cfg = load_config(cfg_path)
    if args.mbox:
        cfg.mbox = Path(args.mbox).resolve()
    if args.out:
        cfg.out = Path(args.out).resolve()
    if not cfg.mbox.exists():
        print(f"No mbox at {cfg.mbox}.\nSee docs/analyze-your-email.md, step 2.", file=sys.stderr)
        return 1

    print(f"1/4 Reading {cfg.mbox.name} ...")
    companies, meta = parse_mbox(cfg)
    applied = [c for c in companies.values() if stage_of(c) != "other"]

    print("2/4 Writing per-company email tables ...")
    write_by_company(companies, cfg.out)

    print("3/4 Updating tracker.csv ...")
    write_tracker(applied, cfg.out)

    print("4/4 Guessing loop depth (loops.csv, loops.md) ...")
    guesses = [g for c in applied if (g := loop_guess(c, meta["latest_email"], cfg.ghost_days))]
    loops = write_loops(guesses, cfg.out)
    f = funnel(len(applied), loops)
    write_loops_md(f, loops, cfg.out)

    analysis = cfg.out / "emails" / "analysis"
    analysis.mkdir(parents=True, exist_ok=True)
    summary = {**meta, "companies_found": len(companies), **f}
    (analysis / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    write_csv(
        analysis / "companies.csv",
        ["company", "stage", "emails", "application_emails", "interview_emails", "rejection_emails",
         "first_seen", "last_seen"],
        [{"company": c.name, "stage": stage_of(c), "emails": len(c.msgs),
          "application_emails": c.count("application"), "interview_emails": c.count("interview"),
          "rejection_emails": c.count("rejection"), "first_seen": c.first_seen, "last_seen": c.last_seen}
         for c in sorted(companies.values(), key=lambda c: c.name.lower())],
    )

    rel = cfg.out.relative_to(ROOT) if cfg.out.is_relative_to(ROOT) else cfg.out
    print()
    print(f"Emails read: {meta['total_messages']}  (no company found: {meta['unassigned_messages']})")
    print(f"Applied: {f['companies_applied']} -> interviewed: {f['had_a_real_interview']} -> "
          f"past recruiter: {f['got_past_recruiter']} -> technical: {f['reached_technical']} -> "
          f"onsite/final: {f['reached_onsite_or_final']} -> offer: {f['offer']}")
    print(f"Next: open {rel}/loops.md and check the 'Check these by hand' table.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
