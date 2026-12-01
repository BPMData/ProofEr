# C spot-check (2026-12-01)

Both source hosts (historyplace.com, encyclopedia.ushmm.org) failed to resolve in this session (not in the allowed network domains), so neither page was opened. Only search-result summaries were available. They are labeled below.

| # | Item | Value found | URL | Verdict |
|---|---|---|---|---|
| 1a | History Place total row | 9,508,340 / 5,962,129 / 3,546,211 (search summary; also gives 63%) | https://www.historyplace.com/worldwar2/holocaust/h-statistics.htm | MATCH (search summary only) |
| 1b | Poland | 3,300,000 / 3,000,000 / 91% (search summary; survivors 300,000) | same | MATCH (search summary only) |
| 1c | Hungary | summary said the initial population was missing from its extract | same | COULD NOT SEE |
| 1d | Denmark | not shown | same | COULD NOT SEE |
| 1e | Finland | row seen to exist; figures not shown | same | COULD NOT SEE |
| 2a | USHMM Poland | not shown (only a Statista snippet of about 3 million deaths) | https://encyclopedia.ushmm.org/content/en/article/jewish-losses-during-the-holocaust-by-country | COULD NOT SEE |
| 2b | USHMM Netherlands | not shown | same | COULD NOT SEE |
| 2c | USHMM Norway | not shown | same | COULD NOT SEE |
| 2d | Finland absent from USHMM table | not checkable | same | COULD NOT SEE |

Notes
- Nothing DIFFERS. Everything not marked MATCH is simply unchecked.
- The History Place summary was a paraphrase by the search tool, not a verbatim quote. The 1a and 1b matches are LOW CONFIDENCE until the page is opened.
- To finish: allow historyplace.com and encyclopedia.ushmm.org in the session network settings, then rerun. Alternatively, open both pages by hand.
