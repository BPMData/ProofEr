# STATUS.md: the index (read at session start; keep it short)

> **Visitors:** this is the project's working log. For what ProofEr is and how to use it, start with
> [README.md](README.md).

_Last updated: Dec 9, 2026._

## Pieces
- **bubblegum-flavor** (What bubblegum flavor actually is, Walter Diemer's 1928 Dubble Bubble invention, oral sugar-washout & strain-hardening physics, rainforest chicle vs. 21 CFR 172.615 synthetic rubber & polyols, plus Watch / Story Mode playback): **published & QA-verified** at `pieces/bubblegum-flavor.html` (`2.03 MB`, `10` verified PD / open-licensed archival images & `Fraunces` + `IBM Plex Sans` embedded, view counter added, `check_offline.py` passed, `index.html` updated, `0` desktop/phone/print overflow & `0` errors in Chromium, Watch Mode + lightbox verified, fresh-eyes QA **PASS**, `0` restricted reads before gate). `proj/bubblegum-flavor/STATUS.md`.
- **columbian-foodways** (How the Columbian Exchange remade Old World foodways—Europe/Africa/Asia sweep + pre-potato Ireland, pre-tomato Italy, West Africa, India, and pre-chili Thailand; tactile botanical folio + animated Natural Earth 1:10m fly-over map): **published & QA-verified** at `pieces/columbian-foodways.html` (`1.76 MB`, `EB Garamond` & `Source Sans 3` embedded, view counter added, `check_offline.py` passed, `index.html` updated, `0` desktop/phone overflow & `0` errors in Chromium, fresh-eyes QA **PASS**, `0` restricted reads before gate). `proj/columbian-foodways/STATUS.md`.
- **holocaust-by-country**, **nazi-victims-all-groups**: Bryan's pre-ProofEr pages, published in `pieces/`.
  holocaust-by-country is also the first motion essay (stage concepts, Dec 7): `proj/holocaust-by-country/`.
- **terezin-vedem** (Terezín/Theresienstadt, *I Never Saw Another Butterfly*, and *Vedem*; for HS students and online): **published** to `pieces/terezin-vedem.html` (`index.html` updated; dark-slate mode matching companion pieces' `:root[data-theme="dark"]`; full offline fonts + 7 licensed PD / CC BY-SA archival images inlined; `check_offline.py` passed; desktop, phone, interactive `dialog#sheet`, and `@media print` Chromium QA verified with 0 errors and 0 overflow; 0 restricted reads before gate). `proj/terezin-vedem/STATUS.md`.
- **pomewawa** (Pomeranians, Chihuahuas and the mix; for family and online): **published** to `pieces/pomewawa.html`; live once merged to main. `proj/pomewawa/STATUS.md`.
- **knife-country** (Yangjiang and the "City of Knives" title; a long scrolling piece for knife nerds online): **published** to `pieces/knife-country.html`; live once merged. Built in EOMD by mistake, then moved here; Bryan accepted its single-source figures as shown. `proj/knife-country/STATUS.md`.
- **clay-cookware** (Glazed vs. unglazed clay in cookware & multi-cooker inserts; interactive data essay for food-science/cookware enthusiasts): **published** to `pieces/clay-cookware.html` (`index.html` updated; `0` restricted reads before gate; `check_offline.py` passed; desktop/phone Chromium QA verified; usage on \$20/mo plan all on Gemini 4 Hydrogen High incl. 11 workers + 3 PRs: ~36% of 5-hr window, ~8% weekly—indicating Antigravity has comfortable headroom before needing aggressive Medium/light throttling). `proj/clay-cookware/STATUS.md`. **v2 remake** ("It's All in the Wall": scannable, pot picker, interactive plates) at `pieces/clay-cookware-v2.html`, live but **not on the hub** until Bryan picks a version.

- **sicilian-folk-magic** (Sicilian Catholicism and folk magic): **refined & QA-verified** at
  `pieces/sicilian-folk-magic-rebuild.html`, linked since Nov 24. The original remains available by direct URL.
  Research, revision and QA details are in `proj/sicilian-folk-magic/STATUS.md`.

- **disaster-artist** (Van Gogh essay): outline approved; prose next. `proj/disaster-artist/STATUS.md`.

- **conditionally-white** (Irish famine essay): partial research, draft outline awaiting Bryan.
  `proj/conditionally-white/STATUS.md`.

## Across the repo
- **Sister repos:** EOMD makes motion pieces for screens and maintains the motion-and-sound engine and its kit.
  ProofEr makes infographics, scrolling data essays and motion essays. If a piece's claims need sources, it's
  ProofEr, however much it moves. The repos stay separate for now. See [the merge map](notes/merge-map.md).
- **Motion essays:** EOMD kit v0.5.0 is in `vendor/eomd-kit/` (Dec 7): the essay engine is ready to use.
- **License:** AGPLv3 (Oct 26); pieces people make are theirs.
- **Toolbox:** small: `tools/embed_fonts.py` (tested on two of Bryan's example pages: the same fonts load with the
  network blocked), `tools/check_offline.py`, the choice panel. Until it holds earlier work, every piece is made from
  scratch and the interview skips the mode question.
- **CI:** offline check on `pieces/` (fails on a remote load), EOMD kit integrity check, and the stage-read audit
  (warnings only). The first-question eval runs by hand (Bryan: no API key secret for now).
- **Multi-harness gates:** `.agents/hooks/stage_gate.py` enforces research/figures/stills/QA gates across
  Antigravity (`.agents/hooks.json`), Claude Code (`.claude/settings.json`), and Codex (`.codex/hooks.json`), with
  the `auto-piece` skill and `.agents/workflows/research_piece.py` for explicit autonomous end-to-end runs.
- **View counts:** every piece in `pieces/` has an invisible GoatCounter ping (no cookies, nothing shown, skipped
  offline/localhost); Bryan's private dashboard is https://bpmdata.goatcounter.com. New pieces: run
  `tools/add_view_counter.py` when publishing or rebuilding (root `CLAUDE.md` rule); `check_offline.py` and CI
  fail a piece without it and allow only that ping. Counting began Nov 22, 2026;
  earlier site visits were never recorded (GitHub's Insights → Traffic counts only the repo page, not the site).
- **Peeking audit:** 0 new pieces so far. Decision rule in `notes/architecture.md`.

## Next
0. **Knife Country lessons (Nov 3)** are folded in:
   - Confirm it's a ProofEr piece first (it was built in EOMD by mistake).
   - Ask for the client's voice early.
   - Say when the research overturns the premise, and plan a primer.
   - Explain odd units; ask Bryan for primary documents.
   - Taste items T14–T21.

1. **First piece (Pomewawa) done.** Lessons: the network policy blocked opening papers (allow nature.com, PMC, akc.org); the stage-read log needs a commit after every turn; the interview took an aside (the Cane Corso joke) as a main point, so asides now stay side notes until the client says otherwise (`INTERVIEW.md`, T13).
2. **First-question eval run by hand (Oct 27):** repo share 9,428 of 12,000 tokens, $0.09 (budget $0.35); it asked before designing and opened only the skill, `brief/INTERVIEW.md` and `STATUS.md`. Its FAIL was a path bug in the script (macOS `/private/var`), now fixed; one rerun should show PASS.
3. **Bryan's two Holocaust pages** are published in `pieces/` (fonts embedded, companion links made local). Made just before ProofEr with the same method and fact-checking; nazi-victims-all-groups has no `proj/` figures table yet.
4. **GitHub Pages** is on (deploy from `main`, root); add the first card to `index.html` when a piece is published.
