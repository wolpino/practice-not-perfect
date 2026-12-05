# Stakeholder Health: hiring-manager call sheet

> **Already used:** see [notes.md](notes.md#hiring-manager-bertram-gale-2026-08-18).

**Use this on the call** (Bertram Gale, 2026-08-18, 45 min). [Hub](README.md) · [JD](jd.md) · [notes](notes.md)

Bertram runs Scheduling Platform. Katya says he was a high-school teacher before engineering and **asks "why" until you hit bedrock**. He reads take-home write-ups closely. Slow down. Answer the question he asked.

Pause. Say **I** when I did it.

---
## 30-SECOND MODEL
- 6 engineers on Scheduling Platform + Bertram. Hiring 1 senior (Katya).
- They own **booking, waitlist, reminders**.
- Known pain (Katya): **double-bookings during busy hours** at multi-clinician practices.
- Next rounds: **The Powerless Round** (live coding, no AI) → **The Trials** (take-home) → **Library Session** (design with the team).

## OPEN
"Katya said you own booking, waitlist, and reminders. Is that still the right picture?"

## INTRO (~90s)
Same as the recruiter call, but lead with **the shift scheduler** and add one technical detail:
"…I pushed the no-overlap rule down into Postgres with an exclusion constraint, so even a buggy client couldn't double-book."
End: "Want me to go deeper on any of that?"

## WHY STAKEHOLDER HEALTH
"Katya told me your hardest bugs are double-bookings at busy practices. That's exactly the problem I spent a year on. I'd like to work on it where a mistake costs a patient visit, not a truck roll."
**One line:** "I want to fix this problem where it matters more."

## EXPECT THE "WHY" LADDER
| He asks | Go one level deeper |
|---|---|
| Why a DB constraint? | Clients were many; the DB is the one place everyone goes through. |
| Why not a lock in the app? | Two services wrote bookings. A lock in one doesn't protect the other. |
| Why does that matter? | A double-booking means someone loses their trip. Trust in the tool dies fast. |

## STORY 1: Shift scheduler (lead)
| Goal | Mess | I did | Numbers |
|---|---|---|---|
| Replace the spreadsheet | Weekly double-bookings | Interviews, DB constraint, React calendar, parallel run | ~300 users · ~90% fewer |
**So what:** it's their core problem.

## STORY 2: Pager noise
| Goal | Mess | I did | Numbers |
|---|---|---|---|
| Trustworthy on-call | ~40 pages/week | Tagged, cut with 3 teams, runbook rule | 40 → 6 |
**So what:** shows judgment when I don't own something.

## STORY 3: Parallel-run launch (backup for "how do you ship risky changes?")
Ran the scheduler beside the spreadsheet for two weeks and compared every day's bookings before switching.

## IF ASKED
| Q | A |
|---|---|
| Why looking? | Layoff in March, whole team. |
| Weakness | "I over-prepare written docs. I now set a timebox and share a draft at 60%." |
| Salary | Already discussed with Katya. "Katya and I covered it. Happy to stay in that range." |
| Healthcare | "None yet. How often does the team talk to clinic staff?" |

## ASK BERTRAM (pick 3)
1. What would you want me to have done by month three?
2. Where do the double-bookings come from today: the app, integrations, or people?
3. How do you give feedback to the team?
4. What do you look for in The Trials write-up?

## DON'T
- Don't answer a different question than the one he asked.
- Don't rush to fill silence. He's thinking.
