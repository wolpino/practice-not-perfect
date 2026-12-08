---
name: file-interview-notes
description: File anything the user pastes about their job search (call notes, a transcript, a job description, a recruiter email, or an unsorted dump) into the right place in a practice-not-perfect job-search repo, creating the company folder if needed. Use when the user pastes call notes, a JD, or an email, says "file this call", "file this", "set up <company>", "add these to the X notes", or hands over a transcript after an interview.
---
<!-- Generated from plugin/skills/file-interview-notes/SKILL.md by scripts/sync_cursor.py. Do not edit. -->

# File interview notes

Also the catch-all for anything pasted. The user should be able to dump raw text and have it sorted.

## Sort first

| Pasted thing | Goes to |
|---|---|
| Notes or a transcript from a call | `notes.md` (the rest of this skill) |
| A job description or posting link | `jd.md`. Paste it whole, with the date and link at the top |
| A recruiter email or scheduling message | The hub: status, loop table row, people. Quote only the lines that matter |
| Facts about the company (size, stage, product) | The hub's top table |
| Something about the user (an answer they want to reuse, a new story) | Suggest where it goes in `prep/`, and ask before editing `prep/` |
| A mix | Split it, file each piece, then list where each piece went |

New company? Copy `data/companies/_template/` to `data/companies/<slug>/` first. `<slug>` is lowercase with dashes.
Not sure which company, or which round? Ask once, then file.

## Where it goes

| Piece | Path |
|---|---|
| Notes | `data/companies/<slug>/notes.md`. Create it or append to it. |
| Hub | `data/companies/<slug>/README.md`. If this is the company's first notes, create the folder by copying `data/companies/_template/`. |
| Call sheet | If one exists for this round, mark it **Already used** at the top and link the notes. Don't rewrite it. |
| Tracker | If `data/tracker.csv` has the company, update its `notes` column with one line. |

Worked example: `data/companies/_example-stakeholder-health/notes.md`.

## Notes file shape

```markdown
# <Company>: interview notes

- Applied <date> · <role> · **Status:** <round just held> (<date>) → **next:** <next step>
- Hub: README.md · Call sheet: <link>

## <Round> (<interviewer>, YYYY-MM-DD)

Transcript: <link, or omit>

### What they said (company, role, team)
### What I said
### Their process (rounds, timeline)
### What I missed or wasn't asked
### Use next round (don't rediscover this)
### Next steps
```

Newest round goes at the bottom, so the file reads in order.

## Rules

- Keep **what they said** and **what the user said** separate.
- **Stay consistent.** If this call disagrees with a story card, write down what the user **said on this call**. Don't edit `prep/stories/` unless asked.
- Partial notes (dropped audio, phone call): list the gaps. **Never invent** team size, salary, or process steps.
- A recruiter saying "that's fine" is not a yes from the hiring manager.
- If the user already summarized, don't paste the whole transcript.
- Leave anything the user flagged as private in prep out of company notes.

## Hub updates

1. **Status:** the next concrete action (next round, who, date if known).
2. **Loop table:** add or update this round's row.
3. Point at the notes file. Remove prep copy that assumes the round hasn't happened.

If the loop is over (offer, rejected, withdrew), also fill `furthest_round`, `outcome`, and `why` for the company in `data/loops.csv` (see the `loop-depth` skill for the values).
