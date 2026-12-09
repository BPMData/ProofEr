# Brief: bubblegum-flavor

Status: APPROVED 2026-12-04 by Bryan Murphy · Stage: done · Mode: from scratch · Budget: deep · Autonomous: yes · Client: Bryan Murphy · Sign-off: Bryan Murphy
Usage: Gemini 4 Hydrogen (High) · Pass 1 (6 workers) + Pass 2 (4 workers) + stills review PASS + final QA PASS

_Filled from `brief/TEMPLATE.md`. **ASK** = missing, **DRAFT** = agent draft pending final layout/brief review, **Claude's call** = delegated by the client._

## 1. The ask
- **Topic:** What the hell bubblegum flavor is actually supposed to be (flavor chemistry & origin), how bubblegum was first invented, how the physics of blowing a bubble work, and how bubblegum was made then vs. how it's made now.
- **Format:** ProofEr interactive data essay (scrolling, deep mechanics, detailed sources) featuring a built-in **"Watch / Story Mode" bar** (auto-plays beats & animated diagrams with captions, pauseable & scrubbable, alongside normal scrolling).
- **Audience:** Curious general readers & food nerds (online, ProofEr site).
- **Where it's seen:** ProofEr GitHub Pages site (`pieces/bubblegum-flavor.html`, linked from `index.html`). No deadline (`taste/house.md` T22).

## 2. Purpose and tone
- **Tone:** Playful, sharp, slightly irreverent (Bryan's voice: long clause-heavy sentences, colons and semicolons, dry jokes; dark/wry humor aimed at marketing and industrial food myths, never clipped AI cadence).
- **Must NOT feel like:** Generic "globalhomo" AI web cards, rounded-box templates, stock candy-brand fluff, or homework.
- **Know / feel / do afterwards (DRAFT):** Know the real chemical esters/oils that build "pink bubblegum," the 1928 accounting-desk accident that invented it, the polymer rheology that makes a film stretch instead of snapping, and how rainforest tree sap turned into synthetic rubber and polyols; feel amused and slightly weirded out by what you've been chewing since childhood; share it or read a gum label differently next time.

## 3. How it's read
- Read alone on laptop and phone; tested in Chromium; desktop + mobile responsive; normal scrolling essay with an optional "Watch / Story Mode" playback bar.

## 4. The subject
- **The story behind the numbers:** Bubblegum flavor doesn't mimic any single fruit—it's a synthetic/botanical illusion built from wintergreen, banana-like esters, cinnamon/clove, citrus, and red-berry notes. Walter Diemer invented the first commercial stretchable bubblegum (Dubble Bubble) at Fleer in 1928 after earlier failures like Blibber-Blubber, coloring it pink because it was the dye on hand. Over the century since, both the gum base (natural chicle/latex -> synthetic elastomers & PVA) and sweeteners/flavors (cane sugar & essential oils -> corn syrups, polyols & encapsulated synthetics) were completely re-engineered.
- **Misconceptions / myth-checks:**
  - Is "bubblegum" a real fruit or flavor extract?
  - Why pink? (Fact-check the "only dye left in the factory" story.)
  - Does swallowed gum stay in your stomach for 7 years? (Side-note myth check.)
  - Is bubblegum made of car tires / spider eggs? (Side-note myth check vs. FDA synthetic elastomers.)
- **Must never say, compare, rank, or show:** Standard `CONTENT.md` guardrails; check shapes for unintended readings (T08); avoid stock candy clichés (T06).

## 5. The questions the numbers must answer
| # | Question | Weight | Why it matters to the reader |
|---|---|---|---|
| Q1 | What chemical compounds (esters, essential oils, aromatics) make up classic "bubblegum" flavor, and how do classic vs. modern flavor formulas compare? | main | Answers the core mystery: what you're actually tasting when there's no "bubblegum fruit" |
| Q2 | How was bubblegum first invented (Frank Fleer's 1906 failure, Walter Diemer's 1928 formula, why pink, early batch/sales figures, later milestones like Bazooka/Hubba Bubba)? | main | Grounds the weird flavor and stretchable gum in real industrial history instead of brand lore |
| Q3 | What happens physically when you chew and blow a bubble (hydrophobic gum base vs. dissolving sugar/flavor curve, mouth-temp softening, biaxial strain hardening & film thickness)? | main | Explains *why* earlier gums snapped or stuck to faces and how bubblegum achieves a thin inflatable membrane |
| Q4 | How was bubblegum made then (1900s–1930s chicle, natural resins, cane sugar, batch rolling) vs. how is it made now (FDA 21 CFR 172.615 synthetic elastomers/PVA, sweeteners/polyols, spray-dried flavors, continuous extrusion)? | main | Shows the material shift from rainforest latex and copper kettles to petrochemical polymers and continuous extrusion |
| Q5 | Classic gum myths: 7-year digestion myth, Bubble Yum spider-eggs panic, "made of car tires" claim, Red 40 / Red 3 dye shifts. | side | Keeps viral folklore honest with visible myth-check labels (T10) without hijacking the main story (T13) |

## 6. Research plan
- **Mode:** Autonomous multi-pass deep research (`auto-piece` Stage 2, `Budget: deep`) using isolated parallel research workers (`research_piece.py`) + gap-fill and primary-source verification passes into `proj/bubblegum-flavor/research/`.
- **Sources preferred:** Peer-reviewed food-science & polymer-rheology papers, Flavor chemistry references (e.g., Fenaroli's, Arctander, ACS), US FDA 21 CFR 172.615, patents, museum/archive records (Hagley, Smithsonian, NYT archives), medical institutions (Mayo Clinic) for myth checks. Ban SEO listicles and unattributed trivia blogs.

## 7. Structure and reading order
- **DRAFT** (to be finalized after research & fresh-eyes mockup review):
  1. **What the hell is bubblegum flavor?** — sensory/ester dissection (wintergreen + banana + berry/spice illusions; classic vs. modern flavor profile)
  2. **The accident in Philadelphia** — 1906 Blibber-Blubber -> 1928 Walter Diemer & Dubble Bubble (and why pink)
  3. **The physics of a bubble** — full main section: hydrophobic polymer network, flavor/sugar release over chew time, strain hardening & film stretch mechanics
  4. **Then vs. now** — rainforest chicle & kettle batches vs. synthetic elastomers/PVA, polyols, encapsulated flavors & continuous extrusion (plus side-note myth checks)
  5. **Sources & "About these numbers"**
- **Watch / Story Mode bar:** Persistent subtle control bar allowing the reader to hit Play, scrub beats, pause, or jump back to normal scrolling at any time, with synchronized captions and live diagram transitions.

## 8. Brand and contrast
- **Visual aesthetic:** Penny-candy patent & lab ledger — cream archival paper ground (`T12`), halftone candy inks (bubblegum rose, wintergreen mint, ledger ink, brass/copper accents), patent diagrams & DK-style ingredient cutaways.
- **Contrast:** WCAG AA on every text/background pair; dark text on light brights (`T07`).

## 9. Language
- **English only** (confirm from `bryan.md`, online general audience).

## 10. Call to action and credit
- **Credit:** ProofEr · Bryan Murphy.

## 11. Hard limits
- Standard ProofEr rules (`CONTENT.md`, `CLAUDE.md`); no invented facts; >= 2 independent sources per checked figure.

## 12. Taste
`Taste: house. Applies: T01–T08, T10, T12, T13–T17, T18–T21, T22, T23. Overrides: none.`
- Client loves (`bryan.md`): NYT *The Untold Story of Sushi in America* (2021) scrollytelling; big illustrated DK-style reference books (*FIREARMS*, *THE GREATEST BATTLES*).
- Client hates (`bryan.md`): generic "globalhomo" AI web look, rounded cards everywhere, anything that reads like homework.

## 13. Craft bar
Default (`CRAFT.md`).

## 14. Technical
Repo defaults (`CLAUDE.md`): single offline HTML file, embedded open-licensed fonts, text alternatives, prints cleanly, tested in Chromium. Plus Watch / Story Mode playback controller (`prefers-reduced-motion` respected).

## 15. Deliverables
- `pieces/bubblegum-flavor.html` (with embedded fonts and GoatCounter view counter)
- Linked from `index.html`

## 16. QA
Default (`TEMPLATE.md` §16) + Chromium desktop/phone checks + Watch Mode playback checks + isolated fresh-eyes review on stills and final build + `check_offline.py` + `check_stage_reads.py`.

## 17. Approval and success
- **Sign-off:** Bryan Murphy.

## 18. Open questions
- None blocking research; confirm final brief + outline + stills together before `Stage: build`.

## Decisions log
- 2026-12-04 · Format: ProofEr interactive data essay (with guided play / video-style mode); Audience/Tone: curious general readers & food nerds, playful/sharp/slightly irreverent; Budget: deep (`ask_question` Round 1) · Created `proj/bubblegum-flavor/brief.md` at `Stage: interview`.
- 2026-12-04 · Video mode: built-in "Watch / Story Mode" bar (pauseable/scrubbable beat playback with captions alongside normal scrolling); Aesthetic: penny-candy patent & lab ledger; Bubble physics & texture mechanics: full main section (`ask_question` Round 2) · Locked brief for autonomous research and moved to `Stage: research`.
- 2026-12-04 · Approved 7-beat outline and Penny-Candy Patent & Lab Ledger stills (`ask_question` layout sign-off) · Marked `layout.md` `APPROVED` and advanced to `Stage: build`.
