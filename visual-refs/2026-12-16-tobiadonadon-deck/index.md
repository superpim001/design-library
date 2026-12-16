# Visual references: Tobi (@tobiadonadon_) "How to Make Claude Design Graphics Like a Real Studio (Full Course)" + the free /deck skill

- Source post: https://x.com/tobiadonadon_/status/2132965907458555924 (posted 2026-12-15, 5:27 PM ET)
- /deck skill page: https://tobiadonadon.com/projects/construct/material/skills/deck
- Saved article text, the 7 images and Koppie's copy of the /deck page: /home/box/shared/articles/2026-12-16-x-tobiadonadon_-2132965907458555924.md and /home/box/shared/articles/2026-12-16-x-tobiadonadon_-2132965907458555924/
- Made 2026-12-16 by Athena. Why this folder exists: Jose said "add it then" (2026-12-16, 10:19 AM ET), and the visual-reference rule (Jose, 2026-12-09).
- Rights: Tobi's own example pages (Construct Design catalogue). Reference for analysis only. Private repo.

## How the crops and values were made

- 11 crops (jpg, quality 88), each cut from the full image at its original pixel size. No upscaling, no edits.
- Hex codes: none are printed in the images, so all are **sampled** (median of pixels matching that colour). JPEG compression can shift them by a few units.
- Fonts: no font name is printed in any image. The /deck pages use a plain grotesque sans (titles, big numerals in a heavy weight) and a light serif on "Urban Canopy" and "Tidal range". Names: **not named, unverified**. The article's own advice: "if it's a plain sans, use Archivo or Schibsted Grotesk, never Inter" (Archivo is installed on this box).

## Image order check (rules 2-4)

Koppie's copy placed images by content and warned the order might be one spot off for rules 2-4. Checked against what each image shows:
- After rule 2 ("the number is the picture"): HZm8I0xWAAAUJso, labelled "the number in a stat box" / "the number is the picture". **Correct.**
- After rule 4 ("colour only what the title names"): HZm-dnRXAAA-EPf, labelled "a bar for a part of the whole" / "a grid of dots". **Wrong slot: this is rule 3's picture** (pick the chart by the question).
- After rule 6 ("take the look from print"): HZm8T5KWAAAXtut, labelled "everything in colour" / "only what the title names". **Wrong slot: this is rule 4's picture.**
- So rule 2's image is right; rules 3 and 4's images each sit one slot late (after rule 4 and after rule 6). The crops below are filed by what they show, not by Koppie's slot.

## Verdict per example

| Crop | Verdict | One line |
|---|---|---|
| 01a, 03a, 04a (plain Claude) | **DEFAULT, DON'T DO THIS** | Near-black page, one neon lime, bar charts, tiny uppercase mono labels, stat figures on the side. |
| 01b, 03b, 04b, 05b (/deck) | good, copy | Flat hot full-page colour, the key number huge, chart picked for the question, colour only on what the title names, source line at the bottom. |
| 05a | bad, the "before" of rule 4 | Same page with every circle in the hot colour, so nothing stands out. |
| 02, 06 | good, range | Many chart types and printed looks; shows the variety the skill aims for. |
| 00 | cover | Title card only. |

## Crops

| File | Shows | Fonts | Hex (sampled) | Good or bad |
|---|---|---|---|---|
| 00-article-cover.jpg | Cream banner, big blue serif "Graphics", five tilted slide cards. | Serif title, not named, unverified. | Cream #F2F1ED, blue #4447CA | Cover only. |
| 01a-intro-claude-dark-bars.jpg | Plain Claude: dark spread "Hover, drag and press lead: 65% of components." with lime horizontal bars and side figures 169 and 9. | Grotesque sans; tiny uppercase mono labels and source line. Not named. | Near-black #0E0F13, lime #C0E43A | **Bad, default.** Bars for a ranking is fine, but the neon-on-black look and mono labels are the sameness the article names. |
| 01b-intro-deck-pink-giant-62.jpg | /deck: pink spread, small "The most common move", giant "62", "components answer to a hover, more than any other move." Footer with page number and source. | Heavy grotesque for 62 and the sentence, not named. | Pink #EA96C2, ink #281D17 | **Good.** One number, one sentence, hot colour as the whole page (rule 2). |
| 02-four-designed-cards.jpg | Four cards: lavender "After Hours" radial waveform, green "Urban Canopy 38%" tree rings, near-black "Peak demand 7.4 GW" mesh, teal "Tidal range 4.8 m" waves. | Grotesque; light serif on Urban Canopy and Tidal range. Not named. | Lavender #C6AAFF, green #103F2B, near-black #12181B, teal #042E35 | **Good** range of looks. Note: "Peak demand" uses a near-black background, which the article's rule 6 says to avoid ("a dark ... not black"). Minor. |
| 03a-rule2-claude-stat-box.jpg | Plain Claude: dark "November did three quarters of the work." with columns 36 / 341 / 73 and side stats 76% and 11.4 a day. | Grotesque; mono labels. Not named. | Near-black #0E0F13, lime #C0E43A | **Bad, default.** The key number 76% sits in a side stat, not as the picture. |
| 03b-rule2-deck-number-is-picture.jpg | /deck: orange spread. Left, ranking "AI sites outnumber travel sites six to one" as dark 3D-style columns; right, giant "76%" with "of the library was made in November." | Heavy grotesque. Not named. | Orange #F9973C, ink #281D17 | **Good.** The number is a third of the page; the chart is the proof. Note: the columns are drawn with 3D tops, which adds ink that carries no data; a flat column would be cleaner. |
| 04a-rule3-claude-stacked-bar.jpg | Plain Claude: dark "Components make up more than half of all 450 designs." with one stacked bar in lime shades and 261 / 123 / 66. | Grotesque; mono labels. Not named. | Near-black #0E0F13, lime #C0E43A | **Bad, default.** A stacked bar for a part of the whole, and three lime shades that are hard to tell apart. |
| 04b-rule3-deck-dot-grid.jpg | /deck: red spread. Left, "Components are more than half the library" as a 10x10 dot grid (white = components, black = websites, outlined = apps), "One dot = 3 designs"; right, "November made three quarters" with 36 / 341 / 73. | Grotesque; right-page title is a light serif, rotated. Not named. | Red #CB2E2A, ink #1A1512 | **Good.** Dot grid for part of a whole (rule 3). Note: it uses a small legend (dots + labels) where rule 4 asks for direct labels; readable, but a legend all the same. |
| 05a-rule4-everything-in-colour.jpg | "everything in colour": paper page "AI and studio sites are 45 of the 123 websites", all packed circles orange. | Grotesque. Not named. | Paper #EEEBE8, orange #E34110, ink #1D1311 | **Bad.** Every circle is the accent, so the title's "AI and studio" doesn't stand out. |
| 05b-rule4-only-what-title-names.jpg | "only what the title names": same page, only Studio 21 and AI 24 in orange, the rest muted pink; "AI" and "studio" in the title are orange. | Grotesque. Not named. | Paper #EEEBE8, orange #E34110, muted #ECBDAD, ink #1D1311 | **Good.** The title is the legend (rule 4). |
| 06-wall-of-deck-pages.jpg | Tilted wall of dozens of /deck pages in many colours and chart types. | Mixed, not named. | Many; not sampled | **Good** as a range reference; too small to read details. |

## What to copy and what not to

- Copy: flat hot full-page colour, one huge number with a one-line label, the chart chosen by the question, accent only on what the title names, a source line at the bottom of every page.
- Do not copy: the near-black + neon lime + mono-label look (01a, 03a, 04a), and colouring every mark (05a).
