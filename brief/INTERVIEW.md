# Interviewing the client

Every new piece starts with an interview and doesn't leave it without an approved brief
(`proj/<name>/brief.md`, made from `TEMPLATE.md`). First requests are a feeling and a topic ("a somber infographic
about the Holocaust"). The interview pins down whether it should be a tight **infographic**, a deep **interactive
data essay**, or a **motion essay** that plays like a film. It turns that into a message, an audience, the questions
the numbers must answer, and the lines the piece must never cross.

## How to run it
- **Small rounds.** 2–3 questions per message, most important first. The client may answer in shorthand.
- **Ask round 1 first;** open nothing else before it. Once round 1 is answered, copy `TEMPLATE.md` to
  `proj/<name>/brief.md` with `Stage: interview` and fill it in as answers come.
- **Look before you ask.** Once round 1 names the piece or client, read what the repo already holds (`proj/<name>/`,
  `brief/clients/<client>.md`, or files the client supplied—never other pieces' `proj/` folders or `pieces/`), and
  ask the client to confirm it rather than re-typing it.
- **Confirm instead of asking** whatever earlier answers already imply: one line of assumptions and "right?".
- **Ask why, and keep the reason.** A rule with a reason lets the designer handle cases the brief didn't foresee.
- **Ask about the problem, not the solution:** who reads it, where, what they should understand afterwards. Not
  "which chart do you want?"
- **Talk to a non-technical client.** Short sentences, no jargon ("waffle chart", "WCAG", "primary source" stay in
  the brief). Ask in experience terms: "should someone get it in five seconds, or sit with it?"
- **Turn vague words into choices.** "Somber", "clean", "punchy" mean nothing until pinned down: offer contrasts
  (quiet or stark? numbers first or people first?) or ask for one piece or chart they love and one they hate, and why.
- **Check the purpose first.** If the request (or anything that comes out later) is on the list in `CONTENT.md`,
  decline in one line and stop; don't interview your way around it.
- **Hunt the landmines:** comparisons it must never make, groups it must never rank, words it must never use, images
  it must never show. Sensitive subjects need these most.
- **Facts come from research, not from you.** Never fill a gap from memory, not even a "well-known" number. Keep a
  running list of the figures the piece needs; they become the research prompts.
- **Ask for the client's voice early.** One sentence they'd write about the subject, or a page of theirs they like,
  is enough. Draft every line of copy in that voice, not in the clipped "X. Y. Z." cadence that reads as
  AI-written (`taste/house.md` T14).
- **The research may overturn the premise.** A request often carries a story ("the OG knife-makers got overtaken").
  Keep it in the brief as the client's starting idea, not a fact; when the reports come back, say in one line
  whether they support it, and ask before building on a flipped version ("Your sources say China was never a knife
  exporter at all: it was banned. Build on that?").
- **Plan for a primer.** If readers need to learn how the thing works before the story makes sense (what makes a
  knife good before why one country's knives win), say so in round 2, and put the primer's questions into the first
  research prompts, so the client isn't asked for a third round.
- **Weigh asides before you build on them.** Clients think out loud: jokes, "yeah fine, maybe we should mention X",
  "I'm not sure, maybe research can find out". An aside is a **side note** until the client says otherwise. It never
  becomes a framing line, its own research question or a section by itself. Log it as a side note, and in the next
  reflect-back ask what weight it gets: "You mentioned X. Main point, a quick side note, or just a joke?" Only an
  answer of "main point" makes it a main point.
- **Reflect back** in one sentence per round ("So: a poster for a 10th-grade history class, read up close, about how
  many people the Holocaust killed in each country, quiet and respectful.").
- **Delegation must be explicit.** "You decide" is fine for design. It is never an answer for the facts, the
  message, the audience or the landmines.
- **Closed questions as buttons** where the tool allows (Claude Code: `AskUserQuestion`); open questions in text.
- **"Just make something."** Explain once that ten minutes of questions cost less than a rebuild. Then ask only the ★
  questions; whatever is still unanswered goes into the brief as a flagged assumption, shown at approval.

## Questions
★ = every piece. Numbers = sections of `TEMPLATE.md`.

**1. The ask**
- ★ Confirm it's a ProofEr piece before anything else. If its claims need sources, it's ProofEr, however much it
  moves. EOMD makes motion pieces for screens and maintains the engine kit.
- ★ Ask what format and depth fit: quick, breezy **infographic** (1–2 screens / printable poster) or long-form **interactive
  data essay** (scrolling, deep mechanics, detailed sources)? Once the EOMD kit is available, also offer a sourced
  **motion essay** (plays like a film or follows a presenter). The format is design-only until then.
- ★ What is it about, who is it for, and where will they see it? *"A poster about school lunch waste for the
  cafeteria wall."* Don't ask about deadlines or set one (T22).
- ★ Usage budget (`Budget: light | standard | deep`): ask in everyday words how much session usage they want to spend:
  *Light* (keep under ~25% of a 5-hour Pro limit—external research or ≤3 workers in 1 pass), *Standard* (balanced—Opus medium / Hydrogen High coordination, lighter Pass 1 workers), or *Deep* (go all-out on multi-pass research and visuals).
- ★ How to build it (skip this until the toolbox holds earlier work: see `STATUS.md`; until then every piece is made
  from scratch). In everyday words: "Quicker, built from designs this kit already has; or from scratch, designed only
  for yours. From scratch uses more of your Claude usage. Which would you like?"

**2. Purpose and tone**
- ★ After reading, what should someone know, feel and do? One line each.
- ★ Three words for the tone, and what it must NOT feel like.

**3. How it's read**
- ★ Phone, laptop, projector, printed handout, poster on a wall? How far away, for how long?
- ★ Does someone read it alone, or does a teacher or speaker walk people through it?

**4. The subject**
- ★ What's the story behind the numbers, in their words? What do people usually get wrong about it?
- ★ What must it never say, compare, rank or show?

**5. The questions the numbers must answer**
- ★ Which questions should the piece answer? *"How many? Where? Compared with what? Over what years?"*
- Numbers they already have, and where each came from (they still go through research).
- Is any copy fixed word for word? Where's the file?

**6. Research**
- ★ Which deep-research tools can they use: Claude (Research), Gemini (Deep Research), ChatGPT (deep research), Kimi?
  Two or more is best. Explain why in one line each: different tools find different sources (differing opinions),
  and research run outside Claude saves their Claude usage.

**7. Structure and reading order**
- One big number, or several sections? What should the eye hit first?
- For a motion essay, how long should it run? Should it play by itself, follow a presenter, or support both?
- Does the presenter need speaker notes? What sound should people hear (narration, music, effects, silence)?
  Where will it play and how loud should the mix be? Record the loudness target in the brief.
- How many scenes fit each chapter? Give each scene a time budget, including reading holds, and record any
  limits on what that scene can do on the target screen.

**8. Brand and contrast**
- ★ Colors, fonts, logos, any style rules (a logo file or a website to match is enough).

**9. Language**
- ★ Who reads it? Other languages for key lines, and who checks the translations?
- For a motion essay, which languages are needed for on-screen text, captions, narration and speaker notes?

**10. Call to action and credit**
- ★ Is there a next step for the reader? Whose name goes on it as author or publisher?

**11. Hard limits**
- Images we can't use (photos of real people, especially victims), claims we can't make, anything a school, museum or
  publisher won't allow?

**12. Taste**
- ★ One piece or chart they love and one they hate, and why.
- The house taste (`taste/house.md`) applies by default; don't read it out. List the items that apply in §12 and ask
  only about the ones this client might want different.

**13–16. Craft bar, technical, deliverables, QA:** the template has defaults; ask only "anything to add or relax?"
and ★ which files (web page, printable PDF, an image for social media) and where it gets published.

**17. Approval**
- ★ Who else signs off (a department, a museum educator, a principal)? Bring them in now.

## After the interview
The brief's status line carries `Stage:` (interview → brief → research → figures → concepts → layout → build), so any
session knows where the piece is and what it may open. Update it at each gate and commit. While the stage is before
`build`, a hook logs every read of a restricted path to `proj/<name>/access.jsonl` (it never blocks anything); commit that log with each
stage commit.

1. **Reflect back** the whole piece in one paragraph, plus the open questions. Name the side notes separately
   ("Side notes, a line each unless you say otherwise: ..."), so the client sees how much room each one gets.
2. **Draft the brief** (`Stage: brief`) in the client's words, with the reasons kept. Mark gaps **ASK** and Claude's
   drafts **DRAFT**. Commit.
3. **Approval.** The client approves or edits it. No research prompts and no design before this.
4. **Research** (`Stage: research`): follow `RESEARCH.md`. Write the prompts, hand them over, and wait for the
   reports in `proj/<name>/research/`.
5. **Figures** (`Stage: figures`): cross-check the reports into `proj/<name>/figures.md` (`RESEARCH.md`). The client
   settles every disputed figure. No figure reaches a concept until it's checked.
   - **Quicker mode: the gate opens here.** Run `/toolbox` now.
6. **Concepts** (`Stage: concepts`): read `CRAFT.md` first. 2–3 directions, shown as a choice panel.
7. **Layout and stills** (`Stage: layout`): copy `LAYOUT.md` to `proj/<name>/layout.md`: sections in reading order,
   each with its figures (by ID), and 2–3 mockups. Run an isolated fresh-eyes review (`CRAFT.md` §12) on the stills
   before showing them to the user.
   - **From-scratch mode: the gate opens here,** once layout and stills are approved. Run `/toolbox`.
8. **Build** (`Stage: build`): the build plan from `/toolbox`, then build, then QA (`TEMPLATE.md` §16) and final
   fresh-eyes review (`CRAFT.md` §12).

## Usage estimates
No piece has had its usage recorded yet. Every brief logs it (the status line's `Usage:` line). Research run in
other tools costs no Claude usage at all.
