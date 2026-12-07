# Round 2 check (Dec 7): what the outside reports got right

Claude opened the cited sources from the session shell (Wikipedia, ushmm.org and encyclopedia.ushmm.org load there;
yadvashem.org refuses automated requests). Nothing here is on screen until it is a row in `../figures.md`.

## Verified against a primary or institutional source

| Claim | Source opened | Notes |
|---|---|---|
| Romania: Jews killed in territories under Romanian administration, 280,000–380,000 | Wiesel Commission, *Final Report* (2004), history chapters, ushmm.org/m/pdfs/20080226-romania-commission-holocaust-history.pdf, p. ~81 (summary after Deletant 220–270k, Ioanid ≥250k, Carp 264,900, Hilberg 270k, Ancel 310k + 100k) | Matches F94. The report itself lists the scholars' different totals: a range, not a number. |
| Iași pogrom, June 1941: 13,266 (Romanian SSI) vs 14,850 (Jewish community census) | Wiesel Commission, same PDF | Disagreement explained by who counted. |
| Romania stopped deportations at the Council of Ministers of **13 October 1942** | Wiesel Commission, same PDF, pp. 79–80, citing the government stenogram and a 4 Nov 1942 note (Ancel, *Documents* 10, no. 96) | Stopped transports to Transnistria and the planned deportation to Belzec. |
| **Why** Romania stopped: "not from some latent humanity but from the realization that German and Romanian interests no longer coincided": the army's position at Stalingrad, and Hitler would never return Northern Transylvania; "Romania ... had given everything and received nothing, while Hungary had given little, had not yet renounced its Jews, but had retained Transylvania." | Wiesel Commission, same PDF, p. 80 | Strong, quotable, primary (an official international commission). Supports the "hedging / territorial rivalry" reading (Ancel; Case). |
| Bulgaria: 11,343 Jews "residing in the Bulgarian-occupied territories" deported, March 1943 | USHMM, "Bulgaria" (encyclopedia) | Matches F69. |
| Italy: Germans deported 8,564 Jews (Italy, Italian-held France, Aegean islands); Italian military "generally refused" to permit deportations | USHMM, "Italy" | |
| Denmark: about 7,200 Jews and 700 non-Jewish relatives to Sweden; about 470 sent to Theresienstadt | USHMM, "Denmark" | Matches F72/F73 (page says "roughly 480"). |
| France: about 13,000 seized in the Vel d'Hiv roundup, July 16–17, 1942 | USHMM, "France" | Matches F37. |
| France: about 350,000 Jews in 1940, "less than half of them were French citizens," many refugees from the Third Reich; the 1930s Third Republic restricted immigration and opened camps for refugees (Gurs, Rivesaltes); Vichy surrendered foreign and stateless Jews "in a vain attempt to spare France's indigenous Jewish population"; "one third of these victims were French citizens"; "the vast majority of Jews with French citizenship" survived; Bousquet negotiated the deportation of some 10,000 foreign Jews from the unoccupied zone (July 1942) | USHMM, "France" | Second source needed (Klarsfeld's citizen/foreigner split of the 75,721 deportees; Marrus & Paxton). Derived, not quotable yet: with F06's 77,320 victims, about 1 in 7 citizens vs roughly 1 in 3 non-citizens died. |

## Citation problems (a red flag on the report, per `brief/RESEARCH.md`)

**Gemini report** (`gemini-why-they-chose.md`): well organized and mostly plausible, but several claims are cited to
USHMM pages that do not contain them. Checked and **not on the cited page**: Romania's August 1940 Gigurtu laws, the
Belzec plan and 280,000–380,000 (they *are* in the Wiesel report); Bulgaria's Peshev, the Metropolitans Stefan and
Kiril, "~48,000" survivors; Italy's Police Order No. 5; Denmark's 686 relatives, 472 and the 21 expelled refugees.
Some may be on other USHMM pages; until opened, treat them as unverified. Its Fein section gives per-country
survival figures "in Fein's framework" and admits the exact table values were not seen: **do not use** until Bryan's
copy of the book is checked. Its Hilberg page numbers are unchecked.

**ChatGPT report** (`chatgpt-prewar-antisemitism.md`): few links; most rows cite "Histories" or "Census". Errors found:
- Norway, Nasjonal Samling 1936: report says 6.9% and 14 seats; Wikipedia's results table (from Statistics Norway)
  gives 26,577 votes and **0 seats** (about 2%).
- Norway equal rights "1919": Jews were admitted to Norway in 1851 (repeal of the constitution's "Jewish clause");
  to verify.
- Slovakia's Jewish Code dated 1940; it was September 1941 (USHMM, Gemini, W2).
- Repeated "Fein's index scored X" claims with no page or table: unverified, likely invented.
- Hungary's Arrow Cross "~4% in 1939": to check (memory says far higher); not used.
Usable only as leads, chiefly the census shares (Jewish % of population), each to be re-sourced.

## Gemini follow-up (citation audit), Dec 7

Gemini re-checked its own citations and admitted the misattributions. Results, with Claude's own checks where the
shell could open the page:

| Claim | Status | Source |
|---|---|---|
| Bulgaria's Jewish population about 50,000 before and after the war (not "48,000") | Verified by Claude | USHMM "Bulgaria": "roughly 50,000"; "In 1945 ... still about 50,000, its prewar level." |
| Pešev's resolution of March 19, 1943; "an intervention from the Metropolitan of the Bulgarian Orthodox Church"; deportations cancelled May 1943 | Verified by Claude (Metropolitan quote); Pešev quote per Gemini | USHMM "Bulgaria" |
| Pešev's March 17 letter signed by **42** parliamentarians (the page says 43 incl. Pešev: F70) | Gemini quote; yadvashem.org not reachable here | Yad Vashem, "Dimitar Peshev" (righteous/stories/peshev.html) |
| 48,000 not deported; Metropolitans Stephan of Sofia and Kiril of Plovdiv initiated the rescue | One source (a quote in journalism) | JTA, June 2, 2023, quoting Menachem Rosensaft |
| Italy: RSI police order No. 5, 30 Nov 1943, ordered all Jews arrested and interned | Gemini quote, text of the order printed | Fondazione CDEC, "Le circolari" (cites De Felice 1988, p. 447) |
| Italy: "more than half of the arrests of Jews after 1943 were conducted by Italian rather than German authorities" (Picciotto's estimate) | Gemini quote; host not reachable here | Quest (CDEC journal), review by Stanislao Pugliese |
| Denmark: 7,200 Jews and **680** non-Jewish family members to Sweden; 470 deported, "all but 51 survived" | Verified by Claude | USHMM "Rescue in Denmark" (USHMM "Denmark" says 700) |
| Denmark: 472 deported to Theresienstadt | Gemini quote | Lex (Danmarks Nationalleksikon), "Theresienstadt" |
| Denmark: 21 refugees expelled 1940–43; 686 relatives | **Unverified** | only Wikipedia / unreachable pages |
| Finland: about 500 Jewish refugees, about 160 moved to Sweden on Mannerheim's orders | **Wikipedia only** (dead footnote) | needs a scholarly source |
| Finland: four Jewish civilians handed over besides "the eight" | Search snippet only | Holocaust and Genocide Studies 37(2), OUP |
| Fein's per-country figures | **Withdrawn by Gemini**: from search-engine AI summaries, not her tables | wait for the book |

Lesson recorded: a deep-research report can cite an institution's page for claims the page doesn't make; open the
page before a number reaches figures.md.

## What this means for the takeaway (layer two)

Best-supported so far: governments with a choice **protected those they counted as their own, and gave up or killed
the rest**: Bulgaria (citizens kept, 11,343 in occupied land handed over), Romania (core spared, Bessarabia, Bukovina
and Transnistria destroyed), Vichy (foreign Jews first), Finland (citizens kept, refugees and Soviet POWs handed
over). Where they changed course, the primary record points to **self-interest as the war turned**, not
conscience: Romania's own commission says so in plain words. Prewar antisemitism mattered but does not predict on
its own (Italy and Bulgaria passed anti-Jewish laws and still refused deportation at key points).

Open: Fein's own variables and table (Bryan's copy); Finland beyond "the eight" (Silvennoinen 2013); a second source
for each Bulgaria and Italy motive; census shares re-sourced.

## "Our Jews vs everyone else" (Gemini answer #2, checked Dec 7)

| Country | Group | Size | Killed / handed over | Checked |
|---|---|---|---|---|
| Romania | Regat + southern Transylvania ("ours") | 292,149 (May 1942 census), "at least 292,000 ... survived the war" | ~15,000 (Iași 13,266–14,850) + 2,216 deported to Transnistria in 1942 | **Wiesel Final Report**, opened: 292,149; 2,216; Iași counts |
| Romania | Bessarabia + Northern Bukovina (retaken 1941) | present in summer 1941: ~195,000–210,000 (**derived**: 147,712 deported + 45,000–60,000 killed locally) | 45,000–60,000 killed in 1941 + 105,000–120,000 deportees died in Transnistria = **150,000–180,000** | **Wiesel Final Report**, opened (147,712 from the governors' reports; both ranges). Pre-invasion ~300,000 and evacuee counts (Ancel, Ioanid) unverified |
| Romania | Ukrainian Jews of Transnistria (separate) | 331,000 in the 1939 Soviet census | 115,000–180,000 | **Wiesel Final Report**, opened |
| Bulgaria | pre-1941 Bulgaria ("ours") | 48,398 (1934 census, Chary; unverified) / "roughly 50,000" | 0 deported; "about 50,000" in 1945 | USHMM "Bulgaria", opened |
| Bulgaria | occupied Thrace, Macedonia, Pirot | "about 13,000" (German-Bulgarian planners' estimate) | 11,343 deported to Treblinka (Macedonia "7,000", Thrace "about 4,000") | USHMM "Bulgaria", opened |
| France | French citizens ("ours") | "less than half" of ~350,000 | "one third" of the victims (~25,600 of ~77,000); Klarsfeld 22,193 deportees (unverified) | USHMM "France", opened |
| France | foreign and stateless | more than half of ~350,000 | about two thirds of victims (~51,000); ≥3,000 died in French camps | USHMM "France", opened |
| Finland | citizens ("ours") | ~1,800–2,000 | 0 handed over | not yet opened (Simon 2019) |
| Finland | refugees | ~500 arrived, ~350 moved on | 12 handed over (8 in Nov 1942 + 4) | Silvennoinen, HGS 37(2) 2023, doi 10.1093/hgs/dcad034: not reachable here |
| Finland | Soviet Jewish POWs (separate) | ~400–500 (unverified) | 47–49 of 520 POWs handed to Einsatzkommando Finnland | Lindstedt 2004; Silvennoinen 2023: not reachable here |

Rough shares killed (Claude's arithmetic from the rows above; not for the screen until each input is checked):
Romania ~5% vs ~75–90%; Bulgaria 0% vs nearly all; France ~15–17% vs ~30–34% (using an even citizen/foreign split,
Marrus & Paxton); Finland 0% vs ~2% of refugees (plus the POWs).
