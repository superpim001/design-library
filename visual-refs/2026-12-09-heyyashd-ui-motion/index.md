# Visual references: Yash (@heyyashd) "How to Make AI Animate UI Like a Real Motion Designer (Full Course)"

- Source post: https://x.com/heyyashd/status/2130575302044827696 (posted 2026-12-09 3:08 AM ET, which is 08:08 UTC)
- X article behind the post: https://x.com/i/article/2130545837252190208
- Saved article text, cover image and the 3 source videos: /home/box/shared/articles/2026-12-09-x-heyyashd-2130575302044827696/ (article.md, images/00-cover.jpg, video/v1-10s.mp4, v2-15s.mp4, v3-10s.mp4)
- Review: /workspace/notes/athena/references/heyyashd-ui-motion-review-report.md
- Ledger rows that point here: rows 276 to 283 in /home/box/shared/design-library/idea-ledger.md (status proposed)
- Contact sheet of every crop: contact-sheet.jpg (1080 px wide, phone size)
- Made 2026-12-09 by Athena. Why this folder exists: Jose, 2026-12-09, "when i give articles that examples like this one she needs to keep them as a visual refernce".
- Rights: these are screenshots of one author's product promo (D3 Motion Pro). Reference for analysis only. Private repo. Never reuse, republish or copy the widgets.

## How the crops and values were made

- 17 crops (jpg, quality 90). The cover crops are cut from the 3000 x 1200 cover image. Every other crop is a still frame cut from one of the three 1440 x 1080 videos at the timestamp named in the table. No upscaling and no edits.
- A still cannot show motion. Each crop shows one moment. The motion itself is in the videos linked above, and my frame-by-frame reading of it is in the review report.
- **Printed** means a value is written in the image. Only the widget names in 04a to 04c are printed. No hex code and no font name is printed anywhere, so every hex below is **sampled** and every font is **unconfirmed**.
- Sampled hex: the most common exact pixel colour inside a colour family (white, warm page, dark, one saturated family), counted over the crop. The source is H.264 video or JPEG, so values can be off by a few units. Check: the blue on the cover sampled as #2663E8 and the pricing button as #2361EA, which both sit next to Tailwind blue-600 #2563EB. I name that as a guess, not a fact.
- Font: the letterforms (a geometric sans with a round double-storey "a", straight "y" and a very bold weight on the cover headline) look like Plus Jakarta Sans. Unconfirmed. Close lookalikes are Manrope and Onest. One family appears on every panel, so I list it once here and repeat "unconfirmed" in each row.

## 01 Cover (source: images/00-cover.jpg)

| File | Shows | Font | Hex (sampled) | Good or bad |
|---|---|---|---|---|
| 01a-cover-headline-panel.jpg | Pill "D3 MOTION PRO · FULL COURSE", three-line headline "Make AI / Animate UI / Like a Studio." with the middle line in blue, one grey subline, a dark pill of three feature names. | Plus Jakarta Sans ExtraBold for the headline (unconfirmed); caps 700 for the pill (unconfirmed) | page #F5F3EF; ink #151517; blue #2663E8; grey subline about #5B6376 | Good. One ink, one blue, one warm page. Only one word group gets the accent, and it is the verb phrase, not a random word. Small bad: all-caps pill label above the headline is on our "typographic tells" list (ledger row 170). |
| 01b-cover-widget-collage.jpg | Six UI widgets on the warm page: wallet, activity goal, energy graph, streak, healthy habits and a Claim button. | same family (unconfirmed) | page #EFEDE9; card #FFFFFF; dark card #111113; blue #0756CE; green #089E4A; orange #E89F25 | Good. Light cards on a warm page, with one dark card for rhythm. Each widget keeps one hero accent. Bad: six widgets in one image is a catalogue, not a system; nothing says which rule makes them one family. |

## 02 Before and after (source: video/v1-10s.mp4, 10 s, 60 fps)

| File | Shows | Font | Hex (sampled) | Good or bad |
|---|---|---|---|---|
| 02a-before-plain-ai-prompt-card.jpg (t = 4 s) | The "plain AI prompt" card: dark indigo gradient, "NEW ✨" pill, "Daily Progress", "111 kcal", pink-to-violet bar, violet "Log Activity" button. Caption in the video: "Default ease-in-out fade, purple gradient, pulsing pill, and instant text swaps." | neutral bold sans (unconfirmed) | page #EFEBE5; gradient #252261 to #3F238A; violet #8C61EB | **BAD, DEFAULT, DON'T DO THIS.** It is the exact AI look the article lists: purple gradient, pulsing badge, instant swap. Caution: it is also a strawman, built to look bad. |
| 02b-after-activity-card.jpg (t = 4 s) | "Good morning, Mira" card: Today / Week toggle, 460 kcal, "Goal reached!" green chip, seven orange bars with a "115 kcal" tooltip on the 6p bar, three quick-log tiles (Walk, Run, Yoga) with orange values. Hand cursor guides the eye. | Plus Jakarta Sans 700 for the name and 500 for labels (unconfirmed) | white #FFFFFF; page #EFEBE5; ink #131313; orange #EF8421 to #F4921E; grey track about #EDECE7 | Good. White inner card on a lighter outer shell, one orange accent, and a number (460) with a small unit (kcal) beside it. Inner tiles sit with even padding inside the card. Not verified: the "concentric radii" claim; I did not measure radii. |
| 02c-after-activity-card-week-state.jpg (t = 7 s) | The same card after the Week toggle: label becomes "Weekly activity goal", number reads 2599, bars switch to M T W T F S S. | same family (unconfirmed) | same as 02b | Good. Shows a state change of data, labels and bars in one move. I checked 18 frames at 12 fps of the 300 to 420 step in the same video (t = 1.5 to 3.0 s): the number counts 300, 318, 392, 424, 425, 421, 420 and the unit "kcal" stays at the same x position in every frame, so the digit width holds. The count also passes the target (425 against 420) before it settles, which breaks our own rule "never overshoot a number" (code-motion-film reference, brand-system SKILL.md). |

## 03 Ten widgets on one page (source: video/v2-15s.mp4, 15 s, 60 fps, still frame at t = 6 s)

| File | Shows | Font | Hex (sampled) | Good or bad |
|---|---|---|---|---|
| 03a-ticket-payment-successful.jpg | Ticket with notched edges: green check badge, "Payment Successful!", ticket number, price $35.00, card chip, barcode. | same family (unconfirmed) | white #FFFFFF; ink #131313; green about #6AC91D | Good. Real-object metaphor (a paper ticket) with a physical reason to tear or slide. Bad: barcode and card details are decoration. |
| 03b-leather-wallet-pocket.jpg | Quilted black leather wallet holding blue, green and orange currency cards (Euro, US Dollar, Nigerian Naira) and a "Collapse cards" link. | same family (unconfirmed) | blue #0756CE; green #039F48; orange #D79013; leather #131317 | Good. Three flat accent cards against one dark object keep the colour count readable. Caution: the stitched leather is 3D art, not easy to draw in code. |
| 03c-pricing-card-lifetime.jpg | Pricing card with a Monthly / Lifetime toggle, "$29 one-time payment", struck-out $49, an 8-line feature list with check marks, a blue "Get Lifetime License — $29" button. | same family (unconfirmed) | white #FFFFFF; button blue #2361EA; badge blue about #5177CC | Good. One button colour, one price in large type. Bad: eight feature lines is a lot for a phone. |
| 03d-prize-claimed-card.jpg | Dark card: confetti around "$100" on a "CLAIMED" silver plate, "Claim your prize!" and a mint-to-lime gradient button "$100 Added to Wallet". | same family (unconfirmed) | dark #131319; mint #43F5D7; lime #9EF654 | Mixed. Strong reward moment. Bad: the neon gradient button and confetti are the "glow" default the article warns about. |
| 03e-hanging-subscription-card-scissors.jpg | Black membership card hanging from a thread, with scissors above it. "Pro Creative Studio, $19 / month", feature check list, a "Cutting thread…" button. | same family (unconfirmed) | page #EFEBE5; card #17191D; gold badge about #C3AC58 | Good for the idea: the cancel action is the physics (snip, drop). Bad: the metaphor makes "cancel subscription" feel playful, which can read as a dark pattern. |
| 03f-streak-dark-widget.jpg | Dark streak tile: flame, "32 DAYS", Mon to Sun check circles (Thu is a ring still filling), "STEPS 8450 /10,000", green bar at 84%. | same family (unconfirmed) | dark #171919; green #58E039 | Good. One neon green on neutral dark, and numbers have a fixed width. Bad: green on dark is near the "neon glow" default; it works because it is one accent only. |
| 03g-healthy-habits-streak.jpg | Light card with a gold laurel badge, "4 Day Streak! Keep the momentum going!", Mon to Sun medals, days 7 8 9 as plain numbers, a black full-width "Claim" button. | same family (unconfirmed) | white #FFFFFF; grey shell #E5E7EB; gold #FDC93E; button #111113 | Good. One hero accent (gold) and one black button. The days roll from number to medal. |
| 03h-home-energy-graph.jpg | "Main House" card: 0.7 kW, green area graph with a "9.2 kW" tooltip on FRI, "Smart Saver" toggle (on, green), "Find peak windows" row. | same family (unconfirmed) | white #FFFFFF; green #22C45E | Good. Calm, one green, a clear focal tooltip. |
| 03i-daily-activity-widget.jpg | The 02b card at another moment (cursor on the label). | same family (unconfirmed) | orange #F08423 to #F5921E | Same note as 02b. |
| (not cropped) | "Essentials only" pill, the collapsed state of the cookie card. Seen in the contact sheet frame but not saved as its own crop because 04c shows the full cookie card. | | | |

## 04 Three named widgets with the author's own captions (source: video/v3-10s.mp4, 10 s, 60 fps)

| File | Shows | Font | Hex (sampled) | Good or bad |
|---|---|---|---|---|
| 04a-wallet-pocket-labelled.jpg (t = 6 s) | Wallet with only two cards visible and a caption "Leather Wallet Pocket: Pointer-following spring + stacked cards" (printed). | same family (unconfirmed) | page #EFEBE5; green #039B46; orange #E48C05 | Good. The caption names the technique, not just the look. |
| 04b-laurel-streak-pop-labelled.jpg (t = 8 s) | Laurel badge pops, "5 Day Streak!" and the button goes from "Claim" to "Claimed". At this frame both words are visible on top of each other. Caption (printed): "Laurel Streak Pop: Staggered springs + tabular day roll". | same family (unconfirmed) | button green #136036; gold #C6B245 | **Good, and it proves rule 2 of the article.** The two labels overlap for a few frames and crossfade. They do not swap at 50%. |
| 04c-cookie-bite-morph-card.jpg (t = 8 s) | Cookie banner card: cookie emoji, "We use cookies", "No thanks" and a black "Accept" button. Caption in the video (printed): "Cookie Bite Morph: Lead/trail pill-to-card expansion". | same family (unconfirmed) | white #FFFFFF; button #0D0F11; cookie gold #F4AA1D | Good. A pill grows into the card, so it reads as the same object. Bad: cookie banners are a dark-pattern place, and the playful animation hides that. |
