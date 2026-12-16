# Visual references: ui-skills.com (5 pages, sponsor card removed)

- Made 2026-12-16 by Athena. Why: Jose said "Yes, re-crop them" (relayed by MOMO, 2026-12-16), after the ATH-29 ui-skills.com review.
- The first crops had a sponsored "Mesurer" card floating over the lower part of every page. These are re-shot clean.
- Rights: ui-skills.com pages. Reference for analysis only. Private repo.

## How the crops were made

- Headless Chrome on the box, phone viewport 430x932 at 1x, same size and framing as the first crops. refs.md gave no separate crop box, so each crop is the full first screen.
- The sponsor card (`aside[data-promo-banner]`, inside a fixed wrapper at bottom right) was hidden in the page only, by setting its wrapper to display:none over the DevTools protocol. Nothing on the site was changed.
- Only these 5 pages were loaded. /library and llms.txt were not fetched (robots disallows them).
- Crops are jpg, quality 90, under 100 KB each.
- Fonts: read from the page's computed CSS (getComputedStyle on the visible text), not guessed.
- Hex codes: from computed CSS colours, checked against pixel counts of the clean crops.

## Shared style

- Fonts: **Inter Variable** for all text (weights 400 body, 450 titles and labels, 500 button labels). **JetBrains Mono** only for real code chips on the rule pages (the formula, `:active`). On the playbook index the inline code words in backticks are still Inter Variable.
- Colours: page #FFFFFF, hairlines and card borders #EDEDED, headings #151515, body grey #757575, muted #A5A5A5, black pill buttons #151515 with white text, code chip fill #FAFAFA, demo panel #FAFAFA.

## Crops

| File | Shows | Fonts (computed CSS) | Hex | Good or bad |
|---|---|---|---|---|
| ref-01-playbook-index.jpg | /playbook "Learn": one bordered card per rule, bold title plus a grey one-line explanation. | Inter Variable 450 36px title, 450 14px card titles, 400 14px body. | Page #FFFFFF, borders #EDEDED, titles #151515, body #757575 | **Good.** Easy to scan on a phone; a model for how a critique checklist can be listed. All 7 cards now readable. |
| ref-02-skills-index.jpg | /skills "Top UI Skills for design engineering": category chips with counts, then list rows with avatar, name, author, stars. | Inter Variable 450 36px title, 450 14px names, 400 12px chip counts. | Page #FFFFFF, chip fill #F8F8F8, borders #EDEDED, titles #151515, counts #A5A5A5, body #757575 | **Good.** Chips with counts make a big catalogue filterable without a sidebar. All 5 visible rows now readable. |
| ref-03-design-md-index.jpg | /design-md "Top design.md files from real-world companies": logo plus name rows with thin dividers. | Inter Variable 450 36px title, 450 14px names, 400 14px intro. | Page #FFFFFF, dividers #EDEDED, titles #151515, intro #757575; logo colours such as Amplitude blue #1D61F0 | **Good.** Calm, large tight heading, one item per row. Rows that the sponsor card covered (Firecrawl, HyperFrames, Juspay) are now visible. |
| ref-04-playbook-concentric-radius.jpg | /playbook/use-concentric-border-radius: rule and formula, a "Same radius" / "Concentric" toggle, email field plus Subscribe demo, related skills. | Inter Variable 450 20px title, 400 12px toggle labels, 500 14px button; JetBrains Mono 400 12px formula. | Page #FFFFFF, demo panel #FAFAFA, lines #EDEDED, titles #151515, body #757575, Subscribe #151515 | **Good.** One idea per page with a live before/after toggle. **Bad:** the toggle starts on "Same radius", so a still shows the worse version. Related skills now visible. |
| ref-05-playbook-press-scale.jpg | /playbook/add-scale-on-press: rule, "Default" / "Scale on press" toggle, one black pill "Continue" button, related skills. | Inter Variable 450 20px title, 400 12px toggle labels, 500 14px button; JetBrains Mono 400 12px `:active`. | Page #FFFFFF, demo panel #FAFAFA, lines #EDEDED, titles #151515, body #757575, button #151515 | **Good.** Very clear single demo. **Bad:** a still cannot show the press motion. Related skills now visible. |

## Before / after

- before-after-contact-sheet.jpg: each old crop (left) next to its clean re-crop (right), all 5 pairs.

## Sources

- ref-01: https://www.ui-skills.com/playbook
- ref-02: https://www.ui-skills.com/skills
- ref-03: https://www.ui-skills.com/design-md
- ref-04: https://www.ui-skills.com/playbook/use-concentric-border-radius
- ref-05: https://www.ui-skills.com/playbook/add-scale-on-press
