# Opus 5.5 Motion Playbook
Author: clayo (@0xclayo)
Post: https://x.com/0xclayo/status/2111079749342675440
Posted: 2026-10-16T13:00:08 UTC
Fetched: 2026-10-27 (ET) via the X post lookup (get_posts_by_ids, built-in X reads). Body = field article.plain_text, copied verbatim and complete (23941 chars).
Code/prompt blocks: the article has 48 code-block entities (article.entities.code). X's plain_text drops them from the body, so they are appended verbatim, in article order, in the appendix below; their exact position in the text is not given by the API (the body usually says 'here's the prompt:' etc. right where one belonged).
Media in article: 5 images/videos, not transcribed (text only).
Links in article: beats.py
Embedded X posts (ids): 2103707054108299437, 2102801274173587569, 2103315922098470926, 2108899503092740561, 2102870353781641416, 2103273003555402193, 2109705700930957328, 2102435511222890900
Mentions: @0xkerazcity, @pradeepXkapoor
Note: library.md credits @0xkerazcity, but X returns this post's author as 'clayo' (@0xclayo), user id 2061554471071633408 (same account, handle apparently changed). The status URL is unchanged.

---

Opus 5.5 Motion Design: The Complete Playbook
Since Claude Opus 5.5 dropped on September 22, my feed has been nothing but motion design: showreels, launch films, music videos, 3D loops. All of it rendered from code. Almost all of it captioned "one prompt".
Some of those really were one prompt. Most weren't. The gap between the two is what this article is about.
 
Here's the part most people miss. Opus 5.5 doesn't make videos. It can't output an MP4. It writes a program that draws every frame, a browser plays that program one frame at a time, and ffmpeg stitches the frames into a file.
So the quality of your video comes down to two things:
The decisions you hand it. Every line you leave out, Opus fills with a default. Those defaults are the "AI look" you've already learned to scroll past.
The loop you let it run. When Opus can render its own frames and look at them, it fixes what's wrong. When it can't, you get its first draft.
Thariq from the Claude Code team summed up that gap in one post:
 
I went through the posts that defined this trend and put everything into one playbook, so you don't have to reverse-engineer it from fifty threads. What each line of your prompt makes Opus decide, what it falls back on when you're vague, how to make it check its own work, plus every prompt, number and script you need. All of it is copy-paste ready, and every script in here was actually run.
What's inside
TL;DR: the 12 rules in one table
How it works: code, not pixels, and the 4 routes from a brief to an MP4
The prompt ladder: from an L1 one-liner to an L4 director's brief, with a template for each level
Inside Opus's head: what every prompt line changes, and what it defaults to when the line is missing
Setup: chat app vs Claude Code, effort levels, house rules
The engine: the render contract and a renderer you can copy
The numbers: easing, springs, durations, beat grid, animation principles
The critique loop: how to make Opus watch its own frames
Sound: it can't hear, so it measures
Loops and export for X
Pick your engine: plain HTML, Three.js, Remotion, HyperFrames, GSAP
Fixes: every common failure with the prompt that fixes it
The director's brief: the full template behind the 12-hour runs
FAQ and glossary
No After Effects. A browser, a terminal and Opus 5.5.
TL;DR: the 12 rules
If you read nothing else, read this table. Everything below explains one of these rows.
 
Screenshot it. Then keep reading for the why and the how.
 
Part 1. What actually happens when you ask Opus for a video
Opus 5.5 takes text and images in, and puts text out. That's the whole interface. So every clip in this trend is a program Opus wrote, plus something that turned that program into frames.
Here's the pipeline, step by step:
You write a brief: text, plus references if you have them.
Opus writes code. Usually it's one HTML file with a function seek(t) that paints the exact frame for time t.
A headless browser opens the file and calls seek(0), seek(1/60), seek(2/60) and so on, once per frame.
It screenshots every frame to a PNG.
ffmpeg stitches the PNGs into an MP4 and adds the audio.
At 60 fps, a 15-second piece is 900 calls to seek(t). Nothing depends on a clock, so frame 512 looks identical on every run.
 
There are four routes from your brief to that MP4:
 
Left alone, Opus usually picks route A: one file, zero dependencies. If you want route B, say so in the first line, for example "a Remotion composition, 1080x1920, 30 fps, 600 frames".
Writing code instead of pixels sounds like a limitation. It's the opposite:
Every frame is reproducible. Render frame 84 twice and you get the same image twice.
Edits are cheap. You change one number and re-render one second. No re-rolling a video model and hoping.
Opus can check its own work. It reads images well, and a contact sheet of your animation is just an image. That loop is what separates the viral pieces from the "mid" ones (Part 7).
The source is yours. The second video in the same project is always faster, because the renderer, the sound synth and the export pipeline already exist.
 
Part 2. The prompt ladder: from one line to a director's brief
 
 
The rule behind the ladder: the shorter your prompt, the more of the video is Opus's taste instead of yours.
L1 · The one-liner
This was the most copied prompt of launch week:
 
 
Why it works so well:
"showreel for a résumé" sets a genre whose rules Opus already knows: fast cuts, a new technique every shot, the best work first.
"what an incredible motion designer you are" makes the model itself the subject. There's no product to get wrong and no facts to check. Nothing can miss the brief, because there is no brief.
"15-second" means 6 to 8 shots, small enough to finish and polish in one pass.
"go all out" tells it to spend effort: more techniques, more polish passes. It pairs well with a high effort setting.
Why it falls apart the moment you point it at your brand: a one-liner tests the engine, never the idea. Thousands of people ran the same sentence, so the reels started to rhyme with each other: same tricks, same order. And when you swap in your product, the one thing that matters is the one thing the prompt never describes.
Rexan Wong hit exactly this wall. His one-prompt video looked mid, so he took apart how the good ones were really made:
 
If you still want a one-liner, give it a spine. Same size class, far fewer defaults:
 
L2 · The brand reel
Three extra lines turn a showreel into your launch video: your URL, your real assets, and music. Tony Dinh said he'd paid over $1,000 for a similar launch video a year earlier, and made his TypingMind reel with Opus 5.5 in under 30 minutes.
The line that matters most is about assets. If you don't give Opus screenshots, it invents a plausible UI. Plausible is not yours.
 
L3 · The state spec
The most bookmarked prompt of the week wasn't a one-liner. It was a spec. This UI morph is one shape that never cuts: it becomes a button, a loader, a player, a chart, and a cursor drives every change.
 
Why specs work so well: a state list removes interpretation. Every beat has a known start state, a known end state and a known duration. Opus is executing your film, not guessing at it.
Here's my version of the structure. Fill in the brackets:
 
L4 · The director's brief
The most viewed Opus 5.5 music video came from Donald. He talked to his computer for five minutes, then Claude worked for 12 hours.
 
"One prompt" was technically true. But that prompt was roughly 9,500 characters of direction: a reference video, a song, tools and API keys, a workflow with gates, and a review loop. That isn't a prompt. It's hiring a crew. The full template is in Part 12.
How to climb the ladder:
Use L1 to test your setup, nothing more.
Move to L2 the moment your product is in the video.
Use L3 for anything you post as a brand.
Use L4 when the piece runs past a minute or has a story and characters.
 
Part 3. Inside Opus's head: what each line of your prompt changes
This is the most important idea in the whole article. Every line you write takes one decision away from the model. Every line you skip, Opus makes itself, and its decisions drift toward the same few defaults.
 
Try it yourself. Give Opus a vague product prompt like "a cool premium 3D animation of my earbuds" and you'll almost always get dark navy space, a glowing ring, bloom, particles and a spinning product. That's the default look, nearly item for item.
The default look, named so you can ban it
A centered title on a gradient
Everything fading in at once, or fading and sliding up on every element
Purple and blue gradients, glow, bloom, lens flares
Floating particles as decoration
Labels and frame borders in the corners
A turntable spin for any 3D product
Linear moves
A logo slam with a white flash at the end
Paste this under any motion prompt:
 
Why "avoid a generic AI look" doesn't work: it tells the model what not to be without naming anything, so it swaps one default for its nearest neighbor. Name the exact patterns instead. After every first render, look at what it used anyway and add that to the list. The list grows, and the defaults shrink.
The adjective translator
Adjectives are where the defaults live. Here's what to write instead:
 
Every adjective is a blank check. A number is a signed one.
 
Part 4. Setup: two doors in
You can start in the chat app in 30 seconds, or set up a real studio in about 10 minutes. The difference is whether Opus can look at its own frames.
Door 1 · The Claude app, no install
Pick Opus 5.5 in the model menu.
Paste a prompt from this article.
Opus writes the HTML, and you watch it play in the preview.
Ask for fixes in frame numbers: "the title lands 3 frames late, move it to frame 42".
Download the file, open it in Chrome and screen-record it (Cmd+Shift+5 on a Mac, the Snipping Tool's video mode on Windows).
One tip: ask for a frame counter in a corner and a space bar that pauses, so your notes can name exact frames. Remove both before you record.
A screen recording is fine for a first post. It isn't frame-exact and can drop frames, so for anything you care about, use door 2.
Door 2 · Claude Code, the full studio
With a shell, Opus can render, open the frames, see what's wrong, fix the code and render again, without you copying anything around. Install Claude Code with the one-line installer from Anthropic's docs, then set up the studio.
macOS:
 
Windows 11 (PowerShell):
 
Two Windows notes: older PowerShell has no &&, which is why the commands use ;. If PowerShell refuses to run npx, type npx.cmd instead.
Effort: when to turn it up
 
Notice the trade-off: effort and direction substitute for each other. Most viral one-shots ran on xhigh or max because a one-liner hands the model every decision. A directed L3 prompt moves that thinking to you, so medium or high often does the job. Shikhar's 3D browser world, one of the biggest pieces of launch week, was captioned "third iteration with Opus 5.5 medium".
House rules: CLAUDE.md
Claude Code reads CLAUDE.md from your project root on every run. Put the rules there once, and every video you make in this folder follows them without you repeating a word:
 
 
Part 5. The engine: render contract + a renderer you can copy
The render contract is the most important block in this article. Paste it under any motion prompt, and every frame Opus makes can be rendered, checked and fixed:
 
Each line closes one way a render goes wrong:
 
The page: one HTML file
This is the shape Opus writes when you don't name a framework. It's a complete, working 6-second loop: a title springs in and out, then a grid builds on a stagger and clears. Save it as index.html and open it in Chrome.
 
Here's this exact file rendered, as a contact sheet at two frames per second:
 
Three things to notice. The springs need no simulation: spring(t) returns the value at any t directly, so frame 300 renders without computing frames 0 to 299. The random generator is re-seeded inside every frame, so the stagger is identical on every render. And both scenes start and end on an empty canvas, so frame 359 flows straight into frame 0.
The renderer: render.mjs
It opens the page in headless Chrome, freezes it at every frame, and saves a PNG. With --sub 4 it also saves 4 subframes per frame, spread over half a frame, for real motion blur.
 
Then turn the frames into a video:
 
The loop: node render.mjs index.html --secs 6 --fps 60 writes 360 PNGs, and ffmpeg turns them into an MP4. Every frame is exact, however slow your machine is, because each PNG is the page frozen at one precise t.
After this, you rarely type commands yourself. Just tell Claude Code: "Render index.html with render.mjs at 60 fps, open frames 0, 90, 180 and 270, and tell me what you see before you change anything." Frame 84 is just out/frames/00084.png, so "look at frame 84" is an instruction Opus can follow literally.
 
Part 6. The numbers: easing, springs, durations, beat grid
Motion designers think in curves and frames, so give Opus curves and frames. Here's the cheat sheet.
Easing
 
Four rules cover 90% of cases. Enter with ease-out. Exit with ease-in, at about half the entrance's duration. Cross the screen with ease-in-out. Use linear only for rotation, progress bars and the phase of a loop: linear on a move is the fastest way to make a render look like a render.
Springs
Easing curves go from A to B on a fixed path. Springs have mass: they accelerate, overshoot a hair and settle. That's why springs read as expensive.
 
The four curves in that chart, with the numbers that matter:
 
Every library names its spring knobs differently. One number translates between all of them, the damping ratio:
 
Read it like this: 1.0 never bounces. 0.7–0.85 feels premium. 0.4–0.6 is playful. Under 0.3 is a cartoon. For reference, Remotion's default spring (mass 1, damping 10, stiffness 100) works out to 0.5, and react-spring's default (tension 170, friction 26) to about 1.0.
One rule worth stealing: let position and scale bounce, but never opacity or color. An overshooting fade reads as a flicker.
When one value changes target several times, like a cursor or a container's width, don't restart the spring. Add one spring per change. The motion stays continuous, and any frame still renders on its own:
 
Durations, in frames
Say durations in frames, not feelings. At 24 fps one frame is about 42 ms. At 60 fps it's about 17 ms.
 
Stagger: letters 1–2 frames apart, words 60–120 ms, list items 40–80 ms. Start the next element when the previous one is 30–50% done. Fully sequential looks robotic, all at once looks cheap.
Text holds: give on-screen text at least 0.3 s per word plus 0.5 s to find it. A two-word title needs 1.1 s. During a hold, a slow 2% push keeps the frame alive while the words stay readable.
Beat grid
Frames per beat = fps × 60 / BPM.
 
120 BPM is the friendliest tempo for video: whole frames at every common frame rate. At anything else, compute each beat from its index, frame = round(i × 60 / BPM × fps), and never add a rounded frame count again and again. At 128 BPM and 30 fps, adding 14 frames per beat puts beat 32 on frame 448 instead of 450. You're 2 frames off the music, and viewers feel it.
 
The lanes work like this: downbeats (every 4th beat) carry scene changes, beats carry sound effects, and onset peaks measured from the track place the hits exactly (Part 8). Cut on the beat, change the layout on the bar. Changing everything on every beat wears the viewer out.
Animation principles, as numbers
Disney's animators wrote down twelve principles of animation decades ago. Every one of them can be written as frames and sizes, and that's the only form a model follows precisely.
 
Here's what that looks like in practice: a 3D mascot hopping along a timeline, with each principle's label lighting up on the exact frame it happens.
 
Pinning a label to a frame doubles as a test: if a move runs late, the label lights up before the move happens, and you can see it.
 
Part 7. The critique loop: make Opus watch its own frames
Opus can read images, but it can't watch a video. So the trick is to turn your video into images it can read. This one habit separates the pieces that went viral from the ones posted with "it's a bit mid".
The loop is simple: render, look, write notes with frame numbers, fix, re-render. Two to four rounds is normal. The first render is a draft, not a result.
What to show it
 
 
The critique prompt
This is the prompt that makes Opus grade its own work instead of defending it:
 
What an 8 out of 10 looks like, so you both grade against the same thing:
 
Follow-ups that work
Each one points at frames, not feelings. Use one or two per round. Pasting all of them at once turns a fix into a rewrite.
 
The receipts
When creators are honest about it, the numbers look like this:
 
Iteration isn't a failure of the method. It is the method.
 
Part 8. Sound: Opus can't hear, so it measures
Opus can't listen to audio. Everything it does with sound is numbers: timestamps, frequencies, loudness. That turns out to be an advantage. It never "feels" sync. It measures it.
Two rules come before any code:
The picture must work in silence. X autoplays video muted, so most people see your piece before they hear it.
A sound lands on its picture frame or one frame after, never before. In real life light arrives before sound, so a slightly late sound feels natural. An early one feels wrong immediately.
Path A · You bring a track: measure it first
Save this as beats.py. It turns your song into a list of times the animation can cut on:
 
Then tell Opus: "Read beats.json. Put scene changes on downbeats, state changes on beats, and every visual hit on the nearest onset." Check that the first downbeat really is the start of a bar. If it isn't, tell it which beat is, and it'll shift the grid.
Path B · No track: synthesize it in code
No samples, no downloads, no licenses. Every effect is a few lines of math, and the same cue list produces the same file every time:
 
Ask Opus to write cues.json from the same timeline as the picture, so every sound already knows its frame. Want a score too? Ask for "an original 120 BPM track synthesized in code: kick on every beat, a bass line, a pad, no samples". It's the same idea with longer notes.
Mix, level, mux
 
 
The low-end row is the one people miss. A synthesized mix can put most of its energy under 60 Hz, where phone speakers play nothing. On a laptop it sounds full. On a phone it's nearly silent. Ask Opus to measure the energy in the 150 Hz–6 kHz band before you ship.
Then let it check the sync the only way it can, by measuring: "Decode out/final.mp4, find the peak of every hit, and report its offset from its frame in milliseconds."
 
Part 9. Seamless loops and export for X
The last mile is the part tutorials skip and viewers notice first.
Loops that never show the seam
A loop is seamless when frame N-1 flows into frame 0 as smoothly as any other two frames. Five rules get you there:
Render frames 0 to N-1, never N. Frame N is frame 0 again, and showing it twice is the hiccup.
Drive everything periodic from one phase, phase = t / DUR, going from 0 to 1 over the loop.
Use whole-number cycles. A square that turns exactly 90° per loop lands on itself. A wave that completes exactly 3 cycles ends where it started.
Make organic noise loop by walking a circle through 2D noise, so it ends where it began.
Make frame 0 a finished composition. It's what people see while the video loads.
 
Infinite-staircase loops like this one of mine are the same idea in 3D. Move the camera exactly one step per loop, and the last frame becomes the first frame, shifted by one step:
 
Check every seam the same way. Play the loop three times back to back and watch the joins:
 
And check that the render is deterministic. Render twice and compare the frames. If anything differs, something in the code reads a clock or an unseeded random:
 
Pick the canvas first
Changing the canvas later means re-directing every shot, so put it in the first line of the prompt.
 
Export commands
 
The GIF timing trap: GIFs store each frame's delay in hundredths of a second. 25 fps (4/100 s) and 50 fps (2/100 s) divide exactly. 24, 30 and 60 fps don't, so the delays get rounded and the loop drifts off your beat grid. For GIFs, render at 25 or 50 fps.
X's limits, per its media docs at the time of writing (they change, so double-check edge cases):
 
If a GIF comes out over 15 MB, lower the fps to 25, scale it down, or add max_colors=128 to palettegen.
 
Part 10. Pick your engine
Opus can write for every engine below. Name the one you want in the first line of the prompt, or it'll choose for you, and it usually chooses plain HTML.
 
My rule of thumb: one idea under 15 seconds → plain HTML. Anything 3D → Three.js. A series, a template or a data-driven video → Remotion. You think in web pages and GSAP → HyperFrames. Motion that lives inside your app → Motion or GSAP.
Then put the engine in the OUTPUT line with its numbers. "A Remotion composition, 1920 × 1080, 30 fps, 450 frames" leaves Opus nothing to guess.
Starting a framework project
 
Both projects publish agent skills for Claude Code. Install them from their docs, and Opus will follow each framework's own conventions instead of improvising.
Three.js, the render-safe way
Pin the version with an import map, and drive the scene from t, never from a clock:
 
Two 3D notes. Parameter names change between Three.js releases, which is exactly why you pin the version and name it in the prompt. And headless Chrome renders WebGL in software by default: slow but exact. For long 3D pieces, ask Opus to set up GPU rendering for your machine.
 
Part 11. When it breaks: symptom → cause → fix
The same failures come back in every project. Each row has the prompt that fixes it.
 
 
Part 12. The director's brief: the template behind the 12-hour runs
The overnight pieces didn't come from better luck. They came from briefs that hire a crew instead of describing a video. Donald's ran about 9,500 characters. @pradeepXkapoor's robot film used about 19,000. Read either one and you find the same skeleton.
Here's that skeleton as a template. Fill the brackets, delete what you don't need:
 
One move in Donald's brief is worth stealing outright: generate, then trace. A video model renders base shots with characters and real physics, then Opus redraws the whole thing in code on top. The video model gives motion that's hard to hand-code. The code layer gives a consistent look you own. That's route C from Part 1.
You don't have to type 9,500 characters. Donald didn't. Talk through the headings out loud with voice-to-text, then paste the transcript, and Opus will structure it. The headings are what turn a five-minute ramble into a twelve-hour production.
FAQ
Can Opus 5.5 make a video file by itself? No. It writes code that draws the frames. A browser renders them, and ffmpeg encodes the MP4. In Claude Code, Opus runs that whole pipeline itself.
Do I need After Effects? No. A browser and the Claude app are enough to start. Claude Code, ffmpeg and Playwright give you frame-exact renders.
Is "one prompt" real? Sometimes, at L1. Most of the pieces that went viral were L3 or L4 briefs, or had follow-ups. Two to four review rounds is normal.
Why does my one-prompt video look mid? Every line you leave out, Opus fills with a default. Add a look, a reference, a ban list and a QA line (Part 3).
Which effort setting should I use? Medium for fixes, high for new directed pieces, xhigh or max for vague prompts and flagship launches (Part 4).
How long does it take? From about 15 minutes for a one-liner to 12 hours for an overnight director's brief (Part 2).
Can it use my brand? Yes. Give it the URL and tell it to screenshot the real UI. Never let it redraw the UI from memory.
Can it copy the style of a video I like? It can take the grammar: pacing, palette, type, transitions. Ask it to extract frames, write a style guide and wait for your OK. Leave the content, characters and logos behind.
Can it do sound? Yes. It either synthesizes everything in code or measures the track you give it. It can't hear, so it measures (Part 8).
Can it do 3D and characters? Yes. Three.js for 3D, a character bible plus the principles table for characters, and route C for physics that's hard to hand-code.
What does it cost? In the chat app, it runs on your plan. Through the API it depends on length and effort. As one data point, Vox reported about $90 at API prices for a 5.5-hour overnight run.
Glossary
 
One last thing
Everything in this article comes down to one idea: Opus makes what you decide, and decides what you don't. So decide more. Name the numbers, ban the defaults, and let it look at its own frames.
Bookmark this. Next time you start a piece, send this article to Opus 5.5 as context before your first prompt. Then go make something it would never have made by default. 
@0xkerazcity <3

---

## Appendix: code / prompt blocks (article.entities.code, verbatim, in order)

### block 1

| View | What it reveals | How |
|---|---|---|
| **Contact sheet** | The whole piece as a storyboard: pacing, variety, dead stretches | ffmpeg, below |
| **Strip** | 12 consecutive frames around a fast move: pops, overlaps, late peaks | ffmpeg, below |
| **Phone test** | How it reads at 360 px wide, the size most people see it | ffmpeg, below |
| **Single frame** | One precise detail | `out/frames/00084.png` |
| **Motion trail** | The spacing of a move. Even spacing is robotic, spacing that tightens near the keys means the easing works | Ask for a `?debug=1` mode |
| **Speed graph** | Position per frame as a chart. Straight lines are linear motion, sharp corners are dead starts | Ask it to log and plot |

### block 2

| Name | cubic-bezier | Use it for |
|---|---|---|
| ease-out-expo | 0.16, 1, 0.3, 1 | Text and logo reveals |
| ease-out-quint | 0.22, 1, 0.36, 1 | Premium entrances |
| ease-out-cubic | 0.33, 1, 0.68, 1 | UI elements entering |
| ease-in-out-quart | 0.76, 0, 0.24, 1 | Moves across the screen, camera pushes |
| ease-in-out-sine | 0.37, 0, 0.63, 1 | Ambient drift, calm moves |
| ease-in-expo | 0.7, 0, 0.84, 0 | Fast exits |
| ease-out-back | 0.34, 1.56, 0.64, 1 | A pop with a visible overshoot |

### block 3

```htmlbars
<script type="importmap">
{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js" } }
</script>
<script type="module">
import * as THREE from 'three';

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(1080, 1080);
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100);
// ... build the scene once here ...

window.seek = (t) => {
  // set every position, rotation and light from t, then draw
  camera.position.set(Math.sin(t * 0.5) * 6, 2, Math.cos(t * 0.5) * 6);
  camera.lookAt(0, 0, 0);
  renderer.render(scene, camera);
};
</script>
```

### block 4

```plaintext
Make a 15-second motion graphics showreel, 1080x1080, 60 fps, one HTML file.
Warm off-white #F4F1EA, near-black #141413, one accent #D97757.
A new technique every 2 seconds, cuts on a 120 BPM grid.
Banned: gradients, glow, particles, text in the corners, everything fading in.
Show me one still per shot before the full render. Go all out.
```

### block 5

```bash
# Remotion: video as React components
npx create-video@latest my-video      # pick a template
cd my-video && npm i
npm run dev                           # Remotion Studio in your browser
npx remotion render <CompositionId> out/video.mp4

# HyperFrames: HTML + GSAP in, MP4 out (needs Node 22+ and ffmpeg)
npx hyperframes init my-video
cd my-video
npx hyperframes preview
npx hyperframes render
```

### block 6

| Level | Prompt size | Run time | You decide | Opus decides | Use it for |
|---|---|---|---|---|---|
| **L1 · One-liner** | ~150 characters | 15–50 min | Genre and length | Everything else | Testing your setup, a fun post |
| **L2 · Brand reel** | ~350 characters | 30–45 min | Product, real assets, music | Look, story beats, motion | A quick launch video |
| **L3 · State spec** | 1.5k–3k characters | ~1–2 h with fixes | Every state, the beat grid, build rules, bans | How each state is executed | Product films, UI loops |
| **L4 · Director brief** | 9.5k–19k characters | 6–12 h autonomous | Story, characters, tools, workflow gates, review | The craft inside each shot | Music videos, short films |

### block 7

```plaintext
BANNED: centered title on a gradient; purple or blue gradients; glow, bloom, lens flares;
decorative particles; everything fading in at once; fade-and-slide-up on every element;
text or frame borders in the corners; turntable spins; linear moves; white flash transitions.
```

### block 8

```powershell
winget install OpenJS.NodeJS.LTS
winget install Gyan.FFmpeg
winget install Python.Python.3.12
# open a NEW terminal so PATH picks up the installs
mkdir motion-studio; cd motion-studio
npm init -y
npm i -D playwright
npx playwright install chromium
py -m pip install numpy librosa soundfile
claude            # then /model and pick Opus 5.5
```

### block 9

```bash
# MP4 for an X post: H.264 High, yuv420p, starts playing immediately
ffmpeg -y -i out/final.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -movflags +faststart out/x.mp4

# GIF for an X Article: one palette for the whole clip, loops forever
ffmpeg -y -i out/silent.mp4 -vf "fps=25,scale=1080:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" -loop 0 out/x.gif
```

### block 10

| BPM | @24 fps | @30 fps | @60 fps |
|---|---|---|---|
| 90 | 16 | 20 | 40 |
| 100 | 14.4 | 18 | 36 |
| **120** | **12** | **15** | **30** |
| 128 | 11.25 | 14.06 | 28.13 |
| 140 | 10.29 | 12.86 | 25.71 |

### block 11

```htmlbars
<goal>
A 16-second product loop for [PRODUCT] that makes [AUDIENCE] understand [ONE IDEA].
</goal>

<inputs>
Before writing code, ask me for: the 8-12 UI states that tell the story, the real data
shown in each one, brand colors (hex) and fonts, one accent, and a track near 120 BPM if I have one.
</inputs>

<direction>
One container that never cuts. Each state is the same element changing size, radius and fill
while its content swaps behind a 4-frame blur. A cursor causes every change with a real click,
drag or keystroke. Warm neutral canvas. Springs at damping ratio 0.8 for UI, 1.0 for text.
</direction>

<states>
120 BPM at 30 fps = 15 frames per beat. 8 bars = 32 beats = 480 frames.
Bar 1: logo -> pill button            Bar 2: button -> email field (typed)
Bar 3: field -> loader                Bar 4: loader -> success check
Bar 5: check -> dashboard card        Bar 6: card -> chart draws itself
Bar 7: chart -> command palette       Bar 8: palette -> toast -> logo (frame 479 flows into frame 0)
</states>

<build>
1. One HTML file, one <canvas>, window.seek(t). No CSS transitions, no timers,
   no state carried between frames.
2. Closed-form springs only. A value with several targets = the sum of one spring per change.
3. Text inside a morphing container enters 4 frames after the morph starts
   and leaves 4 frames before the next one.
4. State changes land on beats. Bigger changes land on downbeats (every 4th beat).
</build>

<bans>
Gradients on UI, glow, particles, bouncy easing on text, anything static for more than one beat.
</bans>

<qa>
Show me the state list on the beat grid before any code. Then render one still per bar
as a contact sheet, score it, fix the 3 worst problems, and only then do the full render.
</qa>
```

### block 12

```plaintext
make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out.
```

### block 13

```bash
brew install node ffmpeg python
mkdir motion-studio && cd motion-studio
npm init -y
npm i -D playwright
npx playwright install chromium
python3 -m venv .venv && source .venv/bin/activate
pip install numpy librosa soundfile
claude            # then /model and pick Opus 5.5
```

### block 14

| Target | Value | Why |
|---|---|---|
| Loudness | -14 LUFS integrated | A common target for web and social video |
| True peak | -1 dBTP or lower | Headroom: AAC encoding can push peaks up |
| Hits over the music bed | 3–6 dB | Audible on a phone without being harsh |
| Low end | Keep the important notes above ~150 Hz, or give them harmonics | Phone speakers play almost nothing down there |
| Sample rate | 48 kHz | The video standard |

### block 15

| Piece | What it really took |
|---|---|
| Miles's launch video | 3 prompts |
| Vox's black hole lab | 1 prompt + 3 overnight polish rounds, 5 h 28 min, about $90 at API prices |
| A watercolor short by @mablesjoseph | 163 model calls, nearly 7 hours |
| Donald's music video | A 5-minute spoken brief + 12 hours of autonomous work |

### block 16

```plaintext
damping ratio = damping / (2 × √(stiffness × mass))
```

### block 17

| Ratio | Size | Best for |
|---|---|---|
| 1:1 | 1080 × 1080 | Loops in the feed. Safest crop everywhere |
| 4:5 | 1080 × 1350 | Taking the most vertical space in a mobile feed |
| 16:9 | 1920 × 1080 | Desktop, articles, YouTube |
| 9:16 | 1080 × 1920 | Full-screen mobile, Reels and TikTok cross-posts |

### block 18

```plaintext
GOAL: a 20-second launch film for [PRODUCT] ([URL]) that makes [AUDIENCE] want to try it.

ASSETS: open the site with Playwright, screenshot the real UI, grab the real logo,
colors and fonts. Save everything to ./assets and list it before you animate.
Never redraw the product UI from memory. Crop and animate the real screenshots.

STORY (one beat each, 2-4 s):
1. Hook: the problem in 5 words or fewer, huge kinetic type.
2. The product appears and assembles itself piece by piece.
3. Three features, each one a real cursor action in the UI.
4. One number that proves it works: [METRIC].
5. Logo lockup + [CTA].

LOOK: brand colors only, one accent, [FONT]. Banned: gradients, glow, particles,
everything fading in, text in the corners.

SOUND: original 120 BPM track synthesized in code. Clicks and whooshes on the beats.

FORMAT: 1080x1920 first, then 1080x1080 and 1920x1080 from the same timeline.

QA: show me a contact sheet (one frame per beat) before the full render.
```

### block 19

```plaintext
# Contact sheet: 2 frames per second, 6 across (15 s = 30 frames = 6x5; for a 6 s loop use tile=4x3)
ffmpeg -y -i out/silent.mp4 -vf "fps=2,scale=320:-1,tile=6x5" -frames:v 1 out/contact.png

# Strip: 12 consecutive frames starting at 2.9 s
ffmpeg -y -ss 2.9 -i out/silent.mp4 -vf "scale=240:-1,tile=12x1" -frames:v 1 out/strip.png

# Phone test: one frame per second at 360 px wide
ffmpeg -y -i out/silent.mp4 -vf "fps=1,scale=360:-1,tile=6x1" -frames:v 1 out/phone.png
```

### block 20

| Effort | Use it for | Why |
|---|---|---|
| **medium** (default) | Follow-up fixes, re-renders, small edits | The decisions are already made. Opus is just executing |
| **high** | New pieces from an L2 or L3 prompt | Room to plan the shots and the code |
| **xhigh** | One-liners you want to look great, new pieces with little direction | A vague prompt hands Opus the creative decisions, and those take thinking |
| **max** | A flagship launch piece where the first 3 seconds carry everything | The most planning and self-review. Slowest and most expensive |

### block 21

| Route | What Opus writes | Best for | Watch out for |
|---|---|---|---|
| **A · Code-drawn** | Canvas 2D, SVG, WebGL or p5 in one HTML file, rendered by headless Chrome | Loops under 15 s, kinetic type, abstract motion, 3D with Three.js | One file gets messy past ~1 minute. You own the render script |
| **B · Framework** | Remotion (React components) or HyperFrames (HTML + GSAP), rendered by their CLI | Series, templates, data-driven videos, anything over 30 s | Needs an install. Name it explicitly, or Opus picks route A |
| **C · Mixed pipeline** | Calls to image or video models through their APIs, then compositing and redrawing on top in code | Characters, physics, realistic motion that's hard to hand-code | Needs API keys and a budget. Consistency lives in the code layer |
| **D · Footage edit** | Cuts, captions, B-roll and picture-in-picture over your own clips | Talking heads, product demos with real recordings | Opus sees frames but can't hear speech. Give it a transcript with timestamps |

### block 22

| Term | Meaning |
|---|---|
| `seek(t)` | The function that draws the exact frame for time t. The heart of every render |
| Render contract | The rules that keep every frame reproducible (Part 5) |
| Frame N-1 | The last frame of a loop. It must flow into frame 0 |
| Contact sheet | Many frames tiled on one image, read like a storyboard |
| Strip | Consecutive frames in a row, used to catch pops and overlaps |
| Damping ratio | One number for spring bounce. 1.0 = no bounce, 0.5 = playful |
| Stagger | The delay between elements that move one after another |
| Beat grid | Frame numbers for every beat: fps × 60 / BPM frames per beat |
| Downbeat | The first beat of a bar, every 4th beat in 4/4. Big moments go here |
| Onset | The measured start of a sound in a track. Hits go here |
| LUFS | Perceived loudness. -14 LUFS is a common target for web video |
| dBTP | True peak level. Keep it at -1 or lower |
| CRF | x264 quality setting. Lower is better: 16–18 looks visually lossless |
| yuv420p | The pixel format every phone and browser can play |
| faststart | Puts the MP4 index at the front, so playback starts at once |
| Subframes | Several renders inside one frame, blended into real motion blur |
| Routes A–D | Code-drawn, framework, mixed pipeline, footage edit (Part 1) |
| L1–L4 | One-liner, brand reel, state spec, director's brief (Part 2) |

### block 23

```typescript
ffmpeg -y -stream_loop 2 -i out/final.mp4 -c copy out/loop_check.mp4
```

### block 24

| Score | An 8/10 means |
|---|---|
| Hook | Something moves within the first 10 frames, and frame 0 is already a finished composition |
| Readability | Every word is legible on the phone sheet and held long enough to read twice |
| Motion | No linear moves on position, every spring settles, no pops in the strip |
| Variety | Something new every 2–4 s, and no technique repeats back to back |
| Composition | One clear hero per frame, nothing touching the edges by accident |
| Brand | Real UI, real logo, exact hex colors |
| Sound sync | Every hit lands on its frame or one frame after, never before |

### block 25

```latex
# Music + effects -> one mix at -14 LUFS -> under the picture (Windows: put it on one line)
ffmpeg -y -i out/silent.mp4 -i audio/track.wav -i out/sfx.wav \
  -filter_complex "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest out/final.mp4
```

### block 26

| Engine | What it is | Pick it when | License, in short |
|---|---|---|---|
| **Plain HTML + Canvas / SVG** | No install. Opus's default, route A | One idea under ~15 s: type, shapes, UI | Free |
| **Three.js** | 3D scenes, lights, materials and shaders on WebGL | Anything 3D: products, mascots, worlds | MIT |
| **p5.js** | A creative-coding sketchbook | Generative art, hand-drawn and paper looks | LGPL |
| **GSAP** | The web's timeline library | Precise sequencing inside web pages, text splitting, SVG morphs | Free to use; read its license terms |
| **Remotion** | Video as React components, with its own renderer | Series, templates, data-driven videos, long films | Free for individuals and small companies; larger companies need a company license |
| **HyperFrames** | HTML + GSAP timelines in, MP4 out (open source, from HeyGen) | You think in web pages and want a CLI that renders | Open source |
| **Motion** (formerly Framer Motion) | Animation for React apps | Motion inside a live product, not a video | MIT, no video renderer |

### block 27

```plaintext
ROLE
You are the director, animator, sound designer and render engineer for a [DURATION] film
made entirely in code. Treat this as a multi-session production. Don't rush to a final render.

THE FILM IN ONE LINE
[Logline + what the viewer should feel at the end.]

REFERENCES
- ./refs/: [video / frames / image library]. Take the grammar (pacing, palette, type,
  transitions), never the content, characters or logos.
- ./audio/track.wav: use it unchanged. Run beats.py first and cut on beats.json.

TOOLS AND BUDGET
- Engine: [plain HTML + Canvas | Three.js 0.160.0 | Remotion | HyperFrames].
- Skills to load: [list]. API keys are in .env: [ELEVENLABS_API_KEY, ...]. Never print them.
- Budget for paid APIs: [$X]. Spend it only where code can't do the job.

CHARACTER BIBLE (if there is a character)
- Proportions in units, palette in hex, 3-5 expressions, how it moves.
- Identity lock: what can never change, whatever the style of the shot.

LOOK
- Palette (hex), type (family, weight, tracking), texture, camera language.
- BANNED: [your list + the defaults from Part 3].

BEAT SHEET
0:00-0:02  Hook: [the single most striking image]
0:02-0:10  [Act 1]
...        A new visual payoff every 3-5 seconds
[END]      The last frame sets up the first (if it loops)

TEXT ON SCREEN
When captions or lyrics go huge, and when they sit small. Composition leaves room for them.
Every line is held at least 0.3 s per word + 0.5 s.

WORKFLOW GATES (never skip a gate)
1. Write docs/style_guide.md and docs/shotlist.md (every shot: frames, camera, text, sound).
   Show me the shot list. If I don't answer within 10 minutes, continue.
2. Stills for every shot -> contact sheet -> critique.
3. Animatic at 960x540 with placeholder sound. Fix the pacing before any polish.
4. Full animation -> polish pass -> sound pass -> final render.
5. For long films, write docs/ANIMATION_GUIDE.md first, then split chapters across
   subagents, so every chapter is coded in the same style.

CRITIQUE LOOP (every shot, at least 3 rounds)
Render 3-5 stills per shot. Score 1-10: hook, readability at 360 px, motion,
composition, depth, sound sync, polish. Log the scores and the 3 biggest problems
in docs/review_log.md. Fix, re-render, repeat until every score is 8+.

DELIVERABLES
out/final.mp4 · out/loop_check.mp4 · out/poster.png · out/contact.png ·
docs/review_log.md · README.md
```

### block 28

```typescript
const phase = (t % DUR) / DUR;                      // 0 -> 1 over the loop
const angle = phase * Math.PI / 2;                  // exactly 90° per loop
const bob = Math.sin(phase * 2 * Math.PI * 3);      // exactly 3 cycles per loop

// Looping noise: walk a circle through any seeded 2D noise function
const a = phase * 2 * Math.PI;
const wobble = noise2D(Math.cos(a) * 0.8, Math.sin(a) * 0.8);
```

### block 29

```bash
# Plain render (no --sub)
ffmpeg -y -framerate 60 -i out/frames/%05d.png -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart out/silent.mp4

# With --sub 4: average each group of 4 subframes into one motion-blurred frame
ffmpeg -y -framerate 240 -i out/frames/%05d.png -vf "tmix=frames=4,select='eq(mod(n\,4)\,3)',setpts=N/(60*TB)" -r 60 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart out/silent.mp4
```

### block 30

```plaintext
Render stills at frames 0, 30, 60, 90 and 120. Describe each in one sentence as a first-time
viewer would. Does the story read without sound?

Make a strip of frames 80-91. Does anything pop, jump or overlap? Fix it at the frame where it starts.

Add a ?debug=1 mode that draws the hero's last 10 positions as fading dots. Render frames 40-70
with it. The spacing should tighten near the keys.

Log the hero's x, y and scale per frame to motion.csv and plot it as a PNG.
Mark every linear segment and every sharp corner.

Review this like a senior motion designer: 10 notes ordered by impact,
each with a frame number and the fix.

It's too busy. Remove 30% of the motion and keep only the moves that guide the eye.

The ending is abrupt. Add a one-beat hold with a 2% push, then settle on a spring at damping ratio 0.8.
```

### block 31

| Preset | Stiffness / damping | Damping ratio | Overshoot | Settles within 2% | Use it for |
|---|---|---|---|---|---|
| **Snappy** | 320 / 30 | 0.84 | under 1% | ~0.23 s | Buttons, toggles, UI |
| **Default** | 170 / 26 | ~1.0 | none | ~0.45 s | Cards, containers, camera |
| **Heavy** | 90 / 20 | 1.05 | none | ~0.68 s | Big type, 3D objects, logo lockups |
| **Playful** | 220 / 14 | 0.47 | ~19% | ~0.56 s | Mascots, stickers, characters |

### block 32

| Move | Duration | @24 fps | @30 fps | @60 fps |
|---|---|---|---|---|
| UI feedback (press, hover) | 100–150 ms | 2–4 | 3–5 | 6–9 |
| UI move, toggle | 200–300 ms | 5–7 | 6–9 | 12–18 |
| Card or panel entrance | 400–500 ms | 10–12 | 12–15 | 24–30 |
| Hero reveal | 600–900 ms | 14–22 | 18–27 | 36–54 |
| Exit (about half its entrance) | 200–400 ms | 5–10 | 6–12 | 12–24 |
| Camera move | 1–2 s | 24–48 | 30–60 | 60–120 |

### block 33

```plaintext
# Motion studio: house rules

## Render contract
- Every piece is a pure function of time: window.seek(t) paints the frame at t seconds.
- No CSS transitions, no setTimeout/setInterval, no Date.now, no unseeded Math.random.
- Seeded randomness only (mulberry32). Same input, same frame, every run.
- Loops render frames 0..N-1. Frame N-1 must flow into frame 0.
- Render with: node render.mjs <file> --secs S --fps F --w W --h H

## Look
- Banned: centered title on a gradient, purple/blue gradients, glow, bloom, lens flares,
  decorative particles, everything fading in at once, text in the corners, turntable spins.
- One display face, one UI face, one accent color unless the brief says otherwise.
- Something new on screen every 2-4 seconds. One hero move per shot.
- All easing and spring values live in one MOTION object at the top of the file.

## Sound
- Synthesize score and SFX in code unless a track is supplied.
- If a track is supplied, run beats.py first and cut on beats.json.
- Loudness -14 LUFS, true peak under -1 dBTP.
- A sound lands on its picture frame or 1 frame after it, never before.

## Before you show me anything
1. Render one still per shot and a contact sheet. Look at them.
2. Score 1-10: hook in the first 2 s, readability at phone size, motion quality,
   variety, composition, brand accuracy, sound sync.
3. Fix the 3 worst problems. Repeat until every score is 8+.
4. Then do the full render, and report the scores with the file.
```

### block 34

```bash
node render.mjs index.html --secs 6 --fps 60 && rm -rf out/frames_a && cp -r out/frames out/frames_a
node render.mjs index.html --secs 6 --fps 60 && diff -r out/frames out/frames_a && echo "deterministic"
```

### block 35

```plaintext
Open out/contact.png, out/strip.png and out/phone.png.
Look at them as a harsh motion director, not as the author.

Score 1-10: hook (first 2 s) · readability at 360 px · motion quality · variety ·
composition · brand accuracy · sound sync.

List the 3 biggest problems with frame numbers. Check specifically for:
- text overlapping during a swap
- anything moving linearly
- two hero moves at the same time
- a beat where nothing happens
- text that's unreadable at phone size
- anything from the BANNED list
- a jump at the loop seam (compare frame N-1 with frame 0)

Fix those 3, re-render, and show me the new contact sheet and scores.
Repeat until every score is 8+.
```

### block 36

```typescript
// render.mjs
// usage: node render.mjs index.html --secs 6 --fps 60 --w 1080 --h 1080 [--sub 4]
import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
import { mkdirSync, rmSync } from 'node:fs';

const args = process.argv.slice(2);
const file = args.find((a, i) => !a.startsWith('--') && !(args[i - 1] || '').startsWith('--')) ?? 'index.html';
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? Number(args[i + 1]) : d; };
const SECS = opt('secs', 6), FPS = opt('fps', 60), W = opt('w', 1080), H = opt('h', 1080), SUB = opt('sub', 1);
const N = Math.round(SECS * FPS);                     // frames 0..N-1, never N

rmSync('out/frames', { recursive: true, force: true });
mkdirSync('out/frames', { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H } });
await page.goto(pathToFileURL(file).href + '?render=1', { waitUntil: 'networkidle' });
await page.evaluate(async () => { await document.fonts.ready; });

let n = 0;
for (let i = 0; i < N; i++) {
  for (let j = 0; j < SUB; j++) {
    const t = (i + (j / SUB) * 0.5) / FPS;            // subframes over half a frame = 180° shutter
    await page.evaluate(async (t) => {
      if (window.seek) await window.seek(t);
      for (const a of document.getAnimations()) { a.pause(); a.currentTime = t * 1000; }
      await new Promise((r) => requestAnimationFrame(r));
    }, t);
    await page.screenshot({ path: `out/frames/${String(n++).padStart(5, '0')}.png` });
  }
  if (i % FPS === 0) console.log(`rendered ${i / FPS}s of ${SECS}s`);
}
await browser.close();
console.log(`done: ${n} images in out/frames`);
```

### block 37

| Symptom | Why it happens | Paste this |
|---|---|---|
| Centered title on a gradient, everything fading in | No look or layout was specified, so Opus used its defaults | "Ban: centered title on a gradient, everything fading in. Use a 12-column grid, left-aligned type, and stagger every entrance by 60 ms." |
| Moves look robotic | Linear easing on position | "Replace every linear move with springs: damping ratio 0.8 for UI, 1.0 for text. Linear only for rotation and loop phase." |
| Everything happens at once | No hierarchy between moves | "One hero move per shot. Secondary moves travel 60% as far and start 150 ms later. Ambient motion under 5% of the hero's travel." |
| Shapes shimmer or jitter between frames | Unseeded `Math.random` called per frame | "Use a seeded generator re-seeded inside every frame. No Math.random anywhere." |
| Two renders of the same frame differ | A clock, a timer or a CSS transition | "Apply the render contract: pure function of t, no Date.now, timers or CSS transitions in render mode." |
| A hiccup at the loop seam | Frame N was rendered, or a cycle isn't whole | "Render frames 0..N-1 only. Make every periodic motion complete a whole number of cycles. Compare frame N-1 with frame 0." |
| Text is blurry when it scales | Text drawn small and scaled up, or `will-change` on scaled layers | "Draw text at its largest size and scale down, never up. Remove will-change from anything the camera scales." |
| Wrong font in the first frames | Capture started before the fonts loaded | "Wait for document.fonts.ready before the first frame." |
| Text overlaps during swaps | Old and new content swap on the same frame as the morph | "New content enters 4 frames after the morph starts. Old content leaves 4 frames before it." |
| A dead stretch in the middle | Nothing new for 2+ seconds | "Something new must happen on every beat. Show me the beats where nothing changes, and fill them." |
| The product UI looks invented | Opus redrew it from memory | "Screenshot the real UI with Playwright, save it to ./assets, and animate crops of the real screenshots." |
| 3D looks like plastic or neon | Default bloom and glow, unnamed materials | "No bloom, no glow. Materials: [name] roughness [x], clearcoat [y]. Key, fill and rim lights with exact colors and strengths." |
| Sound feels early or late | Hits placed by guess | "Run beats.py. Place every visual hit on its onset. Each sound peaks on its frame or 1 frame after, never before." |
| Great on a laptop, silent on a phone | The mix lives under 60–150 Hz | "Measure the energy in the 150 Hz–6 kHz band. Move the bass up an octave or add harmonics until the phone band carries the mix." |
| The GIF drifts off the beat | 24/30/60 fps delays get rounded in GIFs | "Export the GIF at 25 fps." |
| The render is very slow | Huge canvas, 3D in software, too many subframes | "Preview renders at 540p with --sub 1. Final render only at full size." |
| It still looks like AI | Defaults you haven't banned yet | "List every default you used in this render by name. Ban each one and render again." |

### block 38

```python
# sfx.py   usage: python sfx.py cues.json out/sfx.wav
# cues.json: [{"t": 0.5, "type": "click"}, {"t": 1.0, "type": "thump"}, ...]
import sys, json
import numpy as np, soundfile as sf

SR = 48000
cues = json.load(open(sys.argv[1]))
out = np.zeros(int((max(c["t"] for c in cues) + 1.5) * SR))
rng = np.random.default_rng(42)                     # seeded: same file every run

def tone(dur, f0, f1, decay, amp):                  # a pitch sweep with an exponential decay
    t = np.arange(int(dur * SR)) / SR
    phase = 2 * np.pi * np.cumsum(np.linspace(f0, f1, t.size)) / SR
    return amp * np.sin(phase) * np.exp(-t * decay)

def noise(dur, amp):                                # white noise that swells in and out
    t = np.arange(int(dur * SR)) / SR
    return amp * rng.uniform(-1, 1, t.size) * np.sin(np.pi * t / dur)

VOICES = {
    "click":  lambda: tone(0.04, 2200, 1800, 120, 0.35),
    "pop":    lambda: tone(0.12, 500, 1400, 35, 0.40),
    "thump":  lambda: tone(0.45, 110, 45, 9, 0.90),
    "whoosh": lambda: noise(0.35, 0.18),
}

for c in cues:
    s = VOICES[c["type"]]()
    i = int(round(c["t"] * SR))
    out[i:i + s.size] += s[: max(0, out.size - i)]

out /= max(1.0, np.abs(out).max() / 0.89)          # keep peaks under about -1 dBFS
sf.write(sys.argv[2], np.stack([out, out], axis=1), SR)
```

### block 39

| Principle | What it does | Write it in the prompt as |
|---|---|---|
| Anticipation | A small move the opposite way before the main move | 6–12 frames, 10–25% of the main move's travel, opposite direction |
| Squash and stretch | Shows speed and weight | Keep the volume: scaleX × scaleY ≈ 1. Stretch 0.85 × 1.18 at takeoff, squash 1.25 × 0.8 on landing |
| Follow-through | Loose parts keep moving after the body stops | A second, looser spring on those parts, damping ratio 0.3–0.5 |
| Overlapping action | Parts start at different times | Limbs, labels and shadows lag the body by 2–6 frames |
| Arcs | Natural paths curve | Jumps on a parabola, travel along a curve, never a straight diagonal |
| Slow in, slow out | Speeds up and settles softly | Ease-out entrances and springs, never linear on position |
| Timing | Frame count sets weight | Light objects 6–10 frames per move, heavy ones 18–30 |
| Exaggeration | Survives phone-size viewing | Push key poses 10–30% further than feels right |
| Staging | The eye knows where to look | One hero per shot. Everything else travels 60% as far and starts 100–200 ms later |
| Secondary action | Life during holds | Ambient motion under 5% of the hero's travel, on a slow sine |

### block 40

| Instead of… | Write this |
|---|---|
| "premium" | Entrances on ease-out-quint, 600–800 ms. Springs at damping ratio 0.8, no overshoot on text. One accent color. Margins of at least 8% of the frame |
| "snappy" | UI moves of 150–250 ms. Springs at stiffness 320, damping 30. Stagger of 30 ms between items |
| "playful" | Springs at damping ratio 0.45–0.55 (15–20% overshoot) on position and scale only. Squash and stretch at 1.15 × 0.87 |
| "cinematic" | 24 fps, a 30–35° lens, a camera that never parks (a slow 2% push during holds), motion blur from 4 subframes |
| "clean" | Two colors plus one accent. One move at a time. A 12-column grid. No shadows except contact shadows |
| "energetic" | 128 BPM, a cut on every beat, scale hits of 1.0 → 1.08 → 1.0 over 6 frames, a layout change every bar |
| "calm" | 90 BPM, holds of at least 1.5 s, ease-in-out-sine, no overshoot, parallax at 1.0 / 0.5 / 0.2 |
| "make it pop" | Scale 1.0 → 1.08 → 1.0 over 6 frames, peaking on the beat, with the shadow lifting at the same time |
| "it looks like AI" | Ask it to list the defaults it used by name, ban each one, render again |

### block 41

```plaintext
RENDER CONTRACT
- Output one self-contained HTML file. Only the libraries I name, pinned to an exact version.
- No network requests except fonts and those pinned libraries.
- Every frame is a pure function of time t in seconds. Expose window.seek(t) that draws exactly that frame.
- No Date.now, performance.now, setTimeout, setInterval or CSS transitions in render mode.
- Randomness only from a seeded generator. If the piece loops, noise must loop too.
- Wait for fonts before the first frame.
- Loops: frames 0..N-1 only. Frame N-1 must flow into frame 0.
- When the URL has ?render=1, turn off the live preview loop.
```

### block 42

| # | Rule | Why it matters |
|---|---|---|
| 1 | Ask for a program that draws frames, not "a video" | Opus can't output video. Code makes every frame reproducible and editable |
| 2 | Every frame must be a pure function of time: `seek(t)` | Same frame on every render, so you can fix frame 84 without touching the rest |
| 3 | Replace adjectives with numbers | "Premium" is a blank check. Opus fills blank checks with its defaults |
| 4 | Ban the defaults by name | "Avoid a generic AI look" just swaps one default for another |
| 5 | Give it a reference: one frame, a video, or your own image library | It takes the grammar (pacing, type, transitions), never the content |
| 6 | Name the engine and the canvas in the first line | Left alone, Opus builds one HTML file. Switching engines later means rebuilding |
| 7 | Count in frames and cut on beats | 120 BPM at 30 fps is exactly 15 frames per beat. Clean math, clean sync |
| 8 | Use springs, not linear moves | Damping ratio 0.7–0.85 reads premium. Linear motion reads "render" |
| 9 | One hero move per shot | Everything else waits, dims, or holds still |
| 10 | Make it render stills and look at them before the full render | A contact sheet turns the first draft into a third draft |
| 11 | Write follow-ups in frames, not feelings | "Frame 84 peaks 2 frames late" is fixable. "Make it pop" is a guess |
| 12 | For loops, render frames 0 to N-1, never N | Frame N is frame 0 again. Showing it twice is the hiccup at the seam |

### block 43

```typescript
// keys = [[time, value], ...] sorted by time. Returns the value at time t.
function track(t, keys, k = 170, d = 26) {
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++)
    v += (keys[i][1] - keys[i - 1][1]) * spring(t - keys[i][0], k, d);
  return v;
}

// A cursor that moves to x = 620 at 1.0 s, then back to 340 at 2.5 s:
const cursorX = track(t, [[0, 100], [1.0, 620], [2.5, 340]], 320, 30);
```

### block 44

| Prompt line | What Opus decides from it | If you leave it out, it defaults to |
|---|---|---|
| **GOAL** | What the viewer should feel or do, and what to cut | "Impressive", so it adds more effects instead of a clearer story |
| **OUTPUT** (engine + canvas) | Code architecture, file layout, resolution | One HTML file at whatever size its first idea suggests. Changing the canvas later means re-directing every shot |
| **TIME** (seconds × fps) | Shot count, pacing, frame math | Loose pacing, and durations in milliseconds that don't land on frames |
| **BEAT GRID** (BPM) | Where cuts and hits go | Cuts wherever a shot feels done. No rhythm |
| **PALETTE** (hex) | Every fill, stroke and light | A dark background, a purple-to-blue gradient and one bright accent |
| **TYPE** | Hierarchy, and how text enters and leaves | A big bold sans-serif, centered |
| **MOTION** (easing, springs) | How everything accelerates and settles | Ease-in-out on everything, or worse, linear |
| **SHOTS** | One hero per shot, and how each shot hands off | A fade or a slide between every shot |
| **CAMERA** (3D) | Lens, height, moves | A slow turntable spin |
| **SOUND** | Score, effects, sync | A generic synth pad, or no sound at all |
| **BANNED** | What it must not reach for | Everything in the default list below |
| **QA** | Whether it looks at frames before rendering | It renders once and reports success |

### block 45

```htmlbars
<!doctype html>
<meta charset="utf-8">
<style>html,body{margin:0;background:#F4F1EA}canvas{display:block}</style>
<canvas id="c" width="1080" height="1080"></canvas>
<script>
const W = 1080, H = 1080, DUR = 6;                       // a 6-second loop
const INK = '#141413', PAPER = '#F4F1EA', ACCENT = '#D97757';
const ctx = document.getElementById('c').getContext('2d');

// ---------- motion kit: pure functions of time ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const easeIn3 = (x) => x * x * x;

// Damped spring from 0 to 1. k = stiffness, d = damping, m = mass.
function spring(t, k = 170, d = 26, m = 1) {
  if (t <= 0) return 0;
  const w0 = Math.sqrt(k / m), z = d / (2 * Math.sqrt(k * m));
  if (z < 1) {                                             // underdamped: overshoots
    const wd = w0 * Math.sqrt(1 - z * z);
    return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t));
  }
  if (z === 1) return 1 - Math.exp(-w0 * t) * (1 + w0 * t); // critical
  const r1 = -w0 * (z - Math.sqrt(z * z - 1));             // overdamped
  const r2 = -w0 * (z + Math.sqrt(z * z - 1));
  return 1 + (r2 * Math.exp(r1 * t) - r1 * Math.exp(r2 * t)) / (r1 - r2);
}

// Seeded random (mulberry32): the same numbers on every render.
function rng(seed) {
  return () => {
    seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ---------- scenes: each one draws itself from its local time ----------
const SCENES = [
  { from: 0, to: 3, draw(t) {                              // title springs in, eases out
      const s = spring(t - 0.1, 220, 22) * (1 - easeIn3(clamp((t - 2.6) / 0.4)));
      ctx.save();
      ctx.translate(W / 2, H / 2);
      ctx.scale(s, s);
      ctx.fillStyle = INK;
      ctx.font = '700 200px system-ui, sans-serif';
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('seek(t)', 0, 0);
      ctx.fillStyle = ACCENT;
      ctx.fillRect(-260, 120, 520, 18);
      ctx.restore();
  }},
  { from: 3, to: 6, draw(t) {                              // grid builds on a stagger, then clears
      const r = rng(7);
      for (let i = 0; i < 16; i++) {
        const x = 240 + (i % 4) * 200, y = 240 + Math.floor(i / 4) * 200;
        const grow = spring(t - i * 0.04 - r() * 0.08, 260, 24);
        const gone = easeIn3(clamp((t - 2.0 - i * 0.03) / 0.4));
        const size = 120 * grow * (1 - gone);
        ctx.fillStyle = i % 5 === 0 ? ACCENT : INK;
        ctx.fillRect(x - size / 2, y - size / 2, size, size);
      }
  }},
];

function draw(t) {
  ctx.fillStyle = PAPER; ctx.fillRect(0, 0, W, H);
  for (const s of SCENES) if (t >= s.from && t < s.to) s.draw(t - s.from);
}

window.seek = (t) => draw(((t % DUR) + DUR) % DUR);

// Live preview in a normal browser. Off when rendering (?render=1).
if (!new URLSearchParams(location.search).has('render')) {
  const t0 = performance.now();
  const tick = () => { window.seek((performance.now() - t0) / 1000); requestAnimationFrame(tick); };
  requestAnimationFrame(tick);
}
</script>
```

### block 46

| Spec | Video | GIF |
|---|---|---|
| Length or size | Up to 140 s without Premium | Up to 15 MB |
| Frame size | Up to 1920 × 1080 (or 1080 × 1920) | Up to 1280 × 1080 |
| Frame rate | Up to 60 fps | Use 25 or 50 fps |
| Format | H.264 High, yuv420p, AAC audio | One palette, loop forever |

### block 47

```python
# beats.py   usage: python beats.py audio/track.wav > beats.json
import sys, json
import numpy as np, librosa

y, sr = librosa.load(sys.argv[1], sr=None, mono=True)
tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
beats = librosa.frames_to_time(beat_frames, sr=sr)
onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")

json.dump({
    "bpm": round(float(np.atleast_1d(tempo)[0]), 2),
    "beats": [round(float(b), 3) for b in beats],           # cuts and state changes
    "downbeats": [round(float(b), 3) for b in beats[::4]],  # big moments (assumes beat 0 is a downbeat)
    "onsets": [round(float(o), 3) for o in onsets],          # exact hits for sound effects
}, sys.stdout, indent=1)
```

### block 48

| Contract line | What breaks without it |
|---|---|
| Pure function of t | Frame 84 comes out different on every render, so a fix can't be checked |
| No clocks or timers | A slow machine drops frames and the motion speeds up or stutters |
| Seeded randomness | Shapes jitter from frame to frame, and every render looks slightly different |
| Pinned versions | A library update changes a default and your piece changes with it |
| Fonts first | The first frames render in a fallback font, then jump |
| Frames 0..N-1 | Frame N is frame 0 again. Showing it twice is the hiccup at the loop seam |
