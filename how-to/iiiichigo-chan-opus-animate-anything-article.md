# Make Opus 5.5 Animate Anything: From First Prompt to Finished Film

Source: https://x.com/iiiichigo_chan/status/2112952754826039562 (by @iiiichigo_chan)

Every motion video you have seen from Opus 5.5 is a program. Not a generation, not a render farm, not After Effects. A function that takes a number of seconds and paints one frame.
Once you see it that way, the whole craft changes. You stop asking the model for "a cool video" and start directing a tiny studio: a director who decides what the viewer remembers, an animator who knows weight and timing, a sound designer on the same clock, and a critic who actually looks at the frames.
This course builds that studio from zero, in 8 parts:
How it works - why the model writes code, not pixels, and the four routes to an MP4
Setup - the stack, the skills worth installing, effort levels, house rules
Direction - the brief that gets you a film instead of a template
Engine - a seekable renderer, springs, motion blur, determinism
Characters - animating a mascot in code: rig, squash and stretch, acting
Sound - score and SFX on the same timeline as the picture
Critique - making Opus review its own frames with evidence, not vibes
Ship - every format from one timeline, your pipeline as a skill, and how to sell it
 
Part 1 · How it actually works
01. Code, not pixels
Opus 5.5 reads text and images and writes text. It cannot output a video file. So every clip in this genre is the same trick: the model writes a program that can draw any moment in time, and a headless browser plays the camera.
The contract is one function:
 
A script calls seek(0), seek(1/60), seek(2/60) … takes a screenshot each time and pipes the frames into ffmpeg. Because no frame depends on the one before it, you can jump to second 7.3, re-render only seconds 4–6, and get a byte-identical file every run.
That last property is what makes the whole workflow possible. A video you can't seek is a video you can't debug.
 
02. Four routes to an MP4
The renderer is a choice. Opus will pick one on its own (usually a single HTML file with a canvas), but you get better results when you pick for the job:
A · Raw canvas. One HTML file, Canvas/SVG, Playwright, ffmpeg. Best for showreels, kinetic type, abstract motion, zero dependencies.
B · Framework. Remotion (React) or HyperFrames (HTML + GSAP). Best for series, templates, data-driven videos, team reuse.
C · 3D. Three.js in the browser, or Blender via Python. Best for products, voxel characters, camera moves through space.
D · Hybrid. A video model for base shots, code redraws on top. Best for physics and acting that are hard to hand-code, with an ownable look.
If you want a framework, say it in the prompt. Left alone, Opus prefers route A because it has the fewest moving parts.
03. "One prompt" is half true
Some viral clips really did come from one sentence. Others came from a 10,000-character brief, a folder of skills and an overnight autonomous run. The caption says "one-shot" either way.
 
Think of it as four levels of control. Each level adds one thing the model can no longer guess:
One-liner (~30 words) — tests your setup. The model picks everything.
Branded reel (~300 words) — adds real assets: your URL, logo, screenshots, colors.
State spec (~1–3K characters) — adds a timeline: what is on screen at each beat.
Director's brief (~5–15K characters) — adds characters, references, gates, critique loop, deliverables.
 
Level 1 is a demo of the engine. Levels 3 and 4 are where the work is. The rest of this course lives there.
 
Part 2 · Setup
04. The stack in 10 minutes
The chat app can write an animation. Only an agent with a shell can render it, watch it and fix it. That loop is the difference between "it's a bit mid" and a clip people bookmark, so this course assumes Claude Code.
 
Inside Claude Code:
 
Effort is a creative setting, not just a cost setting. Use medium for small fixes and re-renders, xhigh for a new film, max when the first three seconds have to carry a launch. Almost every clip that went viral ran on xhigh or max.
05. Skills: install taste, not just APIs
A framework skill teaches the model an API. The skills below teach it judgment: timing tables, banned looks, review checklists. Pick by job, don't install everything.
 
LottieFiles/motion-design-skill
Disney's 12 principles adapted for agents, timing and easing tables, emotion → motion mapping.
 
whaleyxbt/claude-motion
Taste rules with numbers, a frame self-review loop, a sound engine, web sims rendered to 60 fps. Install: git clone + read AGENTS.md.
howseen-ai/claude-motion-design
Pure HTML + Playwright + ffmpeg pipeline, prompt library, symptom → fix table, a frame-locked remake mode. Install: copy skill/motion-design to ~/.claude/skills/.
tuzhechen2005/opus-video-skills
One skill per style: hand-painted watercolor, kinetic-type reel.
 
makevoid/motion-graphics-music-video-skill
A full music video from a track + one prompt.
 
Remotion skills / HyperFrames
Route B frameworks.
 
My default: one principles skill + one pipeline skill. Two style skills that disagree about easing will fight inside the same film.
06. House rules in CLAUDE.md
Claude Code reads CLAUDE.md from the project root on every run. Put the rules you never want to repeat there.
 
 
Part 3 · Direction
07. Why default output all looks the same
When a prompt leaves a decision open, Opus fills it with the average of everything it has seen: a gradient, centered type, a fade, a grid of squares, a logo at the end. Hundreds of people ran the same one-line prompt and got reels that rhyme with each other.
You don't fix that with more adjectives. "Premium, cinematic, stunning" is still a gap. You fix it by closing the gaps one by one, with things the model can check.
08. The anatomy of a director's brief
A good brief reads less like a wish and more like a contract. Seven blocks, in this order:
 
Logline. One sentence: what the viewer should remember. Every later choice gets checked against it.
Truth. What the model must not invent: real copy, real logo, real UI screenshots, real numbers. Missing asset → say so before production.
Reference. A frame, a video or a folder, converted into rules (next step).
Beats. States with timestamps. What is on screen at 0.0s, 1.6s, 3.2s…
Rules. Canvas, fps, palette, type, the banned list, the render contract.
Gates. Shot list → stills → animatic → full pass → polish → sound → final. No skipping.
Deliverables. Final MP4, silent cut, poster frame, contact sheet, source with a README.
The best public example of this shape is a director prompt that opens with a role block and defines "finished" as more than "no bugs":
A full director/QA prompt in the replies
09. Turn a reference into rules
"Make it look like this" lets the model decide what "like" means. It copies the most visible surface and misses the structure. So before any code, make Opus write the reference down as numbers:
 
The last rule matters as much as the first four. A reference should teach a method, not hand over someone else's film.
10. Write states, not effects
"Zoom in, morph, add particles" gives the renderer activity with no reason. Write what is true on screen at each moment and let transitions carry the viewer between known states:
 
Two habits make this list usable. Put every moment on the beat grid. And convert time to frames once, from the clock, never by adding rounded frame counts: at 128 BPM and 60 fps one beat is 28.125 frames. Round it to 28 and keep adding, and after 64 beats every hit lands 8 frames late.
 
Part 4 · The engine
11. A seekable film in one file
This is route A, written cleanly. Opus will produce something like it on its own; owning the shape means you can read and repair what it writes. Two ideas carry it: every value is a function of t, and motion blur is just several sub-moments averaged inside one frame.
 
12. The renderer
The renderer walks frame numbers, not seconds, so nothing drifts. --from and --to let you re-render only the seconds you fixed.
 
Prove determinism once per project. Render twice and compare frame hashes, not file hashes:
 
13. Springs: where "expensive" comes from
Cheap motion slides from A to B on a fixed curve. Expensive motion has mass: it accelerates, maybe overshoots a hair, and settles. A closed-form spring gives you that and stays a pure function of t.
 
Snappy — k 320, c 30. ~1% overshoot, settles in ~0.25s. Use on buttons, toggles, counters.
Default — k 180, c 24. No visible bounce, ~0.35s. Use on cards, containers, camera.
Heavy — k 90, c 20. Slow and grounded, ~0.6s. Use on big type, 3D objects, logos.
Playful — k 220, c 12. 25% overshoot and a wobble, ~0.6s. Use on mascots, stickers, emoji.
Here, k is stiffness and c is damping.
The trick most people miss is track(). When a value changes target several times (a cursor, a card, a camera), don't restart the spring. Add one spring per change, each starting at its own time. Motion stays continuous through every retarget, and frame 812 still renders without simulating frames 0–811.
One prompt to refactor an existing film:
 
 
Part 5 · Characters
Most guides stop at type and shapes. But the clips people actually share have someone in them: a mascot that jumps, blinks, gets dizzy, reacts. Character animation is where code-drawn video stops looking like a template, and it is all just the same seek(t) with a few extra functions.
14. A character is a rig, not a drawing
Don't ask for "a cute mascot". Ask for a rig: parts with pivots, a parent for each part, and a pose function that returns numbers for every part at time t. Moving the body moves everything attached to it. Turning the head turns the eyes.
 
Write the character down as numbers in a character bible and keep it in the repo. It is your identity lock: every shot, every subagent, every style change draws from the same sheet.
 
15. The principles, as functions
The 12 principles of animation were written for pencils. In code most of them become a small, reusable function. Here is a full jump in four phases:
 
 
Three more lines give it life:
 
The rest of the principles map just as directly:
Squash & stretch: sx = 1 / Math.sqrt(sy) so volume is preserved.
Anticipation: a small move the opposite way before the main one.
Follow-through, overlap: child reads the parent's state at t - delay.
Slow in / slow out: springs instead of linear or fixed easing.
Arcs: parabolas and rotations around pivots, never straight lines between keys.
Secondary action: blinks, breathing, wobbling arms on a seeded schedule.
Timing: durations in beats, so motion and music agree.
Exaggeration: a single multiplier on squash, overshoot and lag per character.
Staging: one hero move per shot; everything else holds or stays quiet.
If you'd rather not write these yourself, the LottieFiles motion skill teaches the same principles to the agent directly.
16. Acting: pose to pose
Animate a character the way you write the timeline: key poses first, in-betweens last. List the poses at timestamps, let springs carry the character between them, then add the life layer (blinks, breathing, follow-through) on top.
 
Two rules keep it readable. Every pose must read as a silhouette: if you fill the character black, you should still know what it feels. And give every big action a hold, a beat where nothing moves, so the viewer catches up.
The best large-scale proof of this approach is a music video where Opus wrote its own style guide for the character and briefed parallel subagents with it. The source is public:
 
Repo with the character code, storyboard and the guide Opus wrote for its subagents: JohnHeibel/PDoomVideo.
 
Part 6 · Sound on one clock
A silent render looks finished. Turn the sound on and the landing thud arrives late, or the cut misses the beat by a hair, and the whole thing suddenly feels cheap. The fix is structural: picture and sound read from the same list of events.
 
17. One list of events
Define the cues once, inside the film, next to the shots that use them. The renderer exports them, so the sound can never drift from the picture.
 
18. If you have a track: measure it
Never guess the BPM. Measure it, then put state changes on beats and big moments on bar lines.
 
19. If you don't: synthesize it
UI ticks, pops, thuds and whooshes are a few lines of math each. No stock library, no licensing, and every sound is identical on every render.
 
Then mux and master in one step:
 
Three rules for sync:
Sound on the frame or one after, never before. Light reaches you before sound in real life; a hit that leads its picture feels wrong instantly.
Check sync in the final MP4, not the source. Encoders add padding at the start of the audio.
Watch it on mute. Feeds autoplay silent. The picture has to tell the story alone, and sound adds force on top.
 
Part 7 · Critique
Opus 5.5 can see images. That means it can look at what it rendered, and this one habit separates clips that go viral from clips posted with "it's a bit mid". The first render proves the code runs. The review proves the film works.
 
20. Cheap evidence first
A full render is the most expensive way to discover that a headline clips at second 4. Review stills while changes are still cheap:
 
With ?t= in the film you don't even need a full render for the first rounds: open index.html?t=4.2 and screenshot one frame.
 
21. Measure what can be measured
Some defects you can catch without eyes at all. A dead beat is a stretch where nothing moves; you can find every one from pixel differences:
 
A hold you planned is fine. A hold you didn't plan is a bug. The same idea works for brand colors (sample the pixels, compare to the hex), safe areas (is any text inside the outer 6%?) and text size (smallest glyph height at 360px wide).
22. Don't let the author grade the work
If the same session writes a rule and then decides the render follows it, it will agree with itself while the frame disagrees. Two fixes:
Blind review. Send the stills to a fresh subagent that has the brief but not the code or the chat. It sees only what a viewer sees.
Receipts. Every finding needs a timestamp, what is visible in that frame, and, where possible, a measured number. No timestamp, no fix.
 
Then the main session patches only those seconds, re-renders with --from/--to, and runs the review again. Three rounds minimum; stop when every score is 8 or higher.
23. Turn feelings into specs
When you give notes yourself, translate them before you send them. A mood can't be fixed. A number can.
"It's too slow" → cut the hold at 2.81s from 0.5s to 0.25s; keep the next cut on the beat.
"It's too busy" → one hero move per shot; delay secondary elements 150ms.
"The jump feels weak" → anticipation 25% → 35%, stretch 30% → 40%, add 4 frames of hold at the peak.
"Colors look off" → sample the body at 3.0s and match #D77757.
"The transition is weird" → render 2.95–3.05s frame by frame and describe what changes.
And be honest about how many rounds it takes. Good code-drawn films are iterated, not one-shot:
 
 
Part 8 · Ship
24. Every format from one timeline
Never crop a 16:9 render into a vertical. Write shots against a layout function instead of fixed pixels, then render each format from the same timeline:
 
Then render.mjs opens index.html?f=1x1 and index.html?f=16x9 in parallel. One film, three files, every one composed for its frame.
25. Package the pipeline as a skill
Once a film works, the next one should be a sentence. A skill is a folder with a SKILL.md that Claude Code loads when the request matches its description:
 
Now the whole course collapses into one line: /mascot-film for [URL], 15s, vertical, reference ./refs/frame.png.
26. Remake mode
One of the most useful tricks for client work: take a launch video you admire and rebuild it frame-locked for a different brand, then post the two side by side. You learn its timing exactly, and the split-screen is content by itself. howseen-ai/claude-motion-design ships this as a ready-made mode.
Remake for learning and pitching. For anything public, take the grammar (timing, transitions, pacing), never someone else's characters, logo or story.
27. Turning it into money
The pricing anchor is simple: founders used to pay agencies four figures for a 20-second launch film. With a skill and a critique loop you can deliver one in an afternoon.
 
A simple offer that works:
A 15–30s launch film in 9:16, 1:1 and 16:9
An original mascot with a character bible they own
Music and SFX synthesized for them, no licensing
Real product UI, their colors, their fonts
Two revision rounds, each with a contact sheet before the render
Repos to clone
Principles: LottieFiles/motion-design-skill
Pipeline + review loop + sound: whaleyxbt/claude-motion
Pure-code pipeline + remake mode: howseen-ai/claude-motion-design
Style packs (watercolor, kinetic type): tuzhechen2005/opus-video-skills
Music video from a track: makevoid/motion-graphics-music-video-skill
Character film source: JohnHeibel/PDoomVideo
Frameworks: Remotion skills · HyperFrames
TLDR
The one-liner gets you a clip. The studio gets you a film.
Write states, not effects. Turn references into numbers. Build every frame from t. Give your character a rig and a bible. Put sound on the same clock. And never let the author grade the work: render stills, review them blind, fix the three worst, repeat.
Then package it as a skill and the next film is one sentence.
 
✧ The full production prompt - director's brief, character bible, CLAUDE.md and the review prompt in one PDF — is in the replies. Drop it into Opus 5.5 and see what it makes.
✧ Bookmark this before your next animation
✧ Follow @iiiichigo_chan for more Opus workflows