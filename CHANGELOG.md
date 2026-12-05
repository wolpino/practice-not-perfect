# Changelog

Newest first. Versions match `plugin/.claude-plugin/plugin.json`.

## 0.1.0 — 2026-12-04

- First release.
- Template: `prep/` templates, a filled example company (Stakeholder Health), folder conventions.
- `scripts/run_all.py`: one command from a Gmail Takeout mbox to `tracker.csv`, `loops.csv`, and `loops.md`.
- `examples/sample.mbox`: a made-up inbox for Bea Winters, used by `tests/smoke_test.py`.
- Claude Code plugin with four skills: `call-sheet`, `file-interview-notes`, `handoff`, `loop-depth`.
- `.cursor/` generated from the plugin by `scripts/sync_cursor.py`.
