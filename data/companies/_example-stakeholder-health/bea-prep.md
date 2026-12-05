# Bea's prep (filled-in example)

> Made-up candidate. This shows what `prep/` looks like once it's filled in.
> In a real repo, these sections are separate files: `prep/standing-lines.md`, `prep/intro.md`, `prep/stories/*.md`, `prep/why-leave-and-gap.md`.

## Standing lines

| Topic | Bea's line |
|---|---|
| Title | Full-stack engineer |
| Years | **6** (say 6) |
| Last role | Initiative Labs, Software Engineer → Senior Software Engineer, 4 years. Before that, 2 years at a small web agency. |
| Why looking | "Initiative Labs laid off most of engineering in March, including my whole platform team." |
| Gap | "Since then I've built a small open-source library for catching calendar conflicts, taken a distributed-systems course, and been picky about the next role." |
| Stack | TypeScript, React, Python, FastAPI, Postgres, Redis, AWS, Terraform, Playwright |
| Want next | Product team of 5–10, a real user I can talk to, remote |
| Salary approach | Let them say a number first. If pushed: "I'm targeting the top half of your posted range." Never a single number. |
| Start date | Two weeks after a signed offer |
| AI tools | Uses an AI assistant in the editor. Reads every line before committing. Writes the tests herself. |

**Never say:** anything about Initiative Labs' leadership or the layoff decision.

## Intro, 30 seconds

> I'm a full-stack engineer with six years of experience, most recently four years at Initiative Labs on the platform team. I built the scheduling tool our field teams used every day and cut double-bookings by about 90%. I'm looking for a product team where correctness really matters to the user, which is why clinic scheduling caught my eye.

## Story 1: Shift scheduler (Initiative Labs)

**Use for:** ownership, correctness, built from zero, working with users.
**Numbers:** ~300 field staff · double-bookings down ~90% in two months · 4-person team.

- **S:** Field teams booked shifts in a shared spreadsheet. Two people grabbed the same slot several times a week.
- **T:** I owned the replacement, from design to launch.
- **A:** Interviewed 6 dispatchers. Used Postgres exclusion constraints so the database itself rejects overlapping bookings. Built the React calendar. Ran it beside the spreadsheet for two weeks before switching.
- **R:** Double-bookings dropped about 90% in two months. Dispatchers stopped keeping their own backup sheet.

## Story 2: Pager noise (Initiative Labs)

**Use for:** production incident, on-call, influencing without authority.
**Numbers:** ~40 pages a week → 6 · 3 teams.

- **S:** Our on-call got ~40 pages a week. Most needed no action. People stopped trusting the pager.
- **T:** Nobody owned alerting. I volunteered.
- **A:** Tagged two months of pages as "acted on" or "ignored". Deleted or downgraded the ignored ones with each owning team. Wrote a one-page rule: every page needs a runbook link.
- **R:** ~6 pages a week. Mean time to acknowledge dropped by half. The runbook rule became team policy.

## Gap and layoff

> **Why looking:** "Initiative Labs laid off most of engineering in March, including my whole team."
> **Since then:** "I built a small open-source calendar-conflict library and took a distributed-systems course. I've been picky about what's next."
> Then ask: "What does the team's on-call look like?"
