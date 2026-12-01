# Brief: The Holocaust, 1939–1945: the fate of 22 Jewish communities, motion essay (`holocaust-by-country`)

Status: DRAFT · Stage: figures · Mode: conversion of a published piece · Budget: light · Client: Bryan Murphy · Sign-off: Bryan Murphy
Usage: research = one light spot-check worker (Dec 1)

## 1. The ask
Convert the published scrolling page `pieces/holocaust-by-country.html` into a **motion essay** (plays like a film)
built with the EOMD kit. Same content, figures, copy and voice; the page is approved and stays as it is. If it works,
`nazi-victims-all-groups.html` follows. Waits on the EOMD kit (player shell, beat model, scenes, transitions;
v0.1.0 has only the lens and sound DSP).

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
  Jews of Europe in Berlin looks." Loudness target: **ASK / Claude's call at the sound stage** (quiet, for headphones
  and phone speakers).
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
- Dec 1: drone too quiet on real devices (kit v0.3.0 default, -36 LUFS, nearly all below 200 Hz). Bryan: "that drone
  is completely inaudible on phone speakers or laptop speakers, you can ONLY hear it on headphones which isn't
  desirable." Fix asked of EOMD: body in ~250 Hz–2 kHz, about -28 LUFS, a small-speaker check (house T24).
