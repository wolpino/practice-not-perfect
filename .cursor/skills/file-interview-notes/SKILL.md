---
name: file-interview-notes
description: File notes from a recruiter or interview call (pasted notes, a meeting-notes export, or a transcript) into a practice-not-perfect job-search repo. Use when the user pastes call notes, says "file this call", "add these to the X notes", or hands over a transcript after an interview.
---
<!-- Generated from plugin/skills/file-interview-notes/SKILL.md by scripts/sync_cursor.py. Do not edit. -->

# File interview notes

## Where it goes

| Piece | Path |
|---|---|
| Notes | `data/companies/<slug>/notes.md`. Create it or append to it. |
| Hub | `data/companies/<slug>/README.md`. Create the folder if this is the company's first notes. |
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
