# data/: records

Facts about companies and applications. Practice material lives in [`../prep/`](../prep/).

| Need | Where |
|---|---|
| One company: notes, JD, call sheets, loop | `companies/<company>/` (copy [`_template/`](companies/_template/); see [`_example-stakeholder-health/`](companies/_example-stakeholder-health/) for a filled one) |
| Every company you applied to | `tracker.csv` (made by `scripts/run_all.py`) |
| How far each loop got | `loops.md` and `loops.csv` (made by `scripts/run_all.py`) |
| Notes on rows you left out of the count | `loops-notes.md` (you or the `loop-depth` skill write it) |
| All emails from one company | `emails/by-company/<company>.md` |
| Your raw mailbox | `emails/raw/` (gitignored, never committed) |

## Rules

- **Make a company folder only when a company replies.** No reply means a `tracker.csv` row is enough.
- **Folder names:** lowercase with dashes, like `magic-box-software`. The script links a tracker row to its folder when the names match.
- **Files the script writes get overwritten:** `loops.md`, `emails/`. Your own columns in `tracker.csv` (`roles`, `notes`) and `loops.csv` (`furthest_round`, `outcome`, `why`) are kept. A row the script stops finding is removed, unless you typed into it.
