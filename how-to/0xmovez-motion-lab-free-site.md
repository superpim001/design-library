# Motion Lab: free Opus 5.5 motion design education site (0xMovez)
Author: Movez (@0xMovez)
Post: https://x.com/0xMovez/status/2113688664748290347 (posted 2026-10-23T17:47:02 UTC)
Site: https://motion-opus.vercel.app (linked in the author's own reply https://x.com/0xMovez/status/2113688667784876273; free, no sign-up)
Fetched: 2026-10-27 (ET) via the X post lookup (get_posts_by_ids, built-in X reads). Site fetched with curl 2026-10-27: index.html (18,308 bytes) and data.js (27,724 bytes).
Partial: the post's video (video 97s) is not transcribed. The site is a single-page JS app; all its course text (10 floors numbered 00-09, i.e. a start page + 9 levels), the 8-step loop and all 59 resources live in data.js, copied verbatim below. The 9 live demos (easing playground, 12 principles switch, GSAP scrub timeline, keyframes vs physics, seek(t) flicker demo, 120 BPM beat reel, Openverse SFX search, FFmpeg export builder, /colorfigures figure) are interactive JS (demos/*.js) and were not captured; app.js (UI code, prompt generator) not transcribed. The post says 'every link checked'; I did not re-check the 59 links. Install lines in it (npx skills add ..., curl | tar) are the site's, not run here.

---

## Post text (note_tweet, verbatim)

Motion designers will f*cking hate me after this drop

i just released Opus 5.5 step-by-step motion design education site with:

• 9 levels: taste → web → 3D → video → sound 
• 59 skills, engines and tools, every link checked
• 9 live demos you can actually play with 
• copy-paste install lines + prompt generator 

what's inside:

> easing playground: drag the curve, get GSAP / CSS / Motion code
> Disney's 12 principles with a "with / without" switch
> GSAP timeline you can scrub frame by frame
> keyframes vs real physics side by side
> "every frame is a function of t": why AI video flickers
> cut-to-the-beat reel at 120 BPM
> live Openverse search for free SFX with licences
> FFmpeg export builder for 9:16, 1:1, 16:9

+ a pixel Clawd that walks your screen and drops tips
+ a lofi radio with 3 stations while you learn

the stack it teaches:

Opus writes the code → skills guide the motion → an engine renders it

free, no sign-up ↓

---

## Site content: data.js (verbatim)

```js
/* Motion Lab content: every resource (links checked October 2026) and the course floors. */
const gh = r => 'https://github.com/' + r;
const skillAdd = r => 'npx skills add ' + r;

/* kind: skill | engine | library | tool | api | gallery
   floor: which lesson it belongs to */
const RES = [
  // ---- taste ----
  { id:'lottie-skill', name:'motion-design-skill', by:'LottieFiles', url:gh('LottieFiles/motion-design-skill'), kind:'skill', floor:'taste',
    what:'Disney’s 12 principles, timing and easing rewritten for AI agents. Works across animation engines.', install:skillAdd('LottieFiles/motion-design-skill'), start:true },
  { id:'iart-design', name:'motion-design-skills', by:'iart-ai', url:gh('iart-ai/motion-design-skills'), kind:'skill', floor:'taste',
    what:'Timing, typography, colour, composition, logos and backgrounds, plus Remotion workflows.', install:skillAdd('iart-ai/motion-design-skills') },
  { id:'principles144', name:'animation-principles', by:'dylantarre', url:gh('dylantarre/animation-principles'), kind:'skill', floor:'taste',
    what:'Disney’s 12 principles split into 144 small skills, by domain and by use.', install:skillAdd('dylantarre/animation-principles') },
  { id:'awesome', name:'awesome-motion-design-agent-skills', by:'frankxai', url:gh('frankxai/awesome-motion-design-agent-skills'), kind:'skill', floor:'taste',
    what:'A curated map of GSAP, Motion, Remotion, Lottie and Rive skills, plus 5 installable ones.', install:skillAdd('frankxai/awesome-motion-design-agent-skills') },
  { id:'ai-kit', name:'Motion AI Kit', by:'motiondivision', url:gh('motiondivision/ai-kit'), kind:'skill', floor:'taste',
    what:'Motion docs, CSS springs and animation audits for coding agents.', install:skillAdd('motiondivision/ai-kit') },

  // ---- figures ----
  { id:'colorfigures', name:'/colorfigures', by:'April Zhu', url:'https://april-zhu.com/colorfigures', kind:'skill', floor:'figures',
    what:'Describe an everyday object: Claude draws it hand-inked and isometric, with buttons that actually work.',
    install:'mkdir -p ~/.claude/skills && curl -fsSL https://april-zhu.com/colorfigures/colorfigures.tar.gz | tar -xz -C ~/.claude/skills', start:true },
  { id:'anatomy', name:'/anatomy', by:'Ryan', url:'https://skills.wheresryan.sh/anatomy', kind:'skill', floor:'figures',
    what:'Name an idea in one line; Claude invents a machine that does it and draws it as a live isometric figure you can turn and press.', install:skillAdd('wheresryan22/anatomy') },
  { id:'anatomy-reveal', name:'/anatomy-reveal', by:'annnguyentt', url:gh('annnguyentt/anatomy-reveal-skill'), kind:'skill', floor:'figures',
    what:'Any physical object, from a photo or its name, as an exploded view you can take apart, plus a motion-blurred product-reveal MP4 (9:16 to 16:9).', install:skillAdd('annnguyentt/anatomy-reveal-skill') },
  { id:'hairline', name:'/hairline-create + /hairline-adopt', by:'Lucas Markes', url:'https://hairline.lucasmarkes.com/skills', kind:'skill', floor:'figures',
    what:'Interactive line figures from an idea, or from an SVG you already have. One HTML file, no dependencies.', install:skillAdd('lucasmarkes/hairline') },
  { id:'rossark', name:'/rossark-motion-skill', by:'rossark0', url:gh('rossark0/rossark-motion-skill'), kind:'skill', floor:'figures',
    what:'Turn any SVG into a 60 fps animation: live faces, full-body acting and scenes, in React Native and SwiftUI.', install:skillAdd('rossark0/rossark-motion-skill') },

  // ---- web ----
  { id:'gsap', name:'GSAP', by:'GreenSock', url:gh('greensock/GSAP'), kind:'engine', floor:'web',
    what:'Timelines for precise SVG, text and UI animation. Now completely free, plugins included.', install:'npm i gsap', start:true },
  { id:'gsap-skills', name:'gsap-skills', by:'GreenSock', url:gh('greensock/gsap-skills'), kind:'skill', floor:'web',
    what:'Official GSAP skills: core, timelines, ScrollTrigger, performance and React cleanup.', install:skillAdd('greensock/gsap-skills') },
  { id:'motion', name:'Motion', by:'motiondivision', url:gh('motiondivision/motion'), kind:'engine', floor:'web',
    what:'The library formerly known as Framer Motion: springs, layout animation and gestures for React, Vue and plain JS.', install:'npm i motion' },
  { id:'motion-dev-skill', name:'motion-dev-animations-skill', by:'199-biotechnologies', url:gh('199-biotechnologies/motion-dev-animations-skill'), kind:'skill', floor:'web',
    what:'Motion.dev springs, scroll effects and 120 fps UI animation from plain English.', install:skillAdd('199-biotechnologies/motion-dev-animations-skill') },
  { id:'claude-motion', name:'claude-motion', by:'whaleyxbt', url:gh('whaleyxbt/claude-motion'), kind:'skill', floor:'web',
    what:'Teaches Claude motion taste, makes it check its own frames, and ships a sound engine.', install:skillAdd('whaleyxbt/claude-motion') },
  { id:'claudedesignskills', name:'claudedesignskills', by:'freshtechbro', url:gh('freshtechbro/claudedesignskills'), kind:'skill', floor:'web',
    what:'90 skills: Three.js, GSAP, React Three Fiber, Babylon, Anime.js and more as Claude Code plugins.', install:skillAdd('freshtechbro/claudedesignskills') },
  { id:'anime', name:'Anime.js', by:'Julian Garnier', url:gh('juliangarnier/anime'), kind:'library', floor:'web',
    what:'Light library for SVG paths, text and interface animation.', install:'npm i animejs' },
  { id:'lottie-web', name:'lottie-web', by:'Airbnb', url:gh('airbnb/lottie-web'), kind:'library', floor:'web',
    what:'Play After Effects / Lottie vector animations on the web instead of exporting MP4s.', install:'npm i lottie-web' },
  { id:'dotlottie', name:'dotLottie Web', by:'LottieFiles', url:gh('LottieFiles/dotlottie-web'), kind:'library', floor:'web',
    what:'Play and control .lottie assets: speed, segments, themes, state machines.', install:'npm i @lottiefiles/dotlottie-web' },
  { id:'rive', name:'Rive Web', by:'Rive', url:gh('rive-app/rive-wasm'), kind:'library', floor:'web',
    what:'Interactive vector animations wired to app state with state machines.', install:'npm i @rive-app/canvas' },

  // ---- 3d ----
  { id:'three', name:'Three.js', by:'mrdoob', url:gh('mrdoob/three.js'), kind:'engine', floor:'3d',
    what:'3D scenes, cameras, materials and lighting in the browser.', install:'npm i three', start:true },
  { id:'r3f', name:'React Three Fiber', by:'pmndrs', url:gh('pmndrs/react-three-fiber'), kind:'library', floor:'3d',
    what:'Build Three.js scenes as React components.', install:'npm i three @react-three/fiber' },
  { id:'drei', name:'Drei', by:'pmndrs', url:gh('pmndrs/drei'), kind:'library', floor:'3d',
    what:'Ready-made cameras, controls, text, environments and helpers for R3F.', install:'npm i @react-three/drei' },
  { id:'rapier', name:'React Three Rapier', by:'pmndrs', url:gh('pmndrs/react-three-rapier'), kind:'library', floor:'3d',
    what:'Real physics for R3F scenes: rigid bodies, collisions and joints.', install:'npm i @react-three/rapier' },
  { id:'postfx', name:'React Postprocessing', by:'pmndrs', url:gh('pmndrs/react-postprocessing'), kind:'library', floor:'3d',
    what:'Bloom, depth of field, noise and other film effects in a few lines.', install:'npm i @react-three/postprocessing' },
  { id:'blender', name:'Blender', by:'Blender Foundation', url:gh('blender/blender'), kind:'tool', floor:'3d',
    what:'Model detailed objects, build environments and render 3D assets.' },
  { id:'blender-agents', name:'Blender plugin (blender-agents)', by:'Scenario', url:gh('scenario-labs/blender-plugin'), kind:'tool', floor:'3d',
    what:'An AI 3D team inside Blender that Claude Code drives over MCP. Follow the README to install the add-on.' },

  // ---- video ----
  { id:'remotion', name:'Remotion', by:'remotion-dev', url:gh('remotion-dev/remotion'), kind:'engine', floor:'video',
    what:'Make videos with React: every frame is a component of useCurrentFrame().', install:'npx create-video@latest', start:true },
  { id:'remotion-skills', name:'Remotion Skills', by:'remotion-dev', url:gh('remotion-dev/skills'), kind:'skill', floor:'video',
    what:'Remotion’s official best practices for Claude Code, Codex and Cursor (12 skills).', install:skillAdd('remotion-dev/skills') },
  { id:'hyperframes', name:'HyperFrames', by:'HeyGen', url:gh('heygen-com/hyperframes'), kind:'engine', floor:'video',
    what:'Your agent writes an HTML animation; HyperFrames renders it to MP4.' },
  { id:'motion-canvas', name:'Motion Canvas', by:'motion-canvas', url:gh('motion-canvas/motion-canvas'), kind:'engine', floor:'video',
    what:'Diagrams and explainer animations written in TypeScript, with a live editor.', install:'npm init @motion-canvas@latest' },
  { id:'claude-motion-design', name:'claude-motion-design', by:'howseen-ai', url:gh('howseen-ai/claude-motion-design'), kind:'skill', floor:'video',
    what:'Pure-code video: HTML + Playwright + FFmpeg, no Remotion. Every cut lands on the beat.', install:skillAdd('howseen-ai/claude-motion-design') },
  { id:'claude-remotion', name:'claude-remotion-skill', by:'haidrrrry', url:gh('haidrrrry/claude-remotion-skill'), kind:'skill', floor:'video',
    what:'A prompt-driven Remotion editor: easing, grading, captions, B-roll and sound, then it checks the render itself.', install:skillAdd('haidrrrry/claude-remotion-skill') },
  { id:'remotion-mg', name:'remotion-motion-graphics-skill', by:'Liamrjohnston', url:gh('Liamrjohnston/remotion-motion-graphics-skill'), kind:'skill', floor:'video',
    what:'Kinetic text, cinematic camera moves and terminal demos in Remotion.', install:skillAdd('Liamrjohnston/remotion-motion-graphics-skill') },
  { id:'opus-engine', name:'opus-visual-motion-engine', by:'Lob0Garou', url:gh('Lob0Garou/opus-visual-motion-engine'), kind:'skill', floor:'video',
    what:'Deterministic seek(t), automated render QA and frame-exact MP4.', install:skillAdd('Lob0Garou/opus-visual-motion-engine') },
  { id:'video-toolkit', name:'Claude-Code-Video-Toolkit', by:'wilwaldon', url:gh('wilwaldon/Claude-Code-Video-Toolkit'), kind:'tool', floor:'video',
    what:'A map of Remotion, Manim, screen capture and FFmpeg for Claude Code. A guide to read, not a skill to install.' },

  // ---- launch ----
  { id:'launch', name:'product-launch-motion', by:'AbubakrChan', url:gh('AbubakrChan/product-launch-motion'), kind:'skill', floor:'launch',
    what:'Point it at your product: script, voice-over, camera moves and colour grade for a launch film.', install:skillAdd('AbubakrChan/product-launch-motion'), start:true },
  { id:'mg-skills', name:'motion-graphics-skills', by:'charlie947', url:gh('charlie947/motion-graphics-skills'), kind:'skill', floor:'launch',
    what:'15 skills for launch videos, animated charts and reels. Every frame is code, no After Effects.', install:skillAdd('charlie947/motion-graphics-skills') },
  { id:'reel', name:'hyperframes-motion-reel-skill', by:'Sunwood-ai-labs', url:gh('Sunwood-ai-labs/hyperframes-motion-reel-skill'), kind:'skill', floor:'launch',
    what:'One-line theme to a beat-synced HyperFrames showreel at 120 BPM, 60 fps.', install:skillAdd('Sunwood-ai-labs/hyperframes-motion-reel-skill') },
  { id:'motion-designer', name:'motion-designer', by:'kaventro', url:gh('kaventro/motion-designer'), kind:'skill', floor:'launch',
    what:'Rebuilds your real app UI in HTML and cuts it to the music.', install:skillAdd('kaventro/motion-designer') },
  { id:'iart-skills', name:'motion-skills', by:'iart-ai', url:gh('iart-ai/motion-skills'), kind:'tool', floor:'launch',
    what:'55 skills in 18 packs, from kinetic type to WebGL. Install by pack, see the README.' },
  { id:'animate', name:'animate', by:'cth9191', url:gh('cth9191/animate'), kind:'skill', floor:'launch',
    what:'Storyboard first, then a short animation in one canvas file. 7 styles from cut paper to riso to pixel art.', install:skillAdd('cth9191/animate') },
  { id:'opus-video', name:'opus-video-skills', by:'tuzhechen2005', url:gh('tuzhechen2005/opus-video-skills'), kind:'skill', floor:'launch',
    what:'One skill per style: hand-painted watercolour or kinetic-type reels.', install:skillAdd('tuzhechen2005/opus-video-skills') },
  { id:'student-kit', name:'hyperframes-student-kit', by:'nateherkai', url:gh('nateherkai/hyperframes-student-kit'), kind:'tool', floor:'launch',
    what:'Drop in your footage: it cuts dead air and mistakes, then adds motion graphics. 14 skills and 406 reference cards. Clone it as a project.',
    install:'git clone https://github.com/nateherkai/hyperframes-student-kit' },
  { id:'broll', name:'motion-graphics', by:'Barty-Bart', url:gh('Barty-Bart/motion-graphics'), kind:'skill', floor:'launch',
    what:'Motion B-roll timed to your words from the transcript; it can cut you out of the background.', install:skillAdd('Barty-Bart/motion-graphics') },
  { id:'agentic-mg', name:'agentic-motion-graphics', by:'siyuanfeng636-cpu', url:gh('siyuanfeng636-cpu/agentic-motion-graphics'), kind:'skill', floor:'launch',
    what:'The voice-over runs the clock: Whisper timestamps drive every cut.', install:skillAdd('siyuanfeng636-cpu/agentic-motion-graphics') },

  // ---- sound ----
  { id:'openverse', name:'Openverse API', by:'WordPress', url:'https://api.openverse.org/v1/', kind:'api', floor:'sound',
    what:'Search openly licensed sound effects, ambience and music. No key needed for light use.', start:true },
  { id:'howler', name:'Howler.js', by:'goldfire', url:gh('goldfire/howler.js'), kind:'library', floor:'sound',
    what:'Sound effects, sprites, fades and audio control in the browser.', install:'npm i howler' },
  { id:'whisper', name:'Whisper', by:'OpenAI', url:gh('openai/whisper'), kind:'tool', floor:'sound',
    what:'Speech to text with timestamps, for captions and cutting to the voice-over.', install:'pip install -U openai-whisper' },
  { id:'audacity', name:'Audacity', by:'Audacity', url:gh('audacity/audacity'), kind:'tool', floor:'sound',
    what:'Clean voice-overs, edit sound effects and balance levels.' },

  // ---- export ----
  { id:'ffmpeg', name:'FFmpeg', by:'FFmpeg', url:gh('FFmpeg/FFmpeg'), kind:'tool', floor:'export',
    what:'Encode, resize, stitch frames and inspect your final export.', start:true },
  { id:'mediabunny', name:'Mediabunny', by:'Vanilagy', url:gh('Vanilagy/mediabunny'), kind:'library', floor:'export',
    what:'Encode and convert video right in the browser, no server.', install:'npm i mediabunny' },
  { id:'svgo', name:'SVGO', by:'svg', url:gh('svg/svgo'), kind:'tool', floor:'export',
    what:'Clean and shrink SVGs before you animate them.', install:'npx svgo input.svg -o clean.svg' },
  { id:'satori', name:'Satori', by:'Vercel', url:gh('vercel/satori'), kind:'library', floor:'export',
    what:'Generate SVG title cards and thumbnails from JSX.', install:'npm i satori' },
  { id:'fontsource', name:'Fontsource', by:'fontsource', url:gh('fontsource/fontsource'), kind:'library', floor:'export',
    what:'Self-hosted fonts so every frame renders the same typography.', install:'npm i @fontsource-variable/inter' },
  { id:'lucide', name:'Lucide', by:'lucide-icons', url:gh('lucide-icons/lucide'), kind:'library', floor:'export',
    what:'Clean, consistent icons for dashboards and animated UI.', install:'npm i lucide' },
  { id:'excalidraw', name:'Excalidraw', by:'excalidraw', url:gh('excalidraw/excalidraw'), kind:'tool', floor:'export',
    what:'Sketch the storyboard, camera moves and scene order before any code.' },
  { id:'penpot', name:'Penpot', by:'penpot', url:gh('penpot/penpot'), kind:'tool', floor:'export',
    what:'Open-source design tool for style frames, layouts and reusable components.' },

  // ---- inspiration ----
  { id:'prompt-motion', name:'Prompt Motion', by:'@p4nthera_', url:'https://prompt-motion.com/', kind:'gallery', floor:'lab',
    what:'A gallery of motion videos made with Claude Opus 5.5, with the prompts and skills behind each one.' },
];

const KIND_LABEL = { skill:'Skill', engine:'Engine', library:'Library', tool:'Tool', api:'API', gallery:'Gallery' };

/* The loop every floor plugs into */
const LOOP = [
  { k:'brief',   t:'Brief',   d:'One paragraph: who it is for, what must move, how long, which format.' },
  { k:'design',  t:'Design',  d:'Style frames and a storyboard before any code. Excalidraw or Penpot.' },
  { k:'animate', t:'Animate', d:'Opus writes the motion, guided by a taste skill: timing, easing, choreography.' },
  { k:'build',   t:'Build',   d:'An engine does the heavy lifting: GSAP, Motion, Three.js, Remotion, HyperFrames.' },
  { k:'sound',   t:'Sound',   d:'Effects and music from Openverse; cuts land on the beat or the voice.' },
  { k:'render',  t:'Render',  d:'Deterministic frames, rendered headless, stitched with FFmpeg.' },
  { k:'review',  t:'Review',  d:'Claude checks its own frames; you watch at full speed and at 0.25×.' },
  { k:'ship',    t:'Ship',    d:'The right size and codec for each place it will be watched.' },
];

/* Course floors. Each: what to learn, the live demos, the tools, a prompt to try, and a task. */
const FLOORS = [
  { id:'start', n:'00', title:'Start here', kicker:'The stack in one picture',
    intro:'Opus 5.5 can write motion, but a prompt alone gives you flat fades and stiff moves. What changes the result is a stack: a <b>skill</b> that gives Claude taste, an <b>engine</b> that does the moving, <b>sound</b>, and an <b>export</b> step. This course climbs that stack one floor at a time.',
    ideas:['Opus writes the code. Skills guide the motion. An engine renders it. Sound and export finish it.',
           'Start on floor 01. Taste first: every later floor uses timing and easing.',
           'Install only what your project needs, and read each repo before you install it.'],
    special:'start', demos:[], loop:[] },

  { id:'taste', n:'01', title:'Taste: timing & easing', kicker:'Floor 01 · before any animation code',
    intro:'Most AI motion looks cheap for the same two reasons: everything moves at the same speed, and nothing eases. Fix those and half the work is done. Play with the curves below until you can feel the difference between <code>out</code>, <code>in</code> and <code>inOut</code>.',
    ideas:['Things <b>arriving</b> ease out (fast, then settle). Things <b>leaving</b> ease in. Things <b>crossing</b> the screen ease in-out.',
           'UI moves live between 150 and 400 ms. Hero moments can take 600–1200 ms.',
           'The 12 principles are not cartoon trivia: anticipation, follow-through and arcs are what make UI feel physical.',
           'Install a taste skill first, so every later prompt inherits it.'],
    demos:['easing','principles'], loop:['animate'],
    prompt:'Use the motion-design skill. Animate this pricing card entering the page: anticipate slightly, ease out over 450 ms, then let the price and the button follow through 80 ms apart. Explain each timing choice in one line.',
    task:'Pick one ease for arriving and one for leaving, and use them everywhere in your next project.' },

  { id:'figures', n:'02', title:'Explainer figures', kicker:'Floor 02 · interactive objects from one sentence',
    intro:'The fastest way to see Opus as a motion designer: ask for an object that <i>works</i>. These skills turn one sentence into a live figure you can press, turn and take apart, or a product-reveal film. The figures below were made with /colorfigures for a 14-Mac history site: switch between them and press the buttons.',
    ideas:['Name the idea, not the drawing: "a kettle that boils, then clicks off" beats "draw a kettle".',
           'Ask for interactions as verbs: insert, open, power on, take apart.',
           'Use /anatomy for how-it-works machines, /colorfigures for friendly objects, /anatomy-reveal for exploded views and reveal films, /hairline for line diagrams, /rossark for bringing an SVG to life.'],
    demos:['figure'], loop:['design','animate','review'],
    prompt:'/colorfigures a record player: put on a record, drop the needle and it plays. Add a speed switch for 33 and 45.',
    task:'Make one figure of an object from your own product or desk, with at least three buttons that do something.' },

  { id:'web', n:'03', title:'Web motion', kicker:'Floor 03 · animate the site itself',
    intro:'For buttons, cards, page transitions and title sequences you don’t need video at all. GSAP timelines give you choreography; Motion gives you springs and layout animation. The trick is the <b>position parameter</b>: it turns separate tweens into one move.',
    ideas:['Build every sequence as one timeline, so it can be paused, reversed, scrubbed and sped up as a whole.',
           'Overlap steps (<code>"-=0.3"</code>): nothing in nature waits for the previous thing to fully stop.',
           'Stagger small: 0.02–0.06 s per letter or card.',
           'Install gsap-skills or motion-dev-animations-skill so Claude cleans up timelines in React.'],
    demos:['timeline'], loop:['animate','build'],
    prompt:'Using GSAP and the gsap-skills, build a hero intro as one timeline: the logo pops in with back.out, the headline letters rise with a 0.04 s stagger overlapping the logo by 0.3 s, then the three feature cards slide in. Make it respect prefers-reduced-motion.',
    task:'Rebuild one section of your site’s intro as a single timeline and scrub it frame by frame.' },

  { id:'3d', n:'04', title:'3D & physics', kicker:'Floor 04 · depth, light and things that react',
    intro:'Three.js gives you cameras and light; React Three Fiber lets Claude write scenes as components; Rapier adds real physics; Postprocessing adds bloom and depth of field. Use keyframes for designed moves and physics for things that should react.',
    ideas:['Keyframes: you decide every position. Physics: you decide the rules and let it happen.',
           'Physics feels right with restitution 0.2–0.6 and some friction; zero friction looks like ice.',
           'Finish with postprocessing: a little bloom and depth of field does more than extra polygons.',
           'For real 3D assets, Blender with an MCP plugin lets Claude Code drive the modelling.'],
    demos:['physics'], loop:['build'],
    prompt:'In React Three Fiber with @react-three/rapier, drop 20 rounded product boxes onto a table, let them settle, then ease the camera to a hero shot of the one in front. Add soft bloom and shallow depth of field with @react-three/postprocessing.',
    task:'Take one designed move from your site and decide: should it be keyframed or simulated?' },

  { id:'video', n:'05', title:'Video in code', kicker:'Floor 05 · Remotion, HyperFrames, pure HTML',
    intro:'Code-rendered video works because every frame is a pure function of time. A renderer seeks to frame 0, 1, 2… takes a screenshot each time, and FFmpeg stitches them. If a frame depends on anything other than <code>t</code>, it flickers.',
    ideas:['Never use Math.random() or Date.now() inside a frame; use a seeded random of the frame number.',
           'Think in frames: 2 seconds at 30 fps is 60 frames.',
           'Remotion = React components. HyperFrames and claude-motion-design = plain HTML rendered with a headless browser.',
           'Let Claude check its own frames: render stills at key times before the full render.'],
    demos:['seek'], loop:['build','render','review'],
    prompt:'With Remotion and the remotion-best-practices skill, make a 6-second 1080×1080 stat card: the title slides in on frames 0–20, a counter counts to 100 by frame 90, a bar fills in sync. All motion from useCurrentFrame() and interpolate(), no randomness. Render stills at frames 0, 45 and 179 and check them before the full render.',
    task:'Render the same 6-second clip at 24, 30 and 60 fps and compare file size and feel.' },

  { id:'launch', n:'06', title:'Launch films & reels', kicker:'Floor 06 · the full pipeline',
    intro:'This is where the floors meet: a script, a storyboard, motion, camera moves, colour grade, sound, and cuts that land on the beat. Launch skills package all of it; your job is the brief and the taste.',
    ideas:['Cut on the beat: at 120 BPM a beat is 0.5 s, which is 30 frames at 60 fps.',
           'Or let the voice-over run the clock: Whisper timestamps tell you where every cut goes.',
           'Storyboard first. A 30-second film is about 8–15 shots.',
           'Keep one punch-in move per cut; motion between cuts should feel like one camera.'],
    demos:['beat'], loop:['brief','design','animate','sound','render'],
    prompt:'Use product-launch-motion. Make a 20-second 9:16 launch film for my app (screenshots attached): 8 shots cut on the beat at 120 BPM, kinetic type for the three key features, a slow push-in on the hero screen, warm grade, ending on the logo. Show me the storyboard before rendering.',
    task:'Write a one-paragraph brief and an 8-shot storyboard for your product before running any skill.' },

  { id:'sound', n:'07', title:'Sound', kicker:'Floor 07 · half of motion is audio',
    intro:'A whoosh on a transition, a click on a button, a room tone under the voice: sound sells motion. Openverse searches millions of openly licensed sounds; search it live below. Free doesn’t mean no credit: check the licence and keep the attribution.',
    ideas:['Hit the sound 1–2 frames before the visual impact; it reads as in sync.',
           'Duck the music under the voice-over by 8–12 dB.',
           'CC0 needs no credit. CC BY needs a credit line. NC licences are not for client work.',
           'Howler.js for sound in the browser; Whisper for timestamps; Audacity to clean up.'],
    demos:['openverse'], loop:['sound'],
    prompt:'Search Openverse for CC0 whoosh, click and riser sounds under 3 seconds, download the best three, and wire them with Howler.js to the page transitions, button presses and the hero reveal. Keep a CREDITS.md.',
    task:'Add three sounds to an animation you already made, and write the credits.' },

  { id:'export', n:'08', title:'Render & export', kicker:'Floor 08 · right file, right place',
    intro:'The last 5% decides whether it plays everywhere: pixel format, frame rate, size and codec. Build the FFmpeg command below for each place your video goes. Clean SVGs and self-hosted fonts before you render, so every frame looks the same.',
    ideas:['H.264 with yuv420p plays everywhere. ProRes is for editing, not uploading.',
           'Vertical (9:16, 1080×1920) for Reels and TikTok, 1:1 or 4:5 for feeds, 16:9 for YouTube and sites.',
           '+faststart lets a web video start playing before it has downloaded.',
           'Run SVGO on every SVG and self-host fonts with Fontsource before you render.'],
    demos:['ffmpeg'], loop:['render','ship'],
    prompt:'Take frames/%05d.png at 60 fps and music.mp3 and export three files with FFmpeg: 1080×1920 H.264 for Reels, 1080×1080 for the feed, and a 1920×1080 web version with +faststart. Explain every flag.',
    task:'Export one animation in three aspect ratios and check each on a real phone.' },

  { id:'lab', n:'09', title:'Prompt lab', kicker:'Floor 09 · put it together',
    intro:'Answer three questions to get your first install, then build a prompt from the parts you learned. For inspiration, Prompt Motion collects motion videos made with Opus 5.5 together with the prompts and skills behind them.',
    ideas:['A good motion prompt names: the format, the length, what moves and in what order, the feel, and the skill to use.',
           'Ask for a storyboard or key stills first; it is cheaper to fix a plan than a render.',
           'Save prompts that worked. They are your style guide.'],
    special:'lab', demos:[], loop:['brief'] },
];
```
