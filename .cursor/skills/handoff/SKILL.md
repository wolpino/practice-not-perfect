---
name: handoff
description: Pass work between AI sessions in a practice-not-perfect job-search repo. Use to READ the handoff when the user opens with a bare greeting ("hi", "hey", "catch me up", "what were we doing") and no task. Use to WRITE one when they say "new agent", "next agent", "write a handoff", or "wrap this up".
---
<!-- Generated from plugin/skills/handoff/SKILL.md by scripts/sync_cursor.py. Do not edit. -->

# Handoff

One file carries work between sessions: `handoffs/NEXT.md`.
The user should be able to say **hi** in a new session and pick up where they left off, without copy-pasting.

## Read (bare greeting, no task)

1. Read `handoffs/NEXT.md`.
2. If it is missing or still the empty stub, say there's no handoff waiting and ask what they want to do.
3. Otherwise reply with:
   - the handoff's small map of done / next,
   - five bullets or fewer: goal, done, next action, blockers,
   - the **Next options** as a short menu, next action first.
4. **Wait.** Don't start editing.

If the first message has a real task in it, skip this and do the task.

## Write ("new agent", "write a handoff")

1. Rebuild it from this conversation: goal, done, next action, files to open first, pitfalls. Don't ask the user to recap.
2. Ask at most **one** question, and only if the next goal is really unclear.
3. If `handoffs/NEXT.md` already holds a real handoff, copy it to `handoffs/YYYY-MM-DD-<topic>.md` first.
4. Overwrite `handoffs/NEXT.md` with the template below.
5. In chat, give the path and a three-line summary: goal, next action, first file.

### Quality bar

A handoff is instructions for a stranger, not a diary.

- **Goal:** one sentence.
- **Next action:** a verb they can confirm ("draft the thank-you email to the hiring manager", not "continue the company").
- **Open first:** 1–3 paths, in order.
- **Do not:** dead ends already tried, ideas they rejected. Never secrets, passwords, or tokens.

### Template

```markdown
# <Topic>: YYYY-MM-DD

**Goal:** <one sentence>
**Next action:** <verb phrase>

## Map

    [done] recruiter call ── [done] notes filed ── [next] HM call sheet ── [ ] HM call

## State

- **Done:** ...
- **Open:** ...

## Open first

1. `path` — why
2. `path` — why

## Next options

1. <next action>
2. <alternative>

## Do not

- ...
```
