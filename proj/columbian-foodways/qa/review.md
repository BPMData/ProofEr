# Final QA Review: columbian-foodways

**Scope inspected:** `proj/columbian-foodways/brief.md`, `proj/columbian-foodways/figures.md`, `proj/columbian-foodways/layout.md`, and rendered screenshots `proj/columbian-foodways/qa/hero_desktop.png` (`1440×900`), `desktop.png` (`1440×9502`), and `phone.png` (`390×18321`).  
**Outcome:** **Fixes needed** — strong desktop typography, contrast, zero-baseline charts, and sober human-cost framing, with **3 layout/clipping defects on `phone.png`**, **1 omitted chart specified in `layout.md`**, and **a few unchecked narrative details** absent from `figures.md`.

---

## 1. Layout, Type, Contrast & Encodings

### Observed Defects
1. **Phone — Clipped bar label in Plate IV (West Africa):** In *"West African Crop Yields & Cassava Detoxification"* (`phone.png` around `y=10312`), the Cassava red bar (`128px` wide, `x=178..305`) clips its white inside-bar label at the right edge: only `"10–15 t/ha (improved 20"` is visible, truncating `"-40+)"`. (Desktop renders the full label cleanly inside the `256px` bar.)
2. **Phone — Mid-word line breaks & tight table gutter:**
   - In Plate IV *"Kitchen Remixes & The Provisioning Debate"* (`phone.png` around `y=11134–11158`), `"Thieboudienne"` wraps mid-word (`"Thieboudie"` / `"nne"`) and abuts `"native greens"` in the adjacent column with only ~2–3 px horizontal clearance.
   - In Plate VI *"Case Study · 4 New World Crops in Som Tam Thai"* (`phone.png` around `y=16016–16031`), the table header `"INGREDIENT"` breaks mid-word across two lines (`"INGREDI"` / `"ENT"`).

### Passing Checks
- **Headline & 25% scale:** `"Nothing on the menu was always there."` reads cleanly at 25% scale on both desktop and phone; hierarchy across `Folio I–II` and `Plate I–VII` is clear.
- **WCAG AA contrast:** Sampled foreground/background pairs across `desktop.png` pass WCAG AA cleanly (headers/eyebrows `6.38:1`–`8.73:1`, hero/card/body copy `8.77:1`–`14.92:1`, `MYTH CHECKED` white-on-red badges `8.46:1`, marginalia `8.29:1`, Sources section `14.92:1`).
- **No color-only encodings:** Map uses distinct marker shapes (origin square, port diamond, destination bullseye), dashed vs. solid lines, and direct text labels; bar/line charts use direct value labels; Ireland Population SVG labels (`~1700`–`1851` and `"Shaded = hearth-tax range"`) remain legible without line collisions on both desktop and phone.

---

## 2. Facts, Charts & Required Elements

### Observed Defects
3. **Unchecked contextual details not present in `figures.md` (`checked` rows):**
   - **Plate V (India):** `"Vasco da Gama reached Calicut (1498)"`, `"Afonso de Albuquerque"`, `"vilayati baigan ('foreign eggplant')"`, and `"Bengal, Simla, and the Nilgiris"` do not appear in `figures.md` (`F35` records `Goa conquered 1510`, `Roxburgh 1814`, and `British EIC push 1780s–1830s` without those specifics).
   - **Plate VI (Thailand):** `"Sukhothai (1238–1438)"`, the quoted Ramkhamhaeng line `("In the water there are fish, in the fields there is rice")`, and `"Isan"` (in the `M06` Mittraphap Highway note) are not in `figures.md` (`F37` states `rice & freshwater fish (Ramkhamhaeng Inscription 1292 CE)` without the dynasty span or verbatim quote; `F40` omits `"Isan"`).
   - **Plate II (Ireland):** `"first documented in Clare in 1808"` adds County `"Clare"`, which is not in `F19` (`Dutton (1808)` / `1808–1845 Lumper monoculture`).

### Passing Checks
- **Checked figures (`F01`–`F44`) & myths (`M01`–`M10`):** All core figures, dates, citations, caveats (`*` port-opening footnotes, `65.8% (±1.8%)` foreign-crop caveat, `TRPV1 EC50 ≈ 0.7 µM` for `6-paradol` with no invented SHU bar), arithmetic ratios (`0.38%` and `0.94%` of `16M SHU`, `8.18M` and `6.55M` rounded from `F23`), and `MYTH CHECKED` pills (`M09`, `M03`, `M01`, `M02`, `M07`, `M08`+`M10`, `M05`+`M06`) match `figures.md`. (Note: `M04` is refuted in Plate II's opening prose without a separate `MYTH CHECKED` pill, matching `layout.md` §4's chart specification.)
- **Chart honesty:** All bar charts (Ireland calorie/acre ratio, West Africa crop yields, Thailand Scoville comparisons) and the Ireland 1700–1851 population line chart start at a zero baseline and carry explicit units (`t/statute acre`, `t/ha`, `SHU`, `M` population).
- **Sources & "About These Numbers":** Present as Plate VII at full body contrast (`14.92:1`), covering all 5 methodological/uncertainty notes and section-by-section primary/scholarly citations.

---

## 3. Landmines & Layout Compliance

### Observed Defects
4. **Missing planned chart in Section 3 (`layout.md` §3 mismatch):** `layout.md` §3 specifies *"3-column Continental Cards + Sorted Zero-Baseline Share Bars (FAOSTAT/Khoury regional shares)"*, but Plate I renders only the 3-column Continental Cards (`25%–26%`, `30%–55%`, `>75%`) and text—the sorted zero-baseline share bars chart is absent.

### Passing Checks
- **Landmines (`brief.md` §4, §11):** Warm light rag-paper ground (`T12`) is maintained throughout; `Folio II · Context` presents Indigenous demographic collapse (`F01`–`F02`) and transatlantic slave trade totals (`F03`) soberly in calm whitespace with zero gamification or sensationalism.
- **Section order:** All 9 sections planned in `layout.md` appear in reading order (Hero & Fly-Over Atlas → Price of the Crossing & Reverse Flow → Continental Sweep → Ireland → Italy → West Africa → India → Thailand → Sources & "About These Numbers").

---

## Addendum — Targeted Verification Pass (2026-12-02)

**Outcome:** **Fixes needed (1 new map defect)** — all **4 prior defects** in this review are verified **FIXED** across `figures.md`, `desktop.png` (`1440×10120`), and `phone.png` (`390×19145`), with **1 new geographic/map defect** observed in the updated Hero Atlas screenshots (`hero_desktop.png`, `desktop.png`, `phone.png`).

### Prior Defects — Verification
1. **Phone Plate IV Cassava bar clipping — FIXED.** On `phone.png` (`y=11198..11218`), the inside-bar label was shortened to `"10–15 t/ha"` (`x=183..238`), fitting cleanly inside the `128px` red bar (`x=178..305`), while `"(improved 20–40+)"` moved to the left-column subtitle (`"Realized WA (improved / 20–40+)"`).
2. **Phone mid-word table breaks & tight gutters — FIXED.** On `phone.png`:
   - Plate IV *"Kitchen Remixes & The Provisioning Debate"* wraps `"Jollof /"` and `"Thieboudienne"` cleanly across lines with no mid-word break and a `16px` gutter (`x=125..141`) before `"Broken rice / native greens"`.
   - Plate VI *"Case Study · 4 New World Crops in Som Tam Thai"* renders `"INGREDIENT"` on a single line (`x=46..105`) with `15px` clearance before `"BOTANICAL NAME"` (`x=120..204`).
3. **Unchecked contextual details vs. `figures.md` — FIXED.** `figures.md` now records Vasco da Gama (`1498`), Afonso de Albuquerque (`Nov 1510`), *vilayati baigan*, and `Bengal / Simla / Nilgiris` (`F35`); `Sukhothai (1238–1438)` and the verbatim Ramkhamhaeng quote (`"In the water there are fish, in the fields there is rice"`) (`F37`); `Isan` (`F40`); and `County Clare` (`F19`). All Plate I bar values match `F05`, `F08`, `F09`, and `F10` with explicit scope caveats.
4. **Missing Plate I Sorted Zero-Baseline Share Bars (`layout.md` §3) — FIXED.** Both `desktop.png` (`y=2600..3140`) and `phone.png` (`y=4431..5220`) now render *"SORTED REGIONAL & GLOBAL CROP SHARES · ZERO-BASELINE (0%–100%)"* with 7 descending zero-baseline bars (`>75%` down to `30%–50%`), hatched range-span extensions, and Khoury et al.'s non-Americas-only scope note.

### New Defect Found
5. **Hero Atlas (`hero_desktop.png`, `desktop.png`, `phone.png`) — Wrong-way Pacific Galleon arc & detached `Manila 1565 → Fujian 1593` label:**
   - **Geographic path error:** The dashed brown `Pacific Galleon / Branch` line (`F17`: Acapulco → Manila → Fujian) leaves the `Mesoamerica` pin heading **east across the Gulf of Mexico, Atlantic Ocean, Africa, Arabia, and northern India**, cutting directly behind/through the `Ayutthaya · 1516* / 1854` red pill (`hero_desktop.png` around `x=1027..1180, y=830..845`) instead of wrapping westward across the Pacific Ocean off the left map edge and re-entering from the right edge to Manila.
   - **Label placement & mobile legibility:** On `hero_desktop.png` / `desktop.png`, the `Manila 1565 → Fujian 1593` pill (`x=1042..1161, y=775`) clears `Ayutthaya · 1516* / 1854` vertically, but floats ~60–90 px north over NE China/Sea of Japan with no connector to the Manila/Fujian pins while the `Ayutthaya` red pill crowds/crosses the Manila–Fujian segment underneath it. On `phone.png` (`y=1150..1195`), the scaled SVG map renders `Manila 1565 → Fujian 1593` and sibling map pills at ~4–5 px cap height, unreadable without zooming.

---

## Final Sign-Off — Pacific Galleon & Full Verification Pass (2026-12-02)

**Outcome:** **PASS** — Isolated fresh-eyes reviewer (`58fd4ea8`, inspecting only `figures.md`, `qa/review.md`, `hero_desktop.png`, `atlas_check.png`, `desktop.png`, and `phone.png`) verified Defect #5 resolved with **0 remaining defects or regressions**:
- **Pacific Galleon arc fixed:** Starts at the Acapulco circle pin on Mexico's Pacific coast, wraps **westward** off the left Pacific edge, and re-enters from the **right** Pacific edge into Manila and north to Fujian; no dashed line crosses Africa, Arabia, India, or `Ayutthaya`.
- **Map pins & labels clean:** `Mesoamerica (~6,000–8,000 BP)`, `← Acapulco 1565 (Pacific Galleon)`, `Lisbon · c. 1493–1500s`, `Elmina · 1500s`, `Cape of Good Hope`, `Goa · 1510* / 1580s`, `Malacca · 1511*`, `Ayutthaya · 1516* / 1854`, and `Manila 1565 → Fujian 1593` have zero overlaps and clear geographic anchoring.
- **Mobile & desktop stop-chain legibility:** Hero Atlas caption now prints the full `STOPS:` text chain cleanly on both `desktop.png` and `phone.png`, while Plate I, Plate IV, and Plate VI fixes remain intact.
- **Fact & date match:** All map pins, dates (`*` caveat semantics), legend entries, and top specimen cards match `figures.md` (`F11`–`F17`, `F27`–`F28`, `F35`, `F38`–`F39`).
