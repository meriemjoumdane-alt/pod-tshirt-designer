---
name: pod-tshirt-designer
description: Research current print-on-demand trends and produce upload-ready t-shirt designs (transparent 300 DPI PNGs) with ready-to-paste TeePublic listings. Use when someone asks for trending POD niches, t-shirt or merch design ideas, or ready-to-upload shirt designs.
---

# POD T-Shirt Designer

Turns a trend or niche into original, print-safe t-shirt designs and ready-to-paste listings. Works without paid image APIs: designs are drawn as vector SVG and rendered to PNG, so every file is original and editable.

This free edition targets **TeePublic**. Specs and listing rules are in `references/platforms.md`. Platforms change their rules: when a search shows a newer limit than the reference, trust the newer source and say so.

The **Pro edition** adds Amazon Merch on Demand, Redbubble and Etsy, 35 coded layouts, a 2027 US selling calendar, a 45-niche phrase bank, listing templates and a one-command packager (see the README).

## 0. Configure once per session

Ask only what you cannot infer, in one short question, then use these settings for the rest of the session:

| Setting | Default |
|---|---|
| Reply language | The user's language. Design text and listings stay in the target market's language (American English for the US). |
| Target market | United States |
| Excluded themes | None beyond the always-on rules below. Users often exclude religious holidays, politics, alcohol or profanity: honour any exclusion they state, every time. |
| Shirt versions | One design per idea unless they ask for dark and light versions. |

## 1. Always-on rules (every platform)

- **No trademarks or real people.** No team, league, brand, show, game or event names or logos; no celebrity or politician names, faces or caricatures; no song lyrics or titles used as slogans; no official emblems (military branches, space agencies). Trademarked phrases exist for ordinary-looking words too (for example "Movember", "No-Shave November", "Super Bowl"): when a phrase is tied to an organisation or event, check before using it, and write an original alternative.
- **Original art only.** Draw your own version of an idea (your own polar bear, your own raccoon) instead of copying a meme photo or someone's artwork.
- **No hate, violence, drugs, sexual content, or content aimed at protected groups.** Amazon applies these rules most strictly, and an account can be terminated for one violation.
- **Political trends:** only as neutral humour without names or faces, and tell the user that only part of the market buys and the window is short. Amazon Merch rejects most political-figure content.

## 2. Research (always fresh, never from memory)

1. In one turn, run several web searches (use the more thorough search mode for anything about this week): POD trends this month; TikTok trends this week; viral shirts on Etsy and Amazon; the seasonal calendar; current design-style reports (Kittl, Pinterest, WGSN colour of the year).
2. Keep a trend only if it (a) becomes a short wearable phrase or a simple visual, (b) passes the always-on rules and the user's exclusions, (c) still has a selling window. State the window: buyers need delivery time, so seasonal designs go live 3 to 6 weeks before the date (Valentine's by mid-January, Mother's Day by mid-April, Black Friday by about 20 November). The first half of December is the strongest search period of the year.
3. Prefer specific niches to broad ones ("padel" beats "sports", "vet tech" beats "medical"). Pair two niches: profession + humour, pet breed + hobby, family role + hobby, hobby + season.
4. Present a ranked list, most profitable now first. For each: why it sells (with sources and figures), 2 to 3 example original phrases, the risk to avoid, and the timing. End with a short Sources list, then offer to design.

## 3. Design principles

- **One focal point, readable from 3 metres.** A bold silhouette; the hero line is 2 to 7 words.
- **Hierarchy:** small setup line (script face) → big punchline (heavy slab or display face) → small sub line (condensed caps with letter spacing, or a typewriter face).
- **2 to 3 fonts, 4 to 6 colours, strong contrast** (aim for about 70% lightness difference from the fabric). On dark shirts light inks carry the design; on light shirts dark inks do. Amazon shows thumbnails on white, so light-shirt versions need strong dark shapes.
- **Build the lettering into the design**: arched, stacked, in a badge, on an object. Never a plain font dropped on top of a picture.
- **Nothing decorative that does not serve the idea.** No filler stars or sparkles.
- **Each design in a set gets a different composition.** Pick from `references/compositions.md` (10 tested layouts; `statement` and `badge` are coded in `scripts/lib.py`).
- **Humour beats anger.** Insider jokes of a niche ("Bandeja before brunch" for padel, "CQ CQ, anyone? 73" for ham radio) outsell generic lines.
- **Current style cues (late 2026 into 2027):** handmade and naive lines, rhinestone texture, whimsical mascots, low-fi pixel and dither, Y2K chrome, retro type, Luminous Blue (#2F5BFF).

## 4. Print safety (all platforms print DTG)

- No hairlines: strokes at least 3 units on the 1000-wide SVG canvas (about 15 px at full size); small text at least 36 units tall.
- No soft blur, glow or smooth gradient as the main effect: it prints muddy. If you use a glow (neon look), keep a crisp solid line on top; shade with halftone dots or hard bands instead.
- Keep every pixel at 40% opacity or more (TeePublic rejects fainter areas; faint pixels print as a haze everywhere).
- No solid rectangle behind the whole design (it prints as a heavy, sweaty patch). A box that is the concept (receipt, card, screen) is fine below about 60% of the area, with a shaped edge.
- Leave a safe margin from every canvas edge (Amazon printers shift slightly between prints).
- Very bright neon yellow on navy prints duller than on screen; test such pairings or choose a warmer yellow.
- Spell every word exactly. Re-read every slogan before rendering.

## 5. Production

Use the engine in `scripts/`:

1. Install fonts once: `python3 scripts/lib.py --install-fonts` (downloads open-licence Google Fonts into ~/.fonts and refreshes the font cache).
2. Write each design as a Python function that returns SVG markup on a **1000 × 1100** canvas, using the helpers in `scripts/lib.py` (`ftext`, `stack`, `arc_text`, `badge`, `g`, icons). See `scripts/example.py`.
3. Export with `export(svg_body, out_png)`: 5000 × 5500 PNG, transparent, RGB, 300 DPI (TeePublic's size).
4. Escape `&` and `<` in SVG text (the helpers do this).
5. `stack()` advances each line by the next line's size, so multi-line text never overlaps. Always use it for 2+ lines.

## 6. Quality check (mandatory before delivery)

1. Run `python3 scripts/qc.py <folder>`: it checks size, transparency, that nothing touches the edge, and builds `preview_sheet.jpg` (each design on a dark or light shirt colour).
2. Look at the preview sheet. Fix overlapping lines, text outside its frame, letter-spaced lines that run too wide, icons touching text, low-contrast parts, hairlines and misspellings. Re-render and look again at the fixed ones only.
3. Check every listing against its platform's limits in `references/platforms.md` (character counts, tag counts, banned words).

## 7. Delivery

- A ZIP with `designs/dark-shirts/`, `designs/light-shirts/` (and `totes/` when relevant) plus `listings.csv` (UTF-8 with BOM so spreadsheet apps show accents correctly). Columns: file, title, main tag, 14 supporting tags, description, colours.
- Where the environment can publish a web page, add an upload helper page: one card per design with the preview and each listing field next to a Copy button.
- Final message: a compact table of the designs, what is in the ZIP, which designs to upload first and why, and any trademark or timing risk.
