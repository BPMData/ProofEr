# Brief: The Holocaust, 1939–1945: the fate of 22 Jewish communities, motion essay (`holocaust-by-country`)

Status: DRAFT · Stage: research · Mode: conversion of a published piece · Budget: standard · Budget-Override: approved · Client: Bryan Murphy · Sign-off: Bryan Murphy
Usage: research = one light spot-check worker (Dec 1); layer-2 research: 4 sonnet workers + 1 ChatGPT deep research (Dec 7)

## 1. The ask
Convert the published scrolling page `pieces/holocaust-by-country.html` into a **motion essay** (plays like a film)
built with the EOMD kit. Same content, figures, copy and voice; the page is approved and stays as it is. If it works,
`nazi-victims-all-groups.html` follows. Waits on the EOMD kit (player shell, beat model, scenes, transitions;
v0.1.0 has only the lens and sound DSP). Kit v0.5.0 is in `vendor/eomd-kit/` since Dec 7.

## 2. Purpose and tone
As the published page: a teaching resource, "in memory of those whose names are behind every number here." Sober,
exact, unsensational. Transitions must never feel flashy (cuts and slow fades first).

## 3–8. Unchanged from the page
Subject, questions, structure, copy and sources are the published page's. Copy is reused word for word; any new
on-screen line is **DRAFT** until Bryan approves it. Figures: `figures.md` (only what's there may appear).

### Motion essay only (answered by Bryan, Dec 1)
- **Where it plays:** people's own devices: laptops, tablets and phones. Type sizes and layout must work on a phone
  in portrait as well as a laptop.
- **Playback:** plays by itself, with a **pause button** so a viewer can stop and absorb a scene. No presenter mode
  or speaker notes needed.
- **Running time:** whatever the story needs (Bryan: "I don't care about this one"). Pacing comes from reading time.
- **Sound:** near silence with a light ambient drone. Bryan: "music that sounds the way the Memorial to the Murdered
  Jews of Europe in Berlin looks." Loudness target: **Claude's call** (Dec 7): start from the kit's default bed
  (−28 LUFS, small-speaker check) and adjust after Bryan hears it; it must be at least clearly audible on his devices.
- **Countries:** a specific handful that carries the story, chosen later. Candidates Bryan named: Poland, the
  Netherlands, Denmark, Bulgaria, Italy, the USSR and Ukraine. **Optional at the end** (if cheap to make): the viewer
  picks any other country and gets a short generated video from its rows in `figures.md`.
- **Opening:** the square-by-square count (F01), "it's cool looking."
- **Languages:** English first. All on-screen text lives in a **separate text track** (not baked into the picture)
  so other languages can be added later; translations Claude drafts are marked **DRAFT**.
- **Ending, in two parts:**
  1. Sources as part of the film: what they are, links to them, and why these numbers can be trusted (two tables,
     where they disagree, how disagreements are shown). A real chapter, not an add-on.
  2. The very last thing on screen is a **takeaway from the data**, not the sources. Wording: **ASK** (any new line
     is DRAFT until approved; the page's "What made the difference" is the obvious seed).
- **Narration:** none for now; pinned for later (Kokoro/Piper voices, as in OverHeard and AllHail).

| Chapter | Planned scene count | Scene | Time budget (including reading holds) | Performance limits on the target screen |
|---|---|---|---|---|
| | | | | |

## Decisions log
- Dec 1, 2026: first motion essay. Bryan: "Let's start with the holocaust by country, it's extremely well-verified
  and of widespread interest (the one focus specifically on Jews, if that works we can convert the one about all
  casualities later)."
- Dec 1: no narration. Bryan: "No narration right now ... Pinning this for later."
- Dec 1: figures recorded from the published page, not re-researched. Bryan: "every figure was double checked to
  fuck i promise you, you can kind of skip double-checking that."
- Dec 1: motion-essay answers (section above). In Bryan's words: plays on "people's own devices, laptops, tablets or
  mobile phones"; "Plays itself ... maybe a pause button?"; "Near silence with maybe light ambient drone"; "Definitely
  pick a specific handful to convey the story"; "Open on that count, it's cool looking"; "keep text as a separate
  track if possible so we can easily add multilingual support"; sources "should be part of the video itself at the
  ending, not just a thrown-together add-on. That said, the actual actual very ending should be some sort of takeaway
  from the data, not 'here's our sources' itself."
- Dec 7: kit v0.4.0, then v0.5.0 (same day), synced into `vendor/eomd-kit/`; stage moved from figures to concepts (outline and storyboard
  next). Bryan, on syncing the kit and moving on: "okay". The three open questions (which countries, the closing
  takeaway's wording, loudness target) are to be talked over: "I'm not 100% sure what the answers should be".
- Dec 7: loudness. Bryan: "we can always just make it (make sure it's at least barely audible to me unlike the first
  drone, which was completely inaudible) and then adjust later basically." Which countries depends on the takeaway.
- Dec 7: takeaway discussion. The Vatican question is out of scope. Bryan: "ignore the vatican question for the film,
  it's not something the film is going to resolve, that would be a whole different film." No majority-religion labels
  ("like you said it barely mattered"). On "the outcome depended on choices": "I like that ... IF there were choices to
  be made. Poland certainly didn't get to make any choices when they got conquered instantly ... it's more 'the
  outcome depended on FACTORS' isn't it? which isn't exactly a super-interesting argument unless we specify the
  factors." Takeaway and country set still open.
- Dec 7: stage back to research for the takeaway's second layer (why governments that could choose chose so
  differently). Budget raised. Bryan: "This is way beyond a "light budget" piece at this point, so use the workers you
  think you need. If you want to write one deep research prompt I'll run through ChatGPT I can do that to save you one
  worker, but the rest should mostly be you using either opus medium or sonnet medium for the sub workers." Bryan is
  looking for Fein, *Accounting for Genocide* (1979); he supplied the 1992 guidebook *Teaching about Genocide*
  (Freedman-Apsel & Fein, eds.), which confirms the citation but doesn't summarize the book's findings.
- Dec 7: a beat comparing "our" Jews with everyone else. Bryan, on France's bar splitting into citizens vs refugees:
  "This is a great beat, and we should probably repeat it for more than just france. If possible ideally we could have
  bulgaria, romania, finland and france all on-screen at once and show the big differences between the two categories
  (refugees vs "our" Jews)". Needs a sourced group size and death count for each side, per country (research).
- Dec 7: Finland must be in. Bryan: "i think the one beat that should definitely be included in this one is finland
  so we basically avoid the 'clean finland' myth that finns themselves like to espouse these days after they kept
  their hands entirely clean in WW2 and single handedly beat both sides when the reality is more they collaborated
  with both sides whenever they could while retaining autonomy". Needs sourced Finnish handovers (Jewish refugees,
  Soviet POWs) and Finland's dealings with both Germany and the USSR (research, Finland prompt).
