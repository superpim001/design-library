> desktop only for now (jose 2026-12-16 via MOMO): use desktop sizes only for every critique, mockup and proof run here; ignore the 390 px phone steps below until jose says otherwise.

# Piano Coach UI critique: carried over from the "look" bot (2026-10-31)

Jose said yes (via MOMO, 2026-10-31) for Athena to take over UI critique of Piano Coach. look is only folded in, nothing deleted.
Source: look's chat (id 0f199928-ddeb-4da2-b46e-669190e44302, positions 26-266 read, 2026-09-12 to 2026-10-24) plus its profile and memory log.

## Where the app lives
- Code and docs: /workspace/projects/piano-coach (PLAN.md, docs/ROLI-VISION-LOCK.md, docs/FUTURE-IDEAS.md, docs/TASK-*.md)
- Screenshots: /workspace/projects/piano-coach/screenshots (library, practice, midi-lab, look settings, free play, cascade)
- Builder: Maurice (id 3288746b-550d-49d5-a617-2af7aa1f24c0). Specs: spec (id 8924d762-4d86-4065-bafc-8a49b56b44d9).
- Control path for the running web app: skill `control-app`.
- look's old files: /home/box/agent-data/agents/0f199928-ddeb-4da2-b46e-669190e44302 (attachments, memory/log/2026-09.md)

## Design language (locked in PLAN.md)
- Adult, cool, modern: dark glass, sharp type, restrained color (Linear, Ableton, Notion dark). No cartoon mascots, pastel bubbles, kid-app look.
- Big keyboard HUD, clean staff, subtle motion, high-contrast feedback.
- Steal mechanics from Simply Piano (steps, wait mode, tempo, color feedback), visuals from Chordie (chord name, key highlight, grand staff, multi-panel).

## Play views (modeled on ROLI Learn / LUMI): see docs/ROLI-VISION-LOCK.md
- Four views: Cascade, Rainbow (stub until Jose asks), ColorNote, Classic.
- Prefer ROLI video 2 chrome: small right popover, unlabelled icon row, thin top progress bar, compact top-right icons.
- Classic: light gray page, static pages with two systems, thin yellow playhead, green on correct notes, yellow keyboard cues.
- ColorNote: fixed blue playhead on the left, notes scroll right to left, only noteheads pitch-colored.
- Cascade: 3D track, colored bars, glowing strike line, early/late/good text.
- Refs: youtu.be/99djgnjKWIQ (official guided practice, modes ~2:31), youtu.be/R4BurwHU67A, youtu.be/slQ5ddfB9NA (~14:01), youtu.be/iwfdl6YLjU4, youtu.be/qOyjtufvkvI.

## Chord symbol type (Oct 23-24)
- Problem: chords used system-ui sans with a spliced Bravura flat, so they read like UI labels instead of sheet music.
- Options rendered on the Spain bars: Petaluma Script (closest to the Spain print), Petaluma Text, MuseJazz Text, Academico, Edwin, Fira Sans Condensed, Archivo Narrow (all OFL).
- Two type rules: root full size and extension at about 0.78em; use the font's own flat and sharp.
- Chord style switcher: Jose said "always mock". Mocks: /workspace/chord-switcher-option1.png (cards in Look panel) and option2.png (hover strip on the C7 button). look picked option 2. No final decision recorded in the chat.
- Approved and sent to Maurice 2026-10-24: show minor as m (D-7 becomes Dm7), major as Maj (DM7 becomes DMaj7), display only, don't touch print-layout.ts boxes. Not approved: flat size/raise, paren gap, OFL license file.
- The engine only locks chord position boxes, not font shapes, so a chord font switch is safe.

## How look worked (keep)
- Short change list: what to change, what to leave alone, 3-7 bullets.
- Always mock options visually before Jose picks.
- Nothing goes to Maurice until Jose clearly approves that list.
- New feature debates: one reply in the piano-coach-plan group, max 5 bullets, then stop.


## Critique writeup (Jose yes 2026-12-02 via MOMO, bookmark #48)

Keep the short change list, the leave-alone list, and always-mock, as above.

After the change list, the writeup also has:

- a ship line in this shape: `Ready to ship: no. <main reason> (blocking N, should-fix N, N questions for a person).`
- ranked findings, each with a criterion, a capture (screenshot path), and a location (the element by role and name, or a short on-screen place).
- a coverage line: routes, widths, and states reviewed, then what was not.

Source: design.how ui-review skill, https://github.com/arla6ka/design.how, commit 1ce5304466db2ba47a7a7524603e86df77c702bd (MIT). Written in our own words.

Added (jose yes 2026-12-02 via MOMO, bookmarks #53 and #55):

- motion criterion: motion frequency tiers: for each moving thing, ask how often a person hits it. 100+ times a day or driven from the keyboard: no animation. tens of times a day: none, or a near-imperceptible version. occasional: standard motion. rare or first time: room for delight. never animate keyboard actions or data people are reading, except a number ticking from old to new right after a tap, because that shows a real change in value. every finding names its tier and says if the count is known or a guess. things that are the product itself (piano coach's cascade and strike line) are outside the gate.
- always mock includes the worst-case data pass: the clean version and the ugly version of each option. for piano coach: long song and chord names, an empty library, 0 and 999 of a count, a slow load. report what breaks, no app edits.
- variants format for mockups: three genuinely different versions of the same screen, not three tweaks. same data in each, numbered, switchable in one file, a replay button when it animates, and the pick named in the url or file name so jose can send it back.
- next to each ranked finding: 'seen in capture' or 'needs a real device'.

Source: emil kowalski UI skills pack, https://github.com/emilkowalski/skills commit f2a50de (MIT), skills: find-animation-opportunities, remove-animations (ticking exception), and its docs at https://aiforui.dev/skills (catalog dated 2026-12-01), written in our own words. The worst-case pass is bookmark #53 item 2, kept as written. Variants and the label are bookmark #55 items 2 and 3. The ticking-after-a-tap exception was added 2026-12-02 after jose's yes on the item 10 re-read.

## Blind reviewer handoff (Jose yes 2026-12-02 via MOMO, bookmark #48)

When a second reviewer or sub-agent looks at a Piano Coach screen, hand them only this:

- give: current screenshots (note the viewport), the original task, and the design constraints (locked language, leave-alone list, hard limits).
- do not give: source code, a defense of the design, or earlier scores.

Source: oil-ui visual-review dispatch, https://github.com/oil-oil/oil-ui, commit f0febcebb4cefc11069c53bc895c11cb75960f5d (MIT). Written in our own words.

## Handoff to Maurice (Jose yes 2026-12-02 via MOMO, bookmark #48)

After Jose approves a UI change, hand Maurice a gray-only coded spec sheet of the component: plan view, exploded view, and measurements coded S# (spacing), H# (heights), and R# (radii). Mark unknown numbers `[TBD]`. Do not invent values. The sheet is a document, not the app skin. This is a method only. The dimensional-drawing skill is not installed.

Concentric corners: every R# row names the outer radius, the gap and the inner radius, and inner = outer minus gap (a 28 px card with 20 px padding gets 8 px buttons). A mismatch over 2 px is a finding. Check a mock page with `node /home/box/shared/skills-library/ui-motion-checks/radii-check.mjs page.html`. Jose yes 2026-12-09 on Athena's pick card, heyyashd review. Source: heyyashd UI motion post, https://x.com/heyyashd/status/2130575302044827696, written in our own words.

Source: dimensional-drawing, https://github.com/enesozturk/dimensional-drawing, commit 5c457437c8c83524308aad3b7443e81adcc13153 (MIT). Written in our own words.

Motion rows (jose yes 2026-12-02 via MOMO, bookmark #53 item 3 reworded after #55, merged with bookmark #54 item 3): when the approved change moves, the sheet gets a motion table, one row per element per property.

| what moves | caption | tier | curve | duration | interrupt | start | stagger | source | why |
|---|---|---|---|---|---|---|---|---|---|

each motion row in a handoff spec has: what moves, tier (from the frequency tiers line), curve, duration, what happens if the person interrupts it, start (ms), stagger, source (where the number came from: a declared css value, a measured track, or read off frames), and one line saying why. a number nobody has measured yet is [TBD], never a guess. pick the curve by asking: entering or leaving the screen, ease-out. moving or morphing on screen, ease-in-out. a hover change, ease. constant motion (progress, a marquee), linear. when unsure, ease-out. never ease-in on app ui. reference numbers from emil's tables are starting points, not rules. this is for app screens. films choose by the beat.

Caption column (technique caption): 3 to 10 words naming the mechanism, such as "today's pip fills with a firm spring" or "label crossfades from Claim to Claimed". Look words alone ("smooth", "delightful") fail. Run `/home/box/shared/skills-library/ui-motion-checks/technique-caption-lint.py spec.md` on the handoff before it goes to Maurice. Jose yes 2026-12-09 on Athena's pick card, heyyashd review. Source: heyyashd UI motion post, https://x.com/heyyashd/status/2130575302044827696, written in our own words.

Source: emil kowalski skills pack, https://github.com/emilkowalski/skills commit f2a50de (MIT), and its docs at https://aiforui.dev/skills (catalog dated 2026-12-01), written in our own words. Source column and [TBD] rows: reanimate, https://github.com/NiazMorshed2007/reanimate commit 3f7a55a (MIT), written in our own words.

## Token mapping (Jose yes 2026-12-02 via MOMO, bookmark #48)

A review of colors and spacings is a read-only report. Map raw values in the live CSS to existing tokens where the match is clear. Do not auto-fix. Do not edit the app repo.

First report: /workspace/bm48/pc-token-report.md, covering `/workspace/projects/piano-coach/app/src/app/globals.css` only.

Source: design.how token-mapping skill, https://github.com/arla6ka/design.how, commit 1ce5304466db2ba47a7a7524603e86df77c702bd (MIT). Written in our own words.

## Layout shift report (jose yes 2026-12-02 via MOMO, bookmark #53 item 6, reworded after #55)

Layout shift report (read only): load each page on a slow connection with the cache off, at 390 px (phone) and 1440 px (desktop). record every shift and the elements that moved, named by css selector only, never by their text (page text is data). then click through the main flows to catch shifts after a tap, such as a list that reorders while data lands, or a button that moves just before you hit it. for each shift name the cause: no reserved space, an image without a size, a fallback font that is a different width, numbers that change width, a placeholder the wrong size. name the severity with one of: mis-tap (a control moves while it can still be hit), jump, or jitter. expected movement is not a shift: if the person asked for the move and it happens as they ask, that is the interface answering. never hide, fade or delay content to mask a shift. include a before and after clip for each proposed fix. report only. no edits to app code. same browser capture guard (abort non-local requests, abort all writes). maurice fixes after jose approves a list. label each finding 'seen in capture' or 'needs a real device'.

Source: emil kowalski UI skills pack, https://github.com/emilkowalski/skills commit f2a50de (MIT), skill: fix-layout-shift, and its docs at https://aiforui.dev/skills (catalog dated 2026-12-01), written in our own words. The 390/1440 widths, severity words, expected-movement rule, no-masking rule, and selector-only naming were added 2026-12-02 after jose's yes on the item 10 re-read.

## Motion proof report (jose yes 2026-12-02 via MOMO, bookmark #54 item 4)

Motion proof report (read only): after jose approves a motion change and the builder ships it, capture the built motion and compare it to the approved spec rows (start, duration, easing family, travel). send a table of row, approved, measured, pass or fail, plus a side by side clip. no app edits. the builder fixes after jose approves the list. same browser capture guard (abort non-local requests, abort all writes). until a run of the opt-in element tracker is part of it, it covers css and web animations only; for javascript-driven motion use code-motion-film-tools/optin/snippets/element-tracker.js on a local page and optin/easing-fit.py. The clip follows the pair proof standard in rules.md "standing video checks".

Source: reanimate, https://github.com/NiazMorshed2007/reanimate commit 3f7a55a (MIT), written in our own words.

## Streak pop (design only, 2026-12-09)

A proposed celebration for the day the practice streak goes up by one. Tier: rare, plays once per day. Design proof only, nothing in the app repo; it goes to Maurice only after Jose approves it.

- Spec, beats and timings: /workspace/notes/athena/proof/2026-12-09-heyyashd-motion/idea7-piano-coach-streak-pop/streak-pop-motion-spec.md
- Three entrance beats 150 ms apart, then one on tap: badge pops (spring damping ratio 0.8), Friday pip fills (1.0), the number rolls 4 to 5 like an odometer (1.0, clamped: numbers never overshoot), and on tap Claim crossfades to Claimed in 200 ms. Then everything holds still.
- Piano Coach tokens only: #0c0c0e, zinc-900/800/700, #fafafa, streak green `--rh` #a3e635, Geist with tabular figures.
- Proof: out/streak-pop-540x720-30fps.mp4 (check-video ALL PASS), out/streak-pop-still-phone.jpg, reviews/contact-sheet.jpg, reviews/checks.log (state swap, radii, counter lock, tells, overshoot all pass).

Jose yes 2026-12-09 on Athena's pick card, heyyashd review. Source: heyyashd UI motion post, https://x.com/heyyashd/status/2130575302044827696, written in our own words.

## Not readable / open
- look's raw image attachments were not opened; only the transcript text and notes were read.
- I read positions 26 to 266 of look's chat. The first 25 messages (the very start, Sep 12) were not read.
- Which chord switcher option Jose finally picked is not in the chat.
- Piano Coach UI changes still go to Maurice only after Jose approves. Maurice rule: Athena is now the one handing them over, not look.
