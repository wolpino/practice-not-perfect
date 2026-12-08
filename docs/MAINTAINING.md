# Maintaining practice-not-perfect

For the maintainer. The goal is small upkeep: one 15-minute check when something changes, and a clear way to stop.

## The 15-minute check

Do this before every release, or about every 3 months.

1. **Smoke test.** ~1 min.
   ```bash
   python3 tests/smoke_test.py
   ```
   Every line should say `PASS`.
2. **Plugin manifest.** ~1 min.
   ```bash
   claude plugin validate .
   claude plugin validate plugin
   ```
3. **Run each skill on the example company.** ~10 min. Open Claude Code in the repo with the plugin loaded straight from the folder:
   ```bash
   claude --plugin-dir ./plugin
   ```
   | Say | Check |
   |---|---|
   | "hi" | Reads `handoffs/NEXT.md`, says there's no handoff, waits |
   | "Make a recruiter call sheet for Stakeholder Health" | Uses Bea's facts from `bea-prep.md`. Invents no numbers. Matches the example sheet's shape |
   | Paste the Library Session section of `notes.md` and say "file this call" | Puts it in the right folder and keeps "they said" separate from "I said" |
   | "How far did my loops get? Use the sample config." | Runs `run_all.py --config examples/config.sample.toml` and asks about Garlic Press |
   | "new agent" | Writes `handoffs/NEXT.md` from the template |
   Then throw away what it wrote: `git checkout -- . && git clean -fd data handoffs examples/output`. (`examples/output/` is committed, so the checkout restores it.)
4. **Cursor copy.** ~1 min.
   ```bash
   python3 scripts/sync_cursor.py --check
   ```
   If it says "out of date", run it without `--check` and commit.
5. **Release.** ~2 min.
   1. Bump `version` in **both** `plugin/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` (the smoke test checks that they match).
   2. Add a dated section to `CHANGELOG.md`: what changed, in one line each.
   3. Commit, tag `v<version>`, push.

## What breaks, and where to look

| Symptom | Likely cause | Where to look |
|---|---|---|
| Users say `run_all.py` finds no companies, or every email is "no company found" | Google changed the Takeout format or the mbox headers | `scripts/run_all.py`: `parse_mbox()`, `header()`, `body_text()`. Ask for one redacted email and add a case to `examples/make_sample_mbox.py` |
| A new job board or ATS shows up as a company | New sender domain | `BUILTIN_NOISE_DOMAINS` in `scripts/run_all.py` |
| Rounds land on the wrong ladder step | New wording in recruiter emails | `ROUND_PATTERNS` in `scripts/run_all.py`. Add a sample email, then a smoke-test check |
| `/plugin install` fails, or skills don't show | Plugin or marketplace format changed | `plugin/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`. Run `claude plugin validate`. Compare with Anthropic's current plugin docs |
| Cursor ignores the rules | Cursor changed its rules format | `scripts/sync_cursor.py` (the `.mdc` frontmatter it writes) |
| A skill does the wrong thing, or the output got worse with a newer model | Model drift: newer models read instructions differently | `plugin/skills/<name>/SKILL.md`. Make the step more explicit, then re-run step 3 of the check |
| Smoke test fails on `sample.mbox matches` | Someone edited the generator but didn't rebuild | `python3 examples/make_sample_mbox.py`, then commit `examples/sample.mbox` |
| Smoke test fails on `examples/output/ matches` | The sample or `run_all.py` changed, so the demo output on GitHub is stale | `python3 scripts/run_all.py --config examples/config.sample.toml`, then commit `examples/output/` |

**Rule:** edit skills only in `plugin/skills/`. Never in `.cursor/`. The sync script overwrites it.

## Privacy check before every push

Search the whole repo for anything real that slipped in: your name, your email, phone numbers, real companies you interviewed with, meeting-notes links, salary numbers.

```bash
git grep -n -i -E 'your-name|your-email|[0-9]{3}[-. ][0-9]{3}[-. ][0-9]{4}|\$[0-9]{2,3}k'
```

Replace `your-name|your-email` with yours. Only obviously fake addresses (`@example.com`, `.example`) should show up.

## Retiring it

If you stop maintaining it, make that obvious and keep it useful.

1. Add a line to the top of `README.md`: "Not maintained since <month year>. Still works as a template; the plugin may break."
2. Add a final `CHANGELOG.md` entry saying the same.
3. On GitHub: **Settings → General → Archive this repository**. Archived repos are read-only, but people can still use the template and fork.
4. Optional: point to a fork that someone else maintains.

Archiving can be undone in the same settings page.
