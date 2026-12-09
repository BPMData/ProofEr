# Fresh-Eyes Visual & Factual Review: `columbian-foodways` Stills

**Scope inspected:** `proj/columbian-foodways/brief.md`, `proj/columbian-foodways/figures.md`, and the 4 PNGs in `proj/columbian-foodways/stills/` (`concept-a-expedition-atlas.png`, `concept-b-botanical-herbarium.png`, `concept-c-port-dispatch.png`, `still-thailand-dense.png`). No HTML, CSS, JS, or `layout.md` files were inspected.

---

## 1. Layout, Typography, Contrast & Encoding

### `concept-a-expedition-atlas.png`
- **25% scale & legibility:** Pass. Main headline (`Nothing on the menu was always there.`) and active route tab read cleanly.
- **Overlap / clipping:** None broken. `Lisbon · c. 1493–1500s` and `Goa · 1510* / 1580s` boxes touch coastline strokes without obscuring text.
- **Contrast (WCAG AA):** Generally strong; verify exact hex contrast of muted `EQUATOR` label and dashed equator line against the pale blue-gray ocean fill.
- **Unexplained / color-only encoding:**
  - An unlabeled olive/gold dashed arc connects South America (Brazil) to `Elmina / Guinea · 1500s` with no entry in the top-right legend (`Origin Pin`, `Port Junction`, `Destination`).
  - Legend markers rely on colored circles of identical shape (black, gold, red) rather than distinct shapes/glyphs alongside color.

### `concept-b-botanical-herbarium.png`
- **25% scale & legibility:** Pass on main headline (`The Impossible Kitchens Before 1492`).
- **Overlap / clipping defects:**
  - On the `Routes of the Old World Transformation` map, the labels `Lisbon / Seville`, `Goa`, and `Ayutthaya` sit directly across dark polygon border strokes and route lines, degrading legibility.
- **Contrast (WCAG AA):** Verify the italic rust-gold `Tabula I · Post-1492 Old World Kitchens` and small amber section kickers against the warm cream paper (`#f7f3e8`-range) to ensure `>= 4.5:1`.
- **Unexplained / color-only encoding:**
  - The map has **no legend** and leaves the Mesoamerica origin pin and Cape of Good Hope pin completely unlabeled. Pin roles (dark green vs. brown) are distinguished by color only.

### `concept-c-port-dispatch.png`
- **25% scale & legibility:** Pass on headline (`THE POST-1492 REMIX OF OLD WORLD FOOD`).
- **Overlap / clipping / geography defects:**
  - **Missing British Isles & misplaced Ireland pin:** The map omits Great Britain and Ireland polygons; the `IRELAND` pin sits on the western edge of continental Europe (Bay of Biscay / Iberia-France coast).
  - Map labels `GOA` and `SIAM` are very small and overlap polygon borders/route strokes.
- **Color-only / unlabelled encodings:**
  - The 3 shipping arcs use distinct dash patterns (solid rust, dashed navy, dotted black—good for non-color differentiation), but there is **no legend** identifying which crop/route each line represents.
  - The 5 left-column clearance stamps alternate rust-red and dark-blue borders (`LAS PALMAS 1567` red, `PISA 1544` blue, `ELMINA 1555` red, `GOA 1510*` blue, `AYUTTHAYA 1516*` red) with no apparent data mapping, creating false color-coding noise.

### `still-thailand-dense.png`
- **25% scale & legibility:** Pass on headline (`What did Thai food taste like before the chili pepper?`).
- **Overlap / clipping:** None.
- **Contrast (WCAG AA):** High contrast overall; verify the rust-red uppercase heading (`THE LINGUISTIC HIJACK: PHRIK VS. PHRIK THAI`) on the warm tan callout fill meets `>= 4.5:1`.
- **Chart encoding defects:**
  - In `Pure Capsaicin vs. Old World Heat Compounds`, `Piperine` is labeled `~100,000–200,000 SHU (~1% of capsaicin)` (an interval whose upper bound `200,000` exceeds `[6]-Shogaol`'s `150,000`), yet it is drawn as a single solid bar visually shorter than/equal to `[6]-Shogaol` with no range whisker or uncertainty band showing the `100k–200k` span.

---

## 2. Facts, Dates, Units & Charts (vs. `figures.md`)

### `concept-a-expedition-atlas.png`
- **Unverified claim (`ORIGIN · MESOAMERICA`):** Reads `Domesticated ~6,000–8,000 BP`. `figures.md` (`F15`) cites Perry et al. (2007) for chili but **never records `~6,000–8,000 BP`** (only `F13` has `~8000–5000 BCE` for Andean potatoes). Either add a checked origin-date row to `figures.md` or remove the unverified BP range.
- **Verified matches:** `Lisbon · c. 1493–1500s`, `Elmina / Guinea · 1500s`, `Goa · 1510* / 1580s`, `Malacca · 1511*`, `Ayutthaya (Siam) · Portuguese treaty 1511–16* · Nam phrik 1854`, `*1510–1516` footnote, and `phrik` narrative all match `F15`, `F35`, `F38`, `F39`.

### `concept-b-botanical-herbarium.png`
- **Misleading / inconsistent date (`Italy | Before 1839`):** The Pre-1492 Kitchen Ledger labels Italy's pre-tomato era (`Cinnamon-butter pasta & white pizza`) as `Before 1839`, while every other row uses first-contact/port-opening dates (`Before 1590s`, `Before 1534`, `Before 1510`, `Before 1516*`). In `figures.md`, tomatoes reached Italy by `1544`/`1548` (`F27`) and Latini published tomato sauce in `1692` (`F28`); `1839` is only Cavalcanti's Neapolitan pasta-sauce appendix.
- **Dangling footnote (`Before 1516*`):** Thailand's row carries an asterisk (`Before 1516*`), but the page has **no `*` footnote** explaining that `1516` is a Portuguese treaty opening rather than chili cultivation (`F15`).
- **Map title vs. content mismatch:** Map is titled `Routes of the Old World Transformation` (plural) and sits beside Potato, Tomato, and Chili cards, yet plots only the single `Mesoamerica → Lisbon/Seville → Cape → Goa → Ayutthaya` chili arc.
- **Minor accuracy / uncertainty:**
  - `65.8%` (`Foreign-crop calories worldwide (1961–2011)`) matches `F05` accurately (good that it avoids claiming Americas-only), though it omits the `±1.8%` uncertainty bound (`brief.md` §13).
  - In the Thailand ledger row, listing `Phrik thai` under "Pre-1492 Kitchen Ledger" is slightly anachronistic without an inline gloss (`F39`: before chilies, black pepper was simply `phrik`).

### `concept-c-port-dispatch.png`
- **Factual conflation (`PISA 1544` stamp):** Conflates two distinct `F27` milestones into a port-of-entry stamp: Mattioli's `1544` herbal was published in **Venice**, while the **Pisa** Medici court letter is **Oct 31, 1548** (`F27`).
- **False maritime geography on map:** Because `IRELAND` is the only European pin on the map, the solid rust-red chili arc draws `Mesoamerica → Ireland → Elmina → Cape → Goa → Siam`—falsely routing Portuguese Asian spice/chili traffic through Ireland instead of Lisbon (`F15`). Meanwhile, Italy (`PISA 1544`) has no pin or arc on the map at all.
- **Unexplained header date (`1493–1957`):** `1957` matches `F40` (`1955–1957 Mittraphap Highway`), but nothing in Option C explains why the range ends in 1957.
- **Minor precision check:** `LAS PALMAS 1567` says `First European export ledger 1567` (`F13` records Las Palmas, Canary Islands → Antwerp export Nov 28, 1567; geographically North Atlantic/Canaries rather than continental Europe).

### `still-thailand-dense.png`
- **Unverified sub-regional origins (`Som Tam Thai` cards):** `figures.md` (`F40`) lists the 4 New World crops (`Carica papaya`, `Capsicum`, `S. lycopersicum`, `Arachis hypogaea`) and `F14` gives `Wild Peru/Ecuador, domesticated Mesoamerica` for tomato, **but `figures.md` does not record `Mesoamerica` (papaya), `Meso/S. America` (chili), or `Bolivia/NW Arg.` (peanut)**. Add these to `figures.md` with `>= 2` sources before shipping.
- **Minor unit & citation omissions:**
  - `Unit & fairness note` states `Whole peppercorns hold only ~2–9% piperine by weight`—that applies to *Piper nigrum* (`~2%–9%`), omitting *Piper longum*'s lower `~0.3%–2%` (`F42`) even though the chart row covers `Black & long pepper`.
  - Bottom `Sources:` line omits `La Loubère (1691)` (cited inline), `Reid (1988)`, and `Riera et al. (2009)` (source of the `TRPV1 EC50 ≈ 0.7 µM` figure in the note).
- **Verified matches:**
  - `MYTH CHECKED` tags present both in top-right badge (`M05`) and bottom-right box (`M06`), satisfying `T10`.
  - Zero-baseline `0–16,000,000 SHU` bar lengths and percentages (`16,000,000`, `150,000 / 0.94%`, `~100,000–200,000 / ~1%`, `60,570 / 0.38%`), `EC50` comparison (without inventing a grains-of-paradise SHU bar, per `F44`), linguistic hijack (`F39`), and `Som Tam` cookbook/highway chronology (`F40`) all match `figures.md`.

---

## 3. Landmines (`brief.md` §4 / §8 / §11) & Concept Distinctness

- **Landmines:**
  - Human-cost dignity (`brief.md` §11): Clean across all 4 stills; no gamification or trivialization of famine, depopulation, or the slave trade.
  - Paper grounds (`T12`): All 4 stills use light paper grounds.
  - Hero fly-over mechanic (`brief.md` §8): Only `concept-a` shows the interactive multi-route fly-over selector (`1–4`) and origin/junction/destination pin system requested by the client; `concept-b` and `concept-c` depict single static map frames without route controls (ensure any selected B/C direction would still integrate the animated fly-over mechanic).
- **Distinctness of Concepts A, B, and C:**
  - **`concept-a`** is genuinely distinct structurally: a full-bleed interactive atlas hero with top route tabs and overlaid dispatch/origin/destination cards.
  - **`concept-b` and `concept-c`** have distinct typographic and micro-component personalities (classical engraved double-rule plate + botanical specimen cards + ledger table in **B** vs. uppercase newsprint broadsheet + boxed cargo stamps + KPI strip in **C**), **but share the same macro 2-column layout skeleton** (header over left text/list column + right square-map-above-summary column) and **the exact same 5-polygon schematic map silhouette** (missing the British Isles in both). If distinctness needs sharpening before final client selection, B or C's spatial structure and map geometry should diverge further rather than reusing the same split frame and base map.
