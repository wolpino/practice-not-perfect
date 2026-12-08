# practice-not-perfect

A kit for running a software engineering job search out of one folder.
It was built based on what was used during a real search: hundreds of applications, dozens of interviews, one offer.

A note on how this was made: I built this with Claude, starting from the repo I used in my own interview prep. Every example passes its automated checks, but I haven't reviewed every line by hand. If something's off, please open an issue.

### How to use: by "hand" or with an AI agent

Everything works both ways. The AI way is the easy one: paste whatever you have, messy is fine, and it gets filed.

| Task | By hand | With an AI assistant (path 3) |
|---|---|---|
| A company replies | Copy `data/companies/_template/`, fill in the README, paste the JD | Paste the JD or the recruiter's email. Say "set up X" |
| Before a call | Fill a call sheet from `prep/call-sheet-format.md` | "Prep me for my call with X" |
| After a call | Add a section to that company's `notes.md` | Paste your notes or transcript. Say "file this call" |
| Anything else | Put it where the "Prep vs data" rule says | Paste it. Say "file this" |
| How far did my loops get? | Run `scripts/run_all.py`, then fill `loops.csv` | "How far did my loops get?" |
| Coming back later | Read the company READMEs | Say "hi". End each session with "new agent" |

## What's in here
```
prep/                 blank templates you fill once and reuse
data/companies/       one folder per company (copy _template/ to start one)
scripts/run_all.py    email -> tracker, funnel, loop-depth table
examples/             a fake inbox, and what the script makes from it
plugin/               Claude Code skills (the source of truth)
.cursor/              the same skills for Cursor (generated from plugin/)
handoffs/NEXT.md      where an AI session leaves notes for the next one
```

**The example:** Bea Winters is a made-up candidate. Her search is filled in so you can see what a finished job search looks like:
- [`data/companies/_example-stakeholder-health/`](data/companies/_example-stakeholder-health/): one company, start to offer. Notes, call sheets, the JD, her prep.
- [`examples/output/loops.md`](examples/output/loops.md): what `run_all.py` makes from her fake inbox.

Read it, but don't build on it. New companies start from the blank [`_template/`](data/companies/_template/).

**Prep vs data:** if you'd practice saying it, it goes in `prep/`. If it's a fact about a company or an application, it goes in `data/`.

## Requirements

- Python 3.11 or newer, for the scripts. Nothing to `pip install`.
- Optional: Claude Code or Cursor, for path 3.

## What do you want to do?

| I want to... | Path | Time |
|---|---|---|
| Get organized: one folder per company, prep I can reuse | [1. Start a search](#1-start-a-search) | 15 min |
| See how far my interviews actually got, from my email | [2. Analyze your email](#2-analyze-your-email) | 30 min |
| Have an AI assistant write call sheets and file my notes | [3. Add the agent skills](#3-add-the-agent-skills) | 10 min |

You can do any one of these without the others.


### 1. Start a search

1. Click **Use this template** on GitHub, and make the new repo **private**. It will hold your notes about real people.
2. Fill in [`prep/standing-lines.md`](prep/standing-lines.md) first. It's the facts you never want to say two different ways.
3. Copy [`data/companies/_template/`](data/companies/_template/) to `data/companies/<company>/` when a company replies.
4. Before each call, fill a call sheet from [`prep/call-sheet-format.md`](prep/call-sheet-format.md).
5. After each call, write `notes.md` in that company's folder.

Full steps: [docs/start-a-search.md](docs/start-a-search.md)

### 2. Analyze your email

1. In Gmail, put your job-search emails under one label.
2. Export that label with Google Takeout and unzip it.
3. Run `cp scripts/config.example.toml scripts/config.toml` and add your email address.
4. Run `python3 scripts/run_all.py`.
5. Open `data/loops.md` and check the rows it flags.

Full steps: [docs/analyze-your-email.md](docs/analyze-your-email.md)

### 3. Add the agent skills

1. **Claude Code:** run `/plugin install practice-not-perfect --marketplace <github-user>/practice-not-perfect`. Use the GitHub account you got this kit from.
2. **Cursor:** the rules are already in `.cursor/`. Open the repo in Cursor.
3. Say "hi" to read the handoff, or "prep me for my call with X".
4. Paste anything (notes, a JD, a recruiter email) and say "file this". Messy is fine.
5. When your search has some history, say "how far did my loops get?"

Full steps: [docs/agent-skills.md](docs/agent-skills.md)


## Privacy

- Keep your copy **private**. Company notes name real recruiters and interviewers.
- `scripts/config.toml` and your mailbox file are gitignored. Keep it that way.
- Before you share anything, search for your name, email, and phone number.

## Help and changes

See [CHANGELOG.md](CHANGELOG.md). Maintainers: [docs/MAINTAINING.md](docs/MAINTAINING.md). License: [MIT](LICENSE).
