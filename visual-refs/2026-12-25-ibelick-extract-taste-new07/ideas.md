# Ideas from extract-taste (bookmark new #7), general across any app or subject

1. **Examples of taste, not words about it.** When Jose gives a reference, answer with rebuilt pieces (palette, type, signature, elements) instead of style adjectives.
2. **Role-named values.** Put 4–12 values in `:root` named by role (`--taste-ground`, `--taste-ink`, `--taste-accent`), never by the source, so a builder lifts them in one go.
3. **Rules that a capable model would get wrong.** 3–6 one-line rules, each with a number; layout as shares and relations, never coordinates.
4. **Pieces come from the medium.** Interfaces get component states; images get marks (shapes, lettering, grain, crop); video gets cuts and timing; objects get materials. Nothing borrowed from another medium.
5. **Application piece as the transfer test.** Always one piece that puts the taste on something the source doesn't have (a ticket, a dialog, an empty state). Check it against the rules.
6. **Licensed-font swaps recorded.** Name the source face, then the closest open-licence face under Swaps. Never copy the source's font files.
7. **Source shown once, whole, not committed.** One Source piece for comparison, with a `.gitignore` for `source.*`; every other picture is drawn.
8. **Check gate before showing.** Automated checks for placeholders, missing Palette/Fonts/Type scale/Signature/Application, repeated large lines, unloaded fonts, motion without reduced-motion, interactive pieces without focus styles, then compare each piece at 1:1 with the source in a fixed order: largest type size and weight, line height and tracking, ink levels, hairlines and radii, spacing, states and timing.
9. **Picked colours beat averaged colours.** k-means palette shares are good for proportions, but `pick` at a point gives the true hex (proof: k-means gave #d22503 and #050303; picks gave #d82300 and #000000).
10. **Comments pinned on pieces.** The canvas vendors @neueface/annotate (MIT) so Jose could pin comments on pieces and copy them for the agent. Fits his preference for commenting on the exact element.

## Athena adaptations
- No deletes: run a copy of measure.mjs with the temp-profile `rmSync` disabled (done in the proof).
- No installs: `npx skills add` not run; files read from Koppie's saved copy.
- Phone: canvas overview labels are small; show pieces one at a time (`?solo=<id>`) or on a proof board for Jose's phone.
