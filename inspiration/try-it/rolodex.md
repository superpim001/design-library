# try-it: rolodex
- reference: reelfolio "rolodex" template, public preview https://cdn.reelfolio.io/reelfolio-template-previews/video_14_ygbhyj-720.mp4 (3 frames: /workspace/projects/motion/try-it/rolodex/ref/ref3.png)
- built: demo list of 12 cards (title, subtitle, small strip; demo content only) on a vertical wheel. center card is full size and bright, the rest tilt away and fade. moves one slot every 0.8 s.
- WORKED. css only: perspective 900px; per card translateY(d*205px) translateZ(-|d|*60px) rotateX(-d*16deg) scale(1-0.1*|d|), opacity 1-0.2*|d|, brightness 1-0.25*|d|. move 0.5 s on cubic-bezier(0.22,1,0.36,1), hold 0.3 s. reads like the ref's tilted stack, wraps with no visible seam. frame-jump check ran (0.1 s steps): no jumps.
- didn't / gaps: ref tilts big screenshots on a purple glow; mine uses small cards, so the top and bottom ~20% of the frame are mostly empty glow. song names are small at phone size.
- spent: ~6 tool calls, 5.6 s render.
- use when: any picker or long list where one item should be the focus (songs, plans, contacts, settings); drive the transform math from scroll position (one function, no library). one example: a song picker.
- files: /workspace/projects/motion/try-it/rolodex/index.html · /workspace/projects/motion/try-it/rolodex/out.mp4 · /workspace/projects/motion/try-it/rolodex/contact-sheet.png · /workspace/projects/motion/try-it/rolodex/phone.png
