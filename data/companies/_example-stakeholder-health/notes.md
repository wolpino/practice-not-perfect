# Stakeholder Health: interview notes

> Made-up example. Shows the notes file after a full loop.

- Applied 2026-08-04 · Senior Full-Stack Engineer · **Status:** offer accepted 2026-09-10. Loop closed.
- [Hub](README.md) · Call sheets: [recruiter](stakeholder-health-recruiter-call-sheet.md), [hiring manager](stakeholder-health-hm-call-sheet.md)

## Recruiter (Katya, 2026-08-12)

### What they said
- New headcount, not a backfill. The team is 6 engineers + Bertram.
- Remote, US time zones.
- Pain point: double-bookings at busy multi-clinician practices.
- Asked my salary expectations **in the first five minutes**.

### What I said
- Intro as planned. Led with the shift scheduler.
- Salary: asked for the range first. She pointed me to the posted range. I said "top half of the posted range."
- Layoff: one line. She moved on.

### Their process
Recruiter → Bertram (HM) → The Powerless Round → The Trials → Library Session. About 4 weeks total.

### What I missed or wasn't asked
- Didn't ask about on-call pay or rotation size.

### Use next round
- "Double-bookings at busy practices" is the phrase. Use it with Bertram.

### Next steps
Katya books Bertram for next week.

## Hiring manager (Bertram Gale, 2026-08-18)

### What they said
- Wants someone to own booking correctness end to end.
- Month-three goal: double-booking rate down measurably, with a dashboard to prove it.
- Gives feedback in writing, weekly.

### What I said
- Shift scheduler + exclusion constraint. He went three "whys" deep, as Katya warned.
- Weakness: over-preparing docs; I timebox now.

### Their process
Confirmed The Powerless Round is 60 min with Juniper Rosewood. Plain editor. No AI, no autocomplete.

### What I missed or wasn't asked
- Didn't ask about the team's tech debt.

### Use next round
- He cares about **written** reasoning. Write The Trials notes carefully.

### Next steps
Katya schedules The Powerless Round.

## The Powerless Round (Juniper Rosewood, 2026-08-24)

### What they said
- Problem: given existing appointments and a new request, return the free slots for a clinician. Then: handle two clinicians sharing one room.
- Juniper cared about talking through edge cases more than finishing.

### What I said
- Sorted intervals and merged them. Talked through same-start-time and back-to-back cases before coding.
- Finished part 1. Got halfway through the shared-room extension and described the rest.

### What I missed
- Forgot to mention time zones until Juniper asked. Next time: say "time zones?" in the first 2 minutes.

### Next steps
Passed. The Trials (take-home) arrives this week.

## The Trials (take-home, review with Lupe + Leander Harper, 2026-09-02)

Review moved from 2026-08-28 because Lupe doesn't schedule on full moons.

### The take-home (three parts, ~3 hours)
1. Fix a double-booking bug. (A race between two booking requests.)
2. Add a waitlist endpoint.
3. Write up what I'd do with another week.

### What they said in review
- Lupe liked that I wrote a failing test before the fix.
- Leander asked what happens if the reminder service is down. ("What breaks at 2am?")

### What I said
- Fixed the race with a DB constraint plus a retry. Explained why an app-level lock wasn't enough.
- Next-week list: an idempotency key on booking, a dashboard of double-booking rate.

### Use next round
- Leander will be in the Library Session. Have a failure-mode answer for every box I draw.

### Next steps
Final round: Library Session.

## Library Session (Juniper, Leander, Cornelia, Thorne, 2026-09-08)

### What they said
- Prompt: design waitlist auto-fill for canceled appointments across 200 clinics.
- Cornelia: front-desk staff must be able to override anything.
- Thorne (bar raiser, came from a competitor) pushed hard: "Why not just text everyone on the waitlist at once?"

### What I said
- Started with users and scale. Drew booking service → waitlist queue → notifier.
- Answered Thorne: texting everyone causes a race and angry patients; offer the slot to one person at a time with a short hold.
- Leander's failure modes: the notifier down → slots stay held → hold expires → next person.

### What I missed
- Didn't cover how the front desk sees a hold in progress. Cornelia brought it up herself.

### Next steps
Katya will call within a week.

## Offer (Katya, 2026-09-09)

- Verbal on the phone, letter by email the same day.
- Asked for 24 hours. Accepted 2026-09-10.
- Withdrew from my other active loop the next day.

## Loop-depth row

| furthest_round | outcome | why |
|---|---|---|
| offer | offer | offer email 2026-09-09; accepted 2026-09-10 |
