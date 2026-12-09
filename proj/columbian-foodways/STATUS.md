# STATUS: columbian-foodways

_Last updated: 2026-12-09_

- **Stage:** `published` (final fresh-eyes QA **PASS** signed off in `qa/review.md`).
- **Deliverables built & verified:**
  - `pieces/columbian-foodways.html` (`1.76 MB`, Natural Earth 1:10m coastlines, `EB Garamond` + `Source Sans 3` embedded offline, invisible GoatCounter ping added, `check_offline.py` passed with `0` problems, `check_stage_reads.py` `0` restricted reads).
  - `index.html` updated with piece card.
  - Chromium QA (`1440px` desktop, `#atlas` zoomed capture, `390px` phone, `@media print`): `0` desktop overflow, `0` phone overflow, `0` console/page errors; all 4 interactive map routes (`chili`, `potato`, `tomato`, `africa`) verified.
- **Dec 9 flyover fix:** the growing route line was revealed with a dash offset on a non-scaling stroke, so it slid away from the dot whenever the camera zoomed. It is now drawn as an exact cut of the route's own curves at the dot (measured 0 gap on all 4 routes, desktop and phone). Side branches (chili's Pacific galleon run, Africa's maize crossing) now draw themselves after the main route lands. Code change only in `build_piece.py` and the published page; nothing else in the essay changed.
- **Dec 9 Pacific follow:** on the chili route the camera now flies the Pacific galleon branch (Acapulco → Manila → Fujian) with its own dot after the main route lands, then pulls back to show both (route flag `followBranches`). Dec 9, at Bryan's word, the Africa route's maize crossing (Mesoamerica → São Tomé) got the same camera flight, with a start pin in Mesoamerica.
- **Next (Bryan, Dec 9, not started):** more food and ingredient photos; a Knife Country-style pacing pass with the weightiest figures as full-screen moments. He set both aside for now.
