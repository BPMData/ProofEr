# Brief: columbian-foodways

Status: APPROVED 2026-12-02 by Bryan Murphy · Stage: published · Mode: from scratch · Budget: deep · Client: Bryan Murphy · Sign-off: Bryan Murphy
Usage: pending · session budget tracking starts after brief approval

_Written from `brief/TEMPLATE.md`. **ASK** = missing, **DRAFT** = Claude's draft, **Claude's call** = delegated by the client._

## 1. The ask
- **Topic:** How the Columbian Exchange changed foodways in the Old World — a broad geographic sweep across Europe, Africa, and Asia generally, paired with deep dives into **Ireland** (pre-potato), **Italy** (pre-tomato), **Thailand** (pre-chili), **West Africa** (pre-cassava/maize/peanut/chili, including the direct and largely involuntary transatlantic slave-trade exchange), and **India** (pre-chili/potato/tomato; research may refine exact regional focus). Additional spotlight countries may be added if research surfaces a compelling case.
- **Format:** Long-form interactive data essay (scrolling, geographic, sourced).
- **Audience:** General, intelligent, well-read online readers.
- **Depth:** Calibrated to *Sicilian Folk Magic* and *Knife Country* — NOT as hyper-detailed/intense as *Clay Cookware*.
- **Where it's seen:** Published on the ProofEr site (`pieces/columbian-foodways.html`, linked from `index.html`).

## 2. Purpose and tone
- **Know / Feel / Do:** **DRAFT** — *Know* that iconic "timeless" Old World cuisines are post-1492 remixes; *Feel* delighted surprise at what kitchens tasted like before and how far ingredients traveled; *Do* look at a plate of curry, red sauce, or spuds and trace its continents.
- **Tone words:** Educational, fun, informative, geographic.
- **Must NOT feel like:** Reading an academic journal article or a book report.
- **Voice:** Bryan's conversational, curious, clause-heavy voice with colons, semicolons, and dry humor (`taste/house.md` T14; `brief/clients/bryan.md`).

## 3. How it's read
- **Medium & setting:** Laptop and phone online, read alone, scrolling at the reader's own pace (usual online-essay defaults).

## 4. The subject
- **Premise:** Old World cuisines we treat as ancient and unchanging (Irish food without potatoes, Italian food without tomatoes, Thai food without chili peppers) are post-1492 inventions. What did those kitchens actually look and taste like before New World crops arrived, and how did the Exchange reshape Europe, Africa, and Asia?
- **Guardrails & framing:** Soberly acknowledge the massive human costs of the Columbian Exchange (disease, conquest, and the transatlantic slave trade) and briefly note how Old World foodways also changed New World diets, without derailing the main focus on Old World foodways. Follow where the research leads; keep debunked legends as explicit myth-checks (`T10`, `T23`).

## 5. The questions the numbers must answer
| # | Question | Weight | Why it matters to the reader |
|---|---|---|---|
| Q1 | Geographic primer & broad sweep: Which major New World crops (potato, tomato, chili pepper, maize, cassava, sweet potato, cacao, peanut, beans, squash) moved to Europe, Africa, and Asia, along which maritime routes/ports and timelines, and how did they reshape calories, populations, or regional cuisines broadly? | main | Gives the animated fly-over map and global context before zooming into individual kitchens |
| Q2 | Pre-potato Ireland: What did Irish food actually look and taste like before the potato arrived (~late 1500s) and took over as a staple (1600s–1800s), and how did the potato change calories, land use, and vulnerability? | main | Answers the first client mystery with concrete pre-1500 diet evidence |
| Q3 | Pre-tomato Italy: What did Italian cooking look and taste like before the tomato arrived (1500s) and entered everyday pasta/pizza sauces (1700s–1800s), and why did Italians distrust or treat it as ornamental/elite for so long? | main | Answers the second client mystery and busts the "timeless red sauce" myth |
| Q4 | Pre-chili Thailand: What did Thai food taste like—and where did its heat come from—before Portuguese traders brought *Capsicum* chilies in the 1500s–1600s, and how did chilies displace or layer onto older aromatics and spices? | main | Answers the client's biggest curiosity ("what the HELL did Thai food look like before the Chili pepper???") |
| Q5 | West Africa: What did West African foodways look like before New World crops (cassava, maize, peanuts, chilies, tomatoes) arrived via direct—and largely involuntary, transatlantic slave-trade—exchange, and which specific region/cuisine makes the sharpest case study? | main | Covers Africa's most direct exchange with the Americas honestly and specifically |
| Q6 | India: What did Indian cooking and heat profiles look like before New World chilies, potatoes, and tomatoes arrived (via Portuguese Goa and coastal/Mughal trade), and how did they transform regional dishes? | main | Traces how India absorbed New World staples and heat into an already spice-rich culinary world |
| Q7 | Framing side note: What is the sober baseline scale of the human cost of the Columbian Exchange (disease, conquest, transatlantic slave trade) and the reverse flow (Old World crops/livestock reshaping New World diets)? | side | Honors the true historical context upfront without hijacking the Old World foodways focus |

## 6. Research plan
- **Tools:** Automated multi-pass parallel deep research + gap-fill/fact-check passes run by ProofEr's sub-agents (`auto-piece` pipeline), enforcing `>= 2` independent primary/secondary sources per checked figure into `proj/columbian-foodways/figures.md`. No external research tools (per Bryan's override of `T05`).
- **Prompts & checked figures:** Ready to write and launch once this brief is approved. Checked figures will live in `proj/columbian-foodways/figures.md`.

## 7. Structure and reading order
- Opening framing + animated geographic primer/sweep (Europe, Africa, Asia), followed by the five regional/country "before & after" deep dives (Ireland, Italy, West Africa, India, Thailand — exact order and any additional spotlight finalized at `Stage: layout`), closing with Sources and "About these numbers".

## 8. Brand and contrast
- **Concepts to pitch (`Stage: concepts`):** Pitch 2–3 visual directions after research, explicitly featuring Bryan's requested **classic History Channel / National Geographic animated map fly-over** hero mechanic (route lines growing from a pinned starting city, pins dropping at key junctions/ports, landing at the final destination, globe/atlas fly-over feel).
- **Color & contrast:** Light "paper" grounds by default (`T12`) unless a pitched direction earns an exception; all text/background pairs must pass WCAG AA (`T07`).

## 9. Language
- English-only, with historical dish/crop names explained inline or behind drill-downs (`T15`).

## 10. Call to action and credit
- Published on the ProofEr site (`pieces/columbian-foodways.html`, linked from `index.html`) under Bryan Murphy, ending with Sources and "About these numbers".

## 11. Hard limits
- Standard ProofEr rules (`brief/CONTENT.md`, no invented facts, open-licensed fonts/media only).
- Dignity on human subjects: treat famine, Indigenous depopulation, and the transatlantic slave trade soberly—never gamified or sensationalized.

## 12. Taste
`Taste: house. Applies: T01–T04, T06–T08, T10, T12–T23. Overrides: T05 (external research tools skipped — Bryan: "You're better at it than the external tools, honestly. You do it."; independent cross-checking enforced via multi-pass parallel workers and >= 2 independent sources per figure).`
- **Client's named loves & hates (`brief/clients/bryan.md`):** Loves NYT's *"The Untold Story of Sushi in America"* (2021) scrollytelling, big illustrated reference books (DK-style *FIREARMS*, *THE GREATEST BATTLES*), and classic History Channel / National Geographic animated globe-flyover route maps (pinned origin, growing line, junction pins, destination pin); hates the "globalhomo" default AI web look, rounded cards everywhere, and anything that reads like homework.
- **Depth benchmark:** Matches *Sicilian Folk Magic* and *Knife Country*; avoids the hyper-detailed density of *Clay Cookware*.

## 13. Craft bar
Default (`CRAFT.md`); this piece adds or relaxes: none.
- One message a reader could repeat after five seconds; everything else supports it.
- The chart form chosen for the question, not for novelty; honest scales; direct labels over legends.
- One visual idea grown from this subject that makes the numbers felt, not just shown (here: the animated route fly-overs and before/after kitchen comparisons).
- Uncertainty shown honestly (ranges, "about", notes), never hidden for a cleaner look.
- Dignity on human subjects: people are never decoration, never gamified.

## 14. Technical
Repo defaults (`CLAUDE.md` "Rules for every piece"): one offline HTML file, embedded open-licensed fonts, text alternatives, prints cleanly, invisible GoatCounter ping via `tools/add_view_counter.py`, tested in Chromium (`brief/clients/bryan.md`). Exceptions: none.

## 15. Deliverables
- Single offline HTML essay at `pieces/columbian-foodways.html`, linked from `index.html` on GitHub Pages.
- Desktop + mobile Chromium QA screenshots and isolated fresh-eyes review receipts in `proj/columbian-foodways/`.

## 16. QA
Default checks from `brief/TEMPLATE.md` §16 (facts traced to `figures.md`, sources & "About these numbers", honest charts, legibility, WCAG AA contrast, `tools/check_offline.py` + `tools/add_view_counter.py`, accessibility & reduced motion, print preview, taste check, short QA report).

## 17. Approval and success
- **Sign-off:** Bryan Murphy (solo sign-off).
- **Success:** Feels like an engaging, geographic, illustrated deep dive you'd send to a curious friend—not a textbook or journal paper.

## 18. Open questions
None — ready for brief approval.

## Decisions log
- **2026-12-02 · Round 1 (Bryan):** Audience is "A general, interested audience. You can assume they're intelligent and well-read, but let's try not to be AS hyper-detailed as the i.e. clay cookware info-essay... The sicilian and knife-making essays are good examples of the level I'd like to look in." · Set depth benchmark and audience in §1, §12.
- **2026-12-02 · Round 1 (Bryan):** Tone is "Educational, fun, informative, geographic. It should NOT feel like reading an academic journal article or a book report." · Set tone and exclusions in §2.
- **2026-12-02 · Round 1 (Bryan):** Budget is "Let's go deep... I believe I set your sub-agents to use Hydrogen, so they shouldn't use that much usage even if there's a number of them. Don't go crazy but take the time and effort you need." · Set `Budget: deep` in header.
- **2026-12-02 · Round 2 (Bryan):** Spotlights & framing: "Yes, you can acknowledge the massive human costs, as well as how Old World foodways changed the New World diet, without derailing the focus. If a new country of interest suggests itself as we research, it's fine to add a fourth or fifth. We probably SHOULD have at least one African country, and west africa makes the most sense as it had the most direct exchange with the new world (involuntarily in many cases), and I was actually going to specifically suggest India or Sichuan, probably India." · Added West Africa and India as `main` deep dives in §1/§5; added sober framing of human costs and Old→New reverse flow as a `side` note (Q7).
- **2026-12-02 · Round 2 (Bryan):** Visual direction: "classic History Channel and Natural Geographic videos... animated fly-overs of the map... with the line growing from the starting city (the starting city marked by a pin), pins appearing at key junctions and cities, a pin at the final destination, etc. Like you're kind of flying over a globe. But yeah give me a few visual directions including that one as hero templates." · Logged animated fly-over map mechanic as a hero concept requirement in §8, §12.
- **2026-12-02 · Round 2 (Bryan):** Research & defaults: "You're better at it than the external tools, honestly. You do it. Also yes, all the usual online-essay defaults." · Overrode `T05` in §12 to use automated multi-pass parallel research workers (`>= 2` independent sources per figure); confirmed English-only, online laptop/phone, ProofEr publication under Bryan Murphy, solo sign-off.
- **2026-12-02 · Brief approval (Bryan):** "Sounds great, let's do it" · Marked brief APPROVED and advanced to Stage: research.
- **2026-12-02 · Concept & map approval (Bryan):** "B looks the best so far, if still not really 'old, tacticle, physical presence' feeling, but I still want the illustrated/animated flyover effect at some point in the info-essay. Also, don't waste your time drawing those (pretty awful lmao) map shapes by hand. `/Users/murphb/Documents/Github/ChefBot/assets/maps/source` has detailed maps for the entire planet and i can always download more of those shapefiles too" · Approved Option B upgraded with tactile physical rag-paper/engraved presence + animated fly-over map using Natural Earth 1:10m shapefiles; advanced to Stage: build.
- **2026-12-09 · Flyover review (Bryan):** "the new flyover looks much better but something got mega fucked up with drawing the lines, it's moving all over the place and almost never matching the flying dot, + there's that bit at the edge of the map of manila that was never part of the flight plan?" · Line now drawn as an exact cut of the route at the dot; the Pacific galleon branch (Acapulco → Manila → Fujian) now draws itself after the main route lands instead of appearing unannounced.
- **2026-12-09 · Scope (Bryan):** "fix the flyover lines but nothing else. anotehr problem was this one was lacking in images when it's the perfect info essay for lots of photos of food and ingredients. so just fix the flyover thing for now" · Pacing rework (Knife Country-style full-screen figures) set aside; food and ingredient photos logged as a later round.
- **2026-12-09 · Pacific galleon line (Bryan):** "Follow the Pacific line" (picking Claude's suggestion that the camera should fly the Manila galleon route, then pull back to show both routes) · Chili route now holds on the whole map after landing, zooms to Acapulco, flies the camera along the galleon line to Manila and Fujian (quick dip where it crosses the map's edge), then pulls back to the full route.
- **2026-12-09 · Maize line (Bryan):** "Do the maize line too" (picking Claude's offer of the same camera flight for the Africa route) · Africa route now zooms to Mesoamerica after landing, flies the camera along the maize crossing to São Tomé with its own dot, then pulls back to the full route.
