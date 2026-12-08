# Path 2: Analyze your email

Goal: find out, from your own inbox, how many companies you applied to, how far each loop got, and where most of them ended.
Time: about 30 minutes, mostly waiting for Google's export.

Needs Python 3.11 or newer. Check with `python3 --version`. Nothing to install.

## Try it on fake data first (2 minutes)

```bash
python3 scripts/run_all.py --config examples/config.sample.toml
```

Then open `examples/output/loops.md`. That's the made-up search of Bea Winters, the example candidate: 9 companies, 6 interviews, 1 offer. Your result will look like it.

Just want to look? [`examples/output/loops.md`](../examples/output/loops.md) is already in the repo.

## Steps

1. **Label your job emails in Gmail.** Make one label (Bea used `job hunt`). Put every job email under it: confirmations, recruiter mail, calendar invites, rejections. Tip: search `from:(greenhouse OR lever OR ashbyhq) OR subject:(interview OR application)`, then select all and apply the label.
2. **Export the label with Google Takeout.**
   1. Go to takeout.google.com.
   2. Click **Deselect all**, then check **Mail** only.
   3. Click **All Mail data included**, uncheck **Include all messages in Mail**, and pick only your label.
   4. Export once, as a `.zip`. You'll get an email when it's ready (minutes to hours).
   5. Unzip it into `data/emails/raw/extracted/`. You should end up with `data/emails/raw/extracted/<your label>.mbox`.
   An `.mbox` is just all your emails in one text file. It is gitignored, so it won't be committed.
3. **Make your config.**
   ```bash
   cp scripts/config.example.toml scripts/config.toml
   ```
   Open `scripts/config.toml`. Set `email`, `name`, and `label`. Fix the `mbox` path if your label has a different name.
4. **Run it.**
   ```bash
   python3 scripts/run_all.py
   ```
   It prints a one-line funnel, like `Applied: 9 -> interviewed: 6 -> ... -> offer: 1`.
5. **Check the flagged rows, then fill in final answers.**
   1. Open `data/loops.md`. Look at **Check these by hand**.
   2. Open `data/loops.csv`. For each flagged company, fill `furthest_round`, `outcome`, and `why`.
   3. Wrong company names? Fix them in `scripts/config.toml` (see below).
   4. Run step 4 again. Your answers are kept, and `loops.md` rebuilds from them.

## What you get

| File | What it is |
|---|---|
| `data/loops.md` | **Start here.** Funnel, furthest round per company, how loops ended, rejections by round |
| `data/loops.csv` | One row per company you interviewed with. The script's guess plus your final answer |
| `data/tracker.csv` | One row per company you applied to. Add `roles` and `notes` by hand; they're kept |
| `data/emails/by-company/<company>.md` | Every email from one company, in date order |
| `data/emails/analysis/summary.json` | The totals, for charts |

## How it decides

**Furthest round** uses a 5-step ladder. Each email is matched on plain words like "hiring manager", "take-home", or "final round".

| Step | Round | Typical words |
|---|---|---|
| 1 | recruiter | intro call, phone screen, any other interview email |
| 2 | hiring manager | hiring manager, engineering manager |
| 3 | technical | coding, take-home, assessment, system design, pairing, debugging |
| 4 | onsite/final | onsite, final round, panel |
| 5 | offer | your offer, offer letter |

**Outcome** is one of: offer, rejected, withdrew, ghosted (no reply for 30+ days after an interview; change `days` in config), or unknown.

## Fixing wrong rows

The script guesses company names from subject lines and sender addresses. Some guesses are wrong. Fix them in `scripts/config.toml` and run again.

| You see | Why | Fix in config |
|---|---|---|
| `Stakeholderhealth` | Guessed from the domain | `[domains]` `"stakeholderhealth.com" = "Stakeholder Health"` |
| `Slayground - Senior Engineer` | A job title got glued to the name | `[aliases]` `"Slayground - Senior Engineer" = "Slayground"` |
| Your own name as a company | A scheduling tool sent "Interview with <you>" | Set `name` under `[you]` |
| A recruiting agency | The agency emailed you, not the company | `[noise]` `domains = ["agency.com"]` |
| A row that is junk | A subject fragment, like "Quick question" | `[aliases]` `"Quick question" = ""` |

## Rules for counting honestly

These matter more than the script. The [`loop-depth` skill](agent-skills.md) applies them for you.

1. **An invite is not an interview.** Count a round only if a later email, your notes, or your memory says it happened. The script flags "check the call happened".
2. **A call canceled before it happened is "withdrew", not an interview.**
3. **Application-only emails** (a confirmation, then a rejection) are not a loop.
4. **Agency calls** about a role are not interviews with the company.

## If something goes wrong

| Message | Fix |
|---|---|
| `No config at ...` | Do step 3. |
| `No mbox at ...` | Check the `mbox` path in `scripts/config.toml` matches the unzipped file. |
| `ModuleNotFoundError: tomllib` | Your Python is older than 3.11. Install a newer one. |
| Almost every email lands in "no company found" | Your label may hold non-job mail. That's fine; those emails are skipped. |
