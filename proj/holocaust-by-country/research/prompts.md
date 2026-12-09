# Research: holocaust-by-country

No new research prompts for the original 22-country table. The piece was researched and verified by Bryan before ProofEr existed (the same method: two independent tables per country plus linked country sources). This folder records that work so the motion essay can pass the figures gate:

- `A-history-place-table.md`: main table (The History Place, "Statistics of the Holocaust"), extracted by script
  from the published page's data on Dec 1, 2026.
- `B-ushmm-table.md`: second table (USHMM, "Jewish Losses during the Holocaust: By Country"), extracted the same way.
- `C-spotcheck.md`: a light research-worker spot-check (Dec 1). Both sites were blocked by this session's network, so
  it used search results only: the total row and Poland match; nothing differed; the rest is unchecked.

If a figure is added for the film that isn't in `../figures.md`, write a prompt here and research it like any new
figure (two independent sources).

---

## Round 2 (Dec 7): the takeaway's second layer

Working takeaway (DRAFT): where Germany ruled directly, nobody local could say no; where a country kept its own
government, the outcome turned on what that government chose. The question here is **why governments that could
choose chose so differently**, and what shaped that. Nothing found here goes on screen until it has two independent
sources in `../figures.md`. Worker reports go in `workers/pass1/`; Bryan's ChatGPT report goes in
`chatgpt-prewar-antisemitism.md`.

Rules for every prompt: cite every claim (title, author or institution, year, page or chapter, link); scholarly works,
archives and memorial institutions (USHMM, Yad Vashem, national commissions) before journalism; where historians
disagree, give each view with its source and say why they differ; flag single-source claims; no unsourced numbers.

### W1: Comparative explanations (sonnet)
What do comparative studies say explains why some governments with real autonomy handed Jews over and others refused?
Start with Helen Fein, *Accounting for Genocide* (Free Press, 1979): her measures (SS control zones vs. collaborating
states, prewar antisemitism, church protest, timing) and findings, from the book or from reviews and summaries that
quote it. Then later comparative work (e.g. on Western Europe: Griffioen & Zeller; on the satellite states: Hilberg's
chapters, Raul Hilberg's *Destruction*; others you find), and the main critiques. Output: a table of factor → which
scholars argue it → evidence → counter-cases.

### W2: Governments that killed or deported on their own (sonnet)
Romania, Slovakia, and (as context only) the Independent State of Croatia. For each: what drove the government's own
killing or deportation (regime ideology, prewar antisemitism and antisemitic laws, territorial nationalism and lost or
regained provinces, Jews cast as Soviet or Hungarian, economics/robbery), and why each stopped or changed course when
it did. Separate what happened to citizens in the core territory from Jews in newly gained or occupied territory.

### W3: Governments that refused (sonnet)
Bulgaria, Italy, Finland, Denmark. For each: why the government (or army, parliament, church, officials) refused or
resisted; how much was principle, how much protecting citizens/sovereignty, how much hedging as the war turned; and
who was handed over anyway (refugees, foreign Jews, people in occupied territory). Note antisemitic laws each passed.

### W4: Hungary and timing (sonnet)
Hungary as the case where control changed: its own anti-Jewish laws from 1920, the 1941 expulsion of "foreign" Jews,
the refusal to deport before March 1944, what changed with German occupation, and the role of Hungarian
administration and gendarmerie. Then, across Germany's allies (Hungary, Romania, Bulgaria, Slovakia, Italy, Finland):
how the war's turn in 1942–43 changed deportation policy, with dates and sources.

### ChatGPT deep research (Bryan runs it): what shaped prewar antisemitism
The prompt is in `chatgpt-prompt.md`.

### Pass 2 (Dec 7)
Pass 1 workers were blocked from most sources. After the network was widened (Wikipedia, JTA, ushmm.org, JVL,
Britannica, valtioneuvosto.fi; Yad Vashem's own server still refuses automated requests), two gap-fill workers check
every LOW CONFIDENCE claim: P2A (Romania, Slovakia, Hungary, timing) and P2B (refusers, comparative). Reports in
`workers/pass2/`.

### Gemini Deep Research (Bryan runs it): why governments chose differently
The prompt is in `gemini-prompt.md`; save the report as `gemini-why-they-chose.md`.

### Round 3 (Dec 7): "our" Jews vs everyone else (Gemini follow-up, Bryan runs it)
For the side-by-side beat (France, Bulgaria, Romania, Finland): each country's two groups, their sizes and deaths,
two sources each. Part A is in `gemini-followup.md`; Part B as a stand-alone prompt in `gemini-our-jews-prompt.md`; save the answer as `gemini-our-jews.md`.

---

## Dec 8–9, 2026: Antigravity Synthesis & Finland 3-PDF NotebookLM Verification

New research runs exploring why governments that retained real domestic control collaborated, murdered, or refused deportations, plus a 4-country citizens-vs-noncitizens breakdown and primary-PDF verification for Finland:

- `D-sovereign-governments-motives.md`: Comparative study across Romania, Slovakia, Hungary (pre/post-March 1944), Bulgaria, Italy, Finland, Denmark, Vichy France, and Croatia (NDH), plus comparative frameworks (Fein 1979, Hilberg 2003, Griffioen & Zeller, Seibel, Case, Gerlach & Aly). *Pending verification items logged in `../to-do.md` (notably borrowing Helen Fein 1979 on Internet Archive if exact 1979 scores are cited).*
- `E-citizens-vs-noncitizens-chart.md`: 4-country comparison chart (France, Bulgaria, Romania, Finland) separating citizens/core residents from refugees, occupied-zone Jews, and Soviet Jewish POWs.
- `F-finland-primary-pdfs.md`: Direct extraction via NotebookLM from three primary/scholarly PDFs (`dcad034.pdf` Silvennoinen 2023; `SOTAVANGIT JA INTERNOIDUT_WEB.pdf` Westerlund ed. 2008; `SS-VOLUNTEERS_verkkoon.pdf` Westerlund 2019), run with five targeted prompts:
  1. **Citizens & Refugees:** Finnish Jewish citizens (1939–44), military service, handovers to Germany; foreign/stateless Jewish refugee arrivals, Nov 1942 (*S/S Hohenhörn*) 8 vs. 12 total (1941–42), and cited scholars.
  2. **Soviet POWs:** Winter War and Continuation War totals, deaths, mortality rate (%), exchanges with Germany, *Einsatzkommando Finnland* (520 transfers; 48 vs. 52 vs. 53 vs. 70+ Jewish POWs), and total registered Jewish POWs.
  3. **Post-Sept 1944 Handovers to USSR:** *Leinon vangit* (April 1945), repatriated Soviet POWs, German POWs from Lapland, and Ingrian Finns.
  4. **Waffen-SS & German Alliance:** 2019 National Archives report on the 1,408 Finnish SS volunteers (76 diaries, findings on Jews/civilians/POWs), German troops in Lapland (~200,000), and Leningrad encirclement.
  5. **Historiography (1945–present):** Evolution from *Waffenbrüderschaft* / *Sonderrolle* to post-2003 archival revisions, listing every scholar/report named in the three PDFs.