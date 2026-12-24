# Visual References: Bookmark #71 (@poteto, video "how tibo.dog's music was made")

Saved: 2026-12-24 (ET) under Jose's 4:19 PM ET Dec 23 auto-approval for what Athena wants from a review.
Reference only. Do not reuse the tibo.dog name, game art, characters, chat screenshots or the author's words as-is; redraw the layout ideas with our own footage, shapes and words.

## Sources
- Bookmarked post: https://x.com/poteto/status/2119313621188849806 (lauren @poteto, Nov 8, 2026, 1:18:36 AM ET)
- Author self-reply with the music prompt: https://x.com/poteto/status/2119313623155888626
- Linked pages: https://tibo.dog/ and https://tibo.dog/about/
- Full copy read: `/home/box/shared/articles/2026-12-23-x-poteto-2119313621188849806.md`
- Video: 1920x1080, 60 fps, 230.7 s. Crops below are frames pulled from it with ffmpeg (time in the file name).

## Crops (crops/)
| file | time | what it shows |
|---|---|---|
| 01-title-card-1.5s.jpg | 1.5 s | title card: darkened, blurred top-down game field; centered lowercase pale gold serif "how tibo.dog's music was made"; thin gold rule with a small diamond under it |
| 02-chat-scene-9.0s.jpg | 9.0 s | chat scene: white chat window, green right-hand bubbles, pale yellow highlight on the phrase being typed ("a bit softer", "if that makes sense?"), two tilted photos below (anime girl with glasses; keyboard) |
| 03-chapter-handoff-18.5s.jpg | 18.5 s | chapter title "HANDOFF" over gameplay; thin gold rule above the word; translucent sequencer strip along the bottom; small banner "A swarm of fry flies!" |
| 04-chapter-title-handoff-detail.jpg | 18.5 s | close crop of the chapter title: spaced serif caps, gold fill, soft dark shadow |
| 05-chapter-wave-voice-phone-33.5s.jpg | 33.5 s | "WAVE VOICE" over a snowy biome; phone mockup bottom right with a notification "Alex / I'll get you next time, Tibo..." |
| 06-sequencer-strip-33.5s.jpg | 33.5 s | bottom strip close: small icon grid at the left, rows of muted blocks, bright vertical playhead |
| 07-chapter-crossfade-sequencer-88.5s.jpg | 88.5 s | "CROSSFADE" with the sequencer strip showing purple active blocks and the playhead |
| 08-storyboard-grid-189s.jpg | 189 s | "STORYBOARD": near-black page, gold spaced caps under a thin gold rule, grid of labelled thumbnails (A1, B1, B2, D1, D2, H1, T01-T11, M1-M7, C0-C10, L1-L6, D3, E1-E4, F1) in story order |
| 09-animatic-title-192s.jpg | 192 s | "ANIMATIC" chapter title, same style, with a small diamond on the rule |
| 10-animatic-label-200.5s.jpg | 200.5 s | animatic gameplay with a small cream label near the player, "+1, no notes" |
| 11-end-card-226s.jpg | 226 s | end card: same darkened field as the title; "tibo.dog" large lowercase gold serif; rule with diamond; "THE MUSIC" spaced caps; "play it in X" small pale sans |

Also: `font-compare-handoff.jpg` (chapter caps against 16 local serif fonts), `font-compare-title-lowercase.jpg` (title lowercase against 6 local serifs).

## Palette (sampled from the source frames with PIL, median of the bright core pixels of each element)
- Title / chapter / end-card gold text: `#FAE9AF` (title), `#F7E9B4` (HANDOFF), `#F7E6AC` (end card "tibo.dog"), `#F8E6B0` ("THE MUSIC"), `#F7E9B8` ("STORYBOARD")
- "play it in X": pale warm white `#E2E8D5`
- Title/end-card ground (darkened field): `#212115` to `#272D1B`; storyboard ground near black `#09070A`
- Chat bubble green: `#1C9B57`; bubble text `#FFFFFF`; chat window `#F1F0F3` to `#FAFAFA`; typed-phrase highlight pale yellow `#FBEEAB`
- Sequencer strip: translucent dark overlay over gameplay; active blocks muted purple about `#6C5490`; playhead pale cyan-white about `#E4F0F0`. Blocks are see-through, so these are approximate.

## Type (no font is named anywhere in the post, reply or video)
- Chapter titles, "STORYBOARD", "ANIMATIC", "THE MUSIC": inscriptional serif capitals with wide letter-spacing. Closest local match by side-by-side compare: Cinzel; runner-up Marcellus. Visual match only, not confirmed.
- Title card and end card "tibo.dog": same family of inscriptional serif, but lowercase. Cinzel draws its lowercase as small caps, so it cannot be the title face. Closest local match for the lowercase: Marcellus (see font-compare-title-lowercase.jpg). Visual match only.
- "play it in X" and chat text: plain sans. Not matched.

## Layout devices worth copying
- One title system reused for the opening and the close: same darkened background, same gold serif, same thin rule with a diamond. The end card only changes the words (name, then a spaced-caps subtitle, then a small call to action).
- One term per chapter, held about 2 s, top center, over the footage that shows it. The thin rule above the word ties it to the title card.
- A labelled storyboard grid shown inside the film: the plan is visible, each thumbnail carries a short code, and the order reads left to right, top to bottom.
- A persistent translucent timeline/sequencer strip along the bottom that shows which layer is playing, without covering the action.
- Small cream labels near the subject ("approved!", "+1, no notes") as quiet review notes.

## Good / bad
- Good: very restrained palette (one gold on darkened game footage); consistent title furniture; chapter words are short and readable; the storyboard grid makes the process legible; the end card is calm.
- Good: the chat scenes show the real back-and-forth, with the typed phrase highlighted as it lands.
- Bad: chapter titles sit over busy gameplay, so contrast depends on the scene behind them (the drop shadow helps).
- Bad: the bottom sequencer strip is translucent and small; at phone width its blocks and icons are hard to read.
- Bad: storyboard thumbnail labels are tiny; fine on desktop, too small on a phone.
- Bad: the game HUD, damage numbers and banners compete with the explainer text in busy fights.

## Proof of use
- `proof-of-use.png` (1920x1080): four panels redrawn locally from this reference with our own words: (1) title card "how this piano intro was made" in Marcellus on the darkened field, with the thin rule and diamond; (2) one-term chapter title "PEDAL" in Cinzel caps under the rule, plus a taller, more solid layer strip along the bottom with a bright playhead; (3) "STORYBOARD" grid of labelled thumbnails; (4) end card "athena / THE PIANO INTRO" using the same furniture as the title.
- Source: `proof-src/proof.html`; backgrounds `proof-src/bg-dark-field.jpg` (gameplay frame at 185.0 s, blurred and darkened, no source text) and `proof-src/bg-gameplay.jpg` (crossfade frame with the chapter title patched out).
- Phone-size checks: `proof-src/proof-of-use-phone.jpg` (1280 wide) and `proof-src/proof-of-use-390.jpg` (390 wide).
- Rendered with headless Chrome; jpgs with ffmpeg. No cloud or paid tool.
