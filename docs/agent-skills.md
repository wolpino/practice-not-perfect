# Path 3: Add the agent skills

Goal: an AI coding assistant that writes your call sheets, files your notes, and picks up where the last session left off.
Time: about 10 minutes.

A **skill** is a short instruction file the assistant reads when your request matches it. You don't run skills by name. You ask in plain words.

## The four skills

| Skill | Say something like | It does |
|---|---|---|
| `call-sheet` | "Prep me for my recruiter call with Magic Box" | Reads the company folder and your `prep/`, then writes a one-page call sheet |
| `file-interview-notes` | "File this call" + your notes, or "file this" + anything: a JD, a recruiter email, a dump | Sorts it, makes the company folder if needed, writes `notes.md` and the README, marks the call sheet used |
| `handoff` | "hi" (to read) / "new agent" (to write) | Reads or writes `handoffs/NEXT.md` so a new session can continue |
| `loop-depth` | "How far did my loops get?" | Runs the email script, applies the counting rules, asks you about unclear rows |

## Steps: Claude Code

1. **Open your copy of this repo** in a terminal, then start Claude Code with `claude`.
2. **Install the plugin in one step.** Type:
   ```
   /plugin install practice-not-perfect --marketplace <github-user>/practice-not-perfect
   ```
   Replace `<github-user>` with the GitHub account you got this kit from. (Needs Claude Code 2.1.275 or newer. Check with `claude --version`.)
3. **Or, in two steps** (older Claude Code, or a local copy). First add the marketplace, which is the list of plugins this repo offers. Then install from it:
   ```
   /plugin marketplace add ./
   /plugin install practice-not-perfect@practice-not-perfect
   ```
   Restart Claude Code if it asks.
4. **Check it worked.** Type `/plugin` and look for `practice-not-perfect` under installed plugins. Or ask "what skills do you have for my job search?"
5. **Try it on the example.** Ask: "Make a hiring-manager call sheet for Stakeholder Health." Compare the result with the one already in `data/companies/_example-stakeholder-health/`.

The same commands work from a terminal, outside a session:

```bash
claude plugin marketplace add ./
claude plugin install practice-not-perfect@practice-not-perfect
```

## Steps: Cursor

1. **Open your copy of this repo** in Cursor.
2. **Nothing to install.** The rules are already in `.cursor/rules/` and `.cursor/skills/`. Cursor loads them on its own.
3. **Check it worked.** Open Cursor Settings → Rules. `practice-not-perfect` should be listed as "Always".
4. **Say "hi"** in a new chat. It should read `handoffs/NEXT.md` and tell you there's no handoff yet.
5. **Try it on the example.** Ask: "Make a hiring-manager call sheet for Stakeholder Health."

## Tips

- **Fill in `prep/standing-lines.md` first.** The skills read it. Without it, they leave `[fill in]` gaps rather than guess.
- **Paste things the same day.** Messy is fine. The skill sorts notes from JDs from emails, and "what they said" from "what you said".
- **End long sessions with "new agent".** The next session starts from that note.
- **Check numbers.** The skills are told never to invent salary, team size, or process steps. Still, read before you rely on it.

## Uninstall

| Tool | How |
|---|---|
| Claude Code | `/plugin uninstall practice-not-perfect`, then `/plugin marketplace remove practice-not-perfect` |
| Cursor | Delete `.cursor/rules/practice-not-perfect.mdc` and `.cursor/skills/` |
