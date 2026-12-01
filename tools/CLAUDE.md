# tools/: the Python scripts

Every script is Thonny-friendly: the Run button, no command-line arguments, every setting in a `SETTINGS` block at
the top. Each resolves paths from the repo root (its parent folder).

| Script | What it does |
|---|---|
| `embed_fonts.py` | Makes a page work offline: downloads the Google Fonts it links to and puts them inside the page (only the `KEEP_SUBSETS` character sets). Set `HTML_IN`, optionally `HTML_OUT` |
| `check_offline.py` | Lists anything a page loads from the internet (stylesheets, scripts, images, fonts, CSS imports). Links readers click are fine. CI runs it on `pieces/` and fails on a hit. The one allowed exception is the view-counter ping (`ALLOWED_PINGS`); it also fails any piece missing that counter (`REQUIRE_COUNTER`) |
| `add_view_counter.py` | Puts the invisible GoatCounter view counter (a few inlined lines, one "page viewed" ping, no cookies, nothing shown) before `</body>` in every `pieces/*.html` that lacks it. Safe to rerun. Dashboard: https://bpmdata.goatcounter.com |
| `check_stage_reads.py` | The peeking audit: reads of restricted paths before a new piece's toolbox gate, from `proj/*/access.jsonl` (written by `.claude/hooks/stage_log.py`). Warnings only; CI runs it |
| `check_drift.py` | Compare shared process files with the sibling EOMD checkout using `notes/merge-map.md`. Set `EOMD_DIR` if needed. Warnings only |
| `sync_eomd_kit.py` | Set `KIT_VERSION` to the exact released version and run to update `vendor/eomd-kit/` from `EOMD_DIR`. Review and commit the resulting changes together |
| `check_vendor.py` | Verify the vendored kit against its manifest. CI runs it. An empty vendor directory passes before the first kit ships |
| `status_budget.py` | Size of the docs every session loads (`CLAUDE.md`, `AGENTS.md`, `STATUS.md`) against a 14,000-byte soft limit. Over it, warns and lists the biggest STATUS entries; fix with `/compact-status`. Warnings only; CI runs it |
| `eval_new_piece.py` | The first-question eval: a one-sentence request on a copy of the repo (Sonnet, read-only, capped at $0.50), checking files opened, context and cost before the first question; PASS/FAIL. Run by hand (it uses your Claude login); CI runs it only if an `ANTHROPIC_API_KEY` secret exists. Needs the `claude` command (the desktop app's own copy doesn't count): install once with `curl -fsSL https://claude.ai/install.sh \| bash`, then run `claude` in a terminal to log in |

Publishing: copy a finished, QA'd piece to `pieces/<name>.html`, run `add_view_counter.py` and `check_offline.py`, add a card to `index.html`.
