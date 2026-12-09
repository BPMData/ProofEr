---
name: image-hunt
description: >-
  Find and verify public-domain / open-access museum and archival images for any ProofEr piece (new or already
  in-process), and—only when no real PD image exists for an editorial splash scene—fall back safely to bespoke AI
  splash art. Use whenever the user says a piece needs public-domain imagery, archival photos, engravings,
  illustrations, or splash art, or asks to run an image hunt. Never use AI to recreate artworks, monuments,
  maps, documents, or real historical scenes. Run locally in Antigravity (cloud sandboxes typically block
  archival downloads).
---

# ProofEr Image Hunt (`image-hunt`)

> **Local-only runtime notice:** Museum IIIF servers, Wikimedia Commons, Internet Archive, Library of Congress, and national archives routinely block cloud sandboxes with `403`, TLS resets, or bot gates. Run this skill **locally in Antigravity** (using local `curl`/Python, the `browser` subagent for JS-gated viewers, and `image-generator` only for permitted splash fallbacks), then commit verified assets so later cloud sessions can build 100% offline from the repo.

## Scope & Stage Hygiene
- Read only the target piece's own context (`proj/<name>/brief.md`, `outline.md` or `layout.md`, `figures.md`, `research/quote-verification.md`, `research/image-hunt.md` if present, and the piece's own `stills/` or `pieces/<name>.html` when retrofitting an existing/in-process piece).
- If the piece is still before its build gate (`CLAUDE.md`), stay out of other pieces' `proj/` folders, `examples/`, and `tools/`—copy reusable scripts directly from `.agents/skills/image-hunt/scripts/`.

## Step 1 — Build or Load the Target Table (`proj/<name>/research/image-hunt.md`)
- **If `research/image-hunt.md` already exists:** follow its target table, verifying any row marked **check**.
- **If picking up an in-process or existing piece without a manifest:** scan its `brief.md`, `outline.md`/`layout.md`, `figures.md`, and current draft HTML to compile `proj/<name>/research/image-hunt.md` first (`Required` and `Recommended` tables: `# | Slug | Title | Date | Creator / Publication | Likely Holder | For (section) | Type | Why it's needed`).
  - Tag every row **strictly** as one of:
    - **`[PD ARCHIVAL ONLY]`** — real paintings, sculptures, monuments, historic maps, newspapers, statutes, portraits, photographs, artifacts, and **any** sensitive human-subject/atrocities imagery (`CRAFT.md` §8). **Never AI-generate these.**
    - **`[AI SPLASH FALLBACK OK]`** — bespoke atmospheric/editorial splash illustrations (e.g., an editorial scene of an old-timey worker stirring a vat of bubblegum) where no fitting PD archival image exists.

## Step 2 — Source & Verify Public-Domain / Open-Access Images First

### Priority Order
1. **Holding institution open-access / IIIF first:** Van Gogh Museum (`vangoghmuseum.nl` + high-res `iiif.micr.io` renders), Harvard Art Museums (`ids.lib.harvard.edu`), Courtauld IIIF, Getty Open Content (`CC0`), National Gallery London, MoMA, Musée d'Orsay, Norton Museum, Rijksmuseum (`CC0`), Library of Congress (`loc.gov`, `tile.loc.gov`, Chronicling America), National Library of Ireland, TCD Down Survey, NLA / Trove / State Library NSW, Internet Archive leaf images (`archive.org/download/<id>/page/n<leaf>_w2000.jpg`), HathiTrust, and NCSE (`ncse.ac.uk`).
2. **Wikimedia Commons second:** Only when the institution offers nothing, blocks downloads, or caps resolution; pick the largest uncropped file whose **Commons file page** carries an explicit PD or open-licence tag (`CC0`, `PD-old-100`, `PD-old-70`, `PD-Art`, `CC BY 4.0`, `PD-USGov`).
3. **Blocked origins / bot checks:** Never bypass CAPTCHAs or WAF blocks. If an origin blocks `curl` (e.g., Cloudflare or Azure WAF), check an open institutional mirror on Commons/IA, or ask the user locally and log the block in `rights.md`.

### Hard Bans on Archival Sourcing
- No stock or print-on-demand resale sites (Alamy, commercial Getty Images, Bridgeman resale, Etsy, Fine Art America).
- No AI-upscaled, outpainted, colourised, or recoloured derivatives of real works.
- Never use Fandom, Kiddle, or compilation blogs as source or caption authority.
- Never use Google Lens or reverse-image search to identify or caption an image.

### Verification Checks on Every Downloaded File
1. **Inspect pixels & edition variant (`read_file`):** Confirm the file matches the cited work (e.g., check pipe vs. no-pipe variants, issue date, page number, and engraved artist attribution directly on the scan; never trust filenames).
2. **Reject CMYK-shifted scans:** Check colour fidelity (`PIL.Image` mode / `icc_profile`). Replace Commons files distorted by naive CMYK-to-RGB PDF conversion with clean RGB museum/IIIF masters.
3. **Copy archival captions & primary quotes:** For engravings, newspapers, or statutes, read the scan text and log the exact contemporary caption/witness line (or `artist's note`) in `rights.md`.
4. **Honest rights & cautious skips:** Modern photographs are **not** PD by default; verify `PD-USGov` or `CC BY` attribution lines explicitly. Flag unpublished/posthumous nuances (`17 U.S.C. § 303`, etc.) cleanly in `rights.md`. If a `[PD ARCHIVAL ONLY]` item has no valid open file, **skip it and record why**—never fake it with AI.

## Step 3 — Bespoke AI Splash Fallback (Strict Boundary)
Use Antigravity's native `image-generator` subagent **only after** searching PD archives and **only** on rows tagged `[AI SPLASH FALLBACK OK]`:
- **Allowed:** Bespoke editorial splash art—conceptual openers, visual metaphors, or imagined period scenes (e.g., an old-timey confectioner churning a vat of bubblegum)—tailored to **the piece's own aesthetic** in `brief.md` and `layout.md` (woodcut, engraving, painted plate, screenprint/gouache, poster illustration, etc.—never force every piece into one house look).
  - **Prompt hygiene (general craft lessons from sibling repo `BET-E`):**
    - Match the piece's palette and medium directly, and **never fake archival photography or historical artifacts** (keep generated splashes unmistakably editorial illustration, not faux vintage photos).
    - Ask for clean `full-bleed edge-to-edge` artwork with `no text, no captions, no labels, no book gutters, no borders` (avoid phrases like `"scanned from a book page"` or `"vintage magazine page"`, which induce fake margins and gibberish lettering).
    - Generate one splash at a time through a single `image-generator` subagent, visually inspect the output (`read_file`), and regenerate if you spot garbled lettering, extra hands/limbs, or unintended borders. Never invoke external OpenRouter keys unless explicitly authorized.
- **Strictly Forbidden (zero exceptions):**
  - Never use AI to recreate, approximate, or "replace" a real painting, artwork, sculpture, famous monument, landmark, map, manuscript, newspaper clipping, historical photograph, or named historical person.
  - Never use AI for human-trauma, famine, war, atrocity, or documentary victim imagery (`CRAFT.md` §8).
  - Never use AI to upscale, sharpen, extend, or colourise an existing archival image.
- **Transparency & provenance:** Copy the exact chosen file untouched into `proj/<name>/img/src/<slug>.png` (or `.jpg`), log it in `rights.md` with Holding Institution = `Generated locally (Antigravity image-generator)` and Licence = `AI-generated editorial splash (not archival)`, and never present or caption it as historical documentation.
- If running in a harness without native `image-generator` (or if visual direction is ambiguous), describe the exact splash brief and let the user confirm or generate locally in Antigravity.

## Step 4 — Store Originals & Record `proj/<name>/img/rights.md`
1. Save raw untouched files (both PD downloads and any permitted splash images) to `proj/<name>/img/src/<slug>.<ext>`.
2. Record every kept item in `proj/<name>/img/rights.md`:
   `# | Slug | Title | Date | Artist / Creator | Catalogue # or Publication & Issue | Holding Institution | Source Page URL | Direct File URL | Src Pixel Size | Licence / PD Tag (exact wording) | Notes / Caveats`
   Include a closing section for skipped `[PD ARCHIVAL ONLY]` items and rejected variants.

## Step 5 — Build Tiers, Computed Swatches & Integration (`Thonny`-Friendly)
1. Copy `.agents/skills/image-hunt/scripts/make_image_tiers.py` to `proj/<name>/scripts/make_image_tiers.py` (adjust `SETTINGS` for `FULL_MAX` `1800`–`2000`, `THUMB_MAX = 640`, `THUMB_BUDGET_KB`; no CLI args so Bryan can run it in Thonny) and run `python3 proj/<name>/scripts/make_image_tiers.py` to generate `img/full/`, `img/thumb/`, and `img/sizes.json`.
2. **Optional palette swatches:** If compare plates need colour chips, copy `.agents/skills/image-hunt/scripts/extract_swatches.py` to `proj/<name>/scripts/extract_swatches.py`, set `SLUGS`, and run it → `img/swatches.json`.
3. **If asked to wire into an already-built or in-process piece:** Note which slots each asset fills (using lazy `thumb/` or `full/` + interactive full-res lightbox where text detail matters, or inline data URIs for final offline `pieces/<name>.html` builds per `tools/CLAUDE.md`, keeping `check_offline.py` passing).

## Step 6 — Formatting, Cloud Portability & Report
1. Run `npx prettier --write proj/<name>/img/sizes.json` (and `swatches.json` if present).
2. Ensure `proj/<name>/img/` files stay under GitHub's limits (`<50 MB` practical, `<100 MB` hard cap) and aren't silently ignored if downstream Cloud sessions need them offline.
3. Summarize cleanly for the user: PD count vs. bespoke AI splash count (if any), any attribution/rights caveats, skipped rows and why, and thumbnail weight vs. budget.
