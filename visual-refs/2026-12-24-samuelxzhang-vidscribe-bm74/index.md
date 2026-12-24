# Visual reference: Samuel Zhang, vidscribe demo (bookmark #74)

- Source post: https://x.com/samuelxzhang/status/2122058913692746224 (Sunday, November 15, 2026, 3:07 PM ET), "introducing /vidscribe let your agents watch videos"
- Repo: https://github.com/SamuelZ12/vidscribe (MIT). The demo shows the v1 picture commands, removed Nov 22, 2026 in commit 20e0151; the v1 tag (c1fa8d2) still has them.
- Saved: 2026-12-24 under Jose's 4:19 PM ET Dec 23 auto-approval for what Athena wants from a review
- Saved copy: /home/box/shared/articles/2026-12-24-x-samuelxzhang-2122058913692746224.md
- Source video: 22.06 s, 1920x1080, in the article folder under video/
- Proof of use: /workspace/reviews/bm74/proof/bm74-proof.mp4 (8.0 s, 1280x720, 30 fps, headless Chrome + ffmpeg), contact sheet bm74-proof-contact.png, making-of replay bm74-proof-making-of.mp4

## Crops (10 frames from the post video, plus thumbnail and GitHub card)
1. `crops/01-terminal-command.jpg`: typed monospace command top left, `$ vidscribe https://youtu.be/...`, `$` grey, command name blue, rest off-white, on near-black.
2. `crops/02-player-opens.jpg`: the source video appears as a small player under the command.
3. `crops/03-frames-fan-out.jpg`: the player turns in 3D and fans into a stack of frames receding to the right. Strong "one video becomes its frames" beat.
4. `crops/04-transcript-only.jpg`: transcript panel alone, timestamped lines in grey monospace.
5. `crops/05-overview-sheet-and-transcript.jpg`: 4x4 overview sheet of 16 frames on the left, transcript on the right with `#` section marks in blue and grey timestamps.
6. `crops/06-scan-range.jpg`: `--scan 1:26-1:40` sheet of 16 frames, a right-hand list of four timestamps, and a full-width filmstrip along the bottom with thin tick marks, a blue box on the scanned frame, and `0:00` / `3:33` labels at the ends.
7. `crops/07-at-full-frame.jpg`: `--at 1:35`, one frame shown full size with a blue outline, timestamp list beside it.
8. `crops/08-score-transcript-only-15.jpg`: score card, `transcript only`, huge red `15`, small `% correct`, thin progress bar, small grey caption `156 questions about 21 videos, graded blind`.
9. `crops/09-score-with-vidscribe-96.jpg`: same card, `with vidscribe`, huge green `96`, bar filled.
10. `crops/10-install-command.jpg`: end card `$ npx skills add SamuelZ12/vidscribe`. Not run.
11. `crops/11-thumbnail.jpg`: post thumbnail.
12. `crops/12-github-card.jpg`: GitHub link card.

`contact-sheet-2fps.jpg`: the whole 22 s at 2 fps.

## Palette (sampled from the crops)
- Ground: `#080A09`
- Command name and highlight outlines: `#65A7F5`
- Main text: `#EBEDEC`
- Secondary grey (timestamps, captions): `#717372`
- Low score red: `#EA6371`
- High score green: `#53F480`

## Type
- One monospace face throughout, regular and bold. Not named on screen; a visual match only, not checked against a specimen.

## Good / bad
- Good: one idea per beat, lots of black, the command stays pinned top left so each step reads as the next command, the filmstrip gives position in the whole video, colour only for the score.
- Bad: the score card sells 15 vs 96, but the repo's own benchmark page says those runs told agents not to use ffmpeg, so it compares seeing the video with not seeing it. The later fair test was 38.2% vs 37.7%. Don't copy the claim, only the card layout.
- Reference only. Music-video footage inside the frames is third-party.
