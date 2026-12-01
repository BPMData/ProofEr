---
name: compact-status
description: Shrinks the root STATUS.md index by moving detail into each piece's own STATUS.md. Use when tools/status_budget.py or CI warns that the always-loaded docs are over their soft limit, or when asked to tidy STATUS.md.
---
# Compact the root STATUS.md

The root `STATUS.md` is an index, loaded into every session. Detail belongs in `proj/<name>/STATUS.md`. **Move, never
delete:** every fact you take out of the root file must already exist, or be pasted, somewhere it can be found.

1. Run `python3 tools/status_budget.py` and note the biggest entries.
2. For each big **piece** entry: make sure its `proj/<name>/STATUS.md` holds everything the entry says (paste what's
   missing under a dated heading), then cut the root entry to one or two lines: name, one-line subject, state,
   pointer. Example: `- **terezin-vedem** (Terezín, *Butterfly* and *Vedem*): published. \`proj/terezin-vedem/STATUS.md\`.`
3. For repo-wide entries ("Across the repo", "Next"): keep what's current or still open. Move finished items and
   settled lessons to `notes/history.md` (create it if needed, newest first, dated), and leave a pointer if a rule
   came out of them (the rule itself lives in `CLAUDE.md`, `brief/` or `brief/taste/house.md`, not in STATUS).
4. Don't touch `CLAUDE.md` or `AGENTS.md` here; if they're the problem, say so and ask Bryan.
5. Rerun the script until it says OK, with some headroom (aim for about 1,000 bytes under the limit). Run
   `python3 .agents/hooks/test_stage_gate.py`, then commit: "STATUS: compact (moved detail to ...)", listing where
   each piece of detail went.
