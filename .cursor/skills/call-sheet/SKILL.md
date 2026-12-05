---
name: call-sheet
description: Write an interview call sheet (a one-page sticky to keep open during a recruiter, hiring-manager, technical, or founder call) in a practice-not-perfect job-search repo. Use when the user says "prep me for X", "make a call sheet", or "I have an interview with X".
---
<!-- Generated from plugin/skills/call-sheet/SKILL.md by scripts/sync_cursor.py. Do not edit. -->

# Call sheet

A call sheet is the page the user keeps open **during** a call. It is not a study guide.
Short lines. Bold key words. Tables. They read it mid-sentence, while nervous.

Layout this skill expects (from the practice-not-perfect template):

| What | Where |
|---|---|
| Company hub | `data/companies/<slug>/README.md` |
| Earlier notes | `data/companies/<slug>/notes.md` |
| Job description | `data/companies/<slug>/jd.md` or a link in the hub |
| Fixed facts about the user | `prep/standing-lines.md` |
| Intro, stories, gap answer | `prep/intro.md`, `prep/stories/`, `prep/why-leave-and-gap.md` |
| Questions | `prep/questions-to-ask.md`, `prep/questions-youll-get.md` |
| The format | `prep/call-sheet-format.md` |
| Worked example | `data/companies/_example-stakeholder-health/` |

If `prep/` is still blank templates, say so. Write the sheet anyway, and put `[fill in]` where the user's own facts go. Never invent their facts.

## Step 1: Gather (before writing)

Read in this order:

1. The hub, then `notes.md` from earlier rounds. **What they already said in earlier rounds is binding.** Keep numbers, stack claims, and salary answers consistent.
2. The JD. If there is no public posting, say so in the header and use the recruiter's pitch instead. Don't borrow a different posting from the same company.
3. Company facts: the company site plus 1–2 news or funding sources. Where the recruiter and the public record disagree, put it in ASK. Don't correct the recruiter.
4. `prep/standing-lines.md` and the story cards. **Use only their numbers.**
5. The interviewer, if named: their role and what they did before.

Unknown round type, interviewer, or time? Write the sheet anyway and list the unknowns at the top. Ask at most one question, and only if the round type changes everything (coding vs conversation).

## Step 2: Pick stories

- Recruiter: **2 stories + 1 backup**.
- Hiring manager: **3 + backups**.
- Order them by what the JD and the recruiter emphasized.
- One "So what:" line per story: why it fits **this** company.

## Step 3: Write `data/companies/<slug>/<slug>-<round>-call-sheet.md`

`<round>` is `recruiter`, `hm`, `technical`, `final`, or the interviewer's first name.
Follow `prep/call-sheet-format.md`. Drop sections that don't apply. Copy the voice of the example in `_example-stakeholder-health/`, not just its headings.

## Step 4: Wire it in

1. Add a **Call sheet:** link near the top of the hub.
2. If the repo has a live-loop page (`prep/live.md`), link the sheet from the company's row.

## Step 5: Check, then reply

- Every number matches a story card or an earlier `notes.md`.
- Nothing from the DON'T list shows up elsewhere in the sheet.
- No invented team size, salary, headcount, or process details. Unknown means it goes in ASK.
- Reply with: the path, the story order, the 2–3 things to say no matter what, and any unknowns. Keep it short.

After the call, use the `file-interview-notes` skill. It marks the sheet **Already used** and writes the notes.
