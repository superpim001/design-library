# storyboard-first video (pattern, any story, campaign or just for fun)
source: @HeyAbhishek thread (https://x.com/HeyAbhishek/status/2116142351186088301), saved at /home/box/shared/articles/2026-10-31-xbm-athena-2116142351186088301.md (thread text read in full; video notes by scribe in the folder beside it).
jose's verdict (2026-11-04): keep the idea. he likes the storyboard step. it works for characters and stories, marketing, or fun. skip the paid tools. maybe build our own version.

## the pattern (tool-free)
1. one board image: a character sheet (each character from several angles and moods, color swatches) plus a grid of 8 numbered storyboard frames with camera notes, arrows and timing.
2. one timeline prompt per clip: reference (use the board), subjects (fixed looks), setting, style, audio rule, camera rule, then a second-by-second timeline of shots with a sound note each, then a "do not" list (no extra characters, no text overlays, no music).
3. a re-roll prompt: "rewrite both prompts for a new idea: change characters, object, setting, beats, ending; keep the board structure" so the same recipe makes any new story.
why it works: the board fixes who looks like what and the order of beats before any motion exists, so the clip stays consistent.
use when: any story, character series, marketing sequence or fun short (one example, not the only one).

## what we skip
- the paid video model and the paid image model in the thread. the thread contradicts itself on the model name (2.0 vs 2.5); the video shows "Seedance 2.0 Fast" (scribe's frames).
- no copying the anime look of a studio; characters stay original.

## build our own free local version (idea only; nothing built until jose says try)
- board: made in code (svg or html) with tldraw for live rough sketching: character sheet + 8-frame grid, rendered to png with headless chrome.
- animatic instead of generated video: each frame becomes a shot with a slow push-in, pan or cut, timed from the timeline, rendered with our headless chrome + ffmpeg method (renderAt(t)), sound from our own sfx tools. it will not make moving anime characters; it makes a watchable moving storyboard that locks story and pacing first.
- later, optional: a free image model on jose's RTX 3080 PC for the frames (needs his yes before anything is installed there).
- success test for a first try: one 15 s, 9:16 animatic from a made-up story, board + animatic + a making-of replay, checked at phone size.
