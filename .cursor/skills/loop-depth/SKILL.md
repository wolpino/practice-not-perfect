---
name: loop-depth
description: Measure how far each interview loop got (recruiter, hiring manager, technical, onsite/final, offer) and how it ended, from job-search email plus notes, in a practice-not-perfect repo. Use when the user asks "how far did my loops get", "where am I getting rejected", "analyze my job search", "funnel", or wants a loop-depth table.
---
<!-- Generated from plugin/skills/loop-depth/SKILL.md by scripts/sync_cursor.py. Do not edit. -->

# Loop depth

Goal: one honest row per company that had a real interview. The row says how far the loop got and how it ended.
The script makes a first guess from email. **You** review it with the rules below, and the user settles anything you can't.

## Step 1: Run the script

```bash
python3 scripts/run_all.py
```

No `scripts/config.toml`? Walk the user through `docs/analyze-your-email.md` first.
Want to try it on fake data first? Use `--config examples/config.sample.toml`.

It writes `data/loops.csv` (the guesses, plus empty columns for final answers) and `data/loops.md` (tables).

## Step 2: The ladder (furthest round)

| Step | Round | Counts when |
|---|---|---|
| 1 | recruiter | A screening call with a recruiter or talent person **happened** |
| 2 | hiring manager | A call with the hiring or engineering manager happened |
| 3 | technical | Online assessment, take-home, live coding, pairing, debugging, or system design screen |
| 4 | onsite/final | A multi-interview loop, a final round, or a final panel |
| 5 | offer | An offer arrived, verbal or written |

Companies name rounds creatively ("The Powerless Round", "Library Session"). Map them onto this ladder by what happens in them, not by the name.

## Step 3: Outcome

Exactly one per row:

| Outcome | Means |
|---|---|
| offer | They made an offer (accepted or not) |
| rejected | They said no |
| withdrew | The user stopped it, including calls canceled **before** the loop started |
| ghosted | They went silent after an interview and never closed the loop |
| unknown | Not enough evidence. Ask the user. |

## Step 4: Noise rules (check every row)

| Noise | What to do |
|---|---|
| **Subject-fragment names**: "Quick question", "Following up", "<Company> - <job title>" | Not a company. Fix it with `[aliases]` in `scripts/config.toml`, then re-run. |
| **Wrong company**: a recruiting agency's domain, or one company's mail filed under another name | Map it with `[domains]`, or drop it with `[noise]`. Agency calls about a role don't count as interviews with the company. |
| **Application-only emails**: confirmations or rejections, no call | Not a loop. It stays a tracker row only. |
| **Canceled before the loop**: a call was booked, then canceled before it happened | Outcome **withdrew**. Do **not** count it as an interview. |
| **Invite with no sign the call happened** | Run the confirmation check (Step 5). |
| **Notes that aren't interview notes** (application answers, notes from an older search) | They don't prove a round happened. |

## Step 5: Confirmation check

An invite is not an interview. Count a round only when something shows it happened:

- a later email from the company (next steps, a thank-you, a rejection that mentions the round),
- a notes file for that round in `data/companies/<slug>/notes.md`, or
- the user says so.

The script flags rows whose last email was an invite: "check the call happened". Ask the user about each one, in one batched question.

## Step 6: Fill in final answers

In `data/loops.csv`, fill these columns for each row you reviewed:

| Column | Value |
|---|---|
| `furthest_round` | One of: recruiter, hiring manager, technical, onsite/final, offer |
| `outcome` | One of: offer, rejected, withdrew, ghosted, unknown |
| `why` | One short clause: the evidence, or "user confirmed" |

Re-run the script. Filled-in values win over guesses and survive future runs. `data/loops.md` rebuilds from them.

## Step 7: Report

Reply with the funnel line, the furthest-round table, the outcome counts, and **where most rejections happened**. Then list what's still unknown.
Keep the tone neutral. This is data, not a grade. Most loops end in rejection for everyone.

Write a "What's not counted" list in `data/loops-notes.md`: each noise row and why it was left out. Don't put it in `data/loops.md`, because the script rewrites that file on every run.
