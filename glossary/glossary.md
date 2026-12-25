# glossary

30 film and design words in Jose's list order. Built 2026-12-15 from `glossary-30-terms.md`. Each word has one json file in `entries/` and one picture in `pictures/`. The phone page is `page/glossary.html`.

Pictures come from existing After the Quiet frames or from labeled local mockups drawn with PIL. No AI generation.

Briefs cite a word by its term or an alias, as a fixed field: `focus: rack, clock (near) to rocket (far), 1.5 s`. `glossary-lint.py brief <file>` checks those fields. Lines after a `---` line are free prose and are not checked.
Approval: Jose approved the list as is. His pick on the Dec 9 card was `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO.

All glossaries are listed in [README.md](README.md). UI/UX craft terms (70, from bookmark new #6) live in [ui-ux-craft.md](ui-ux-craft.md); these 30 stay as approved.


## shots and framing

### 1. shot

![Shot](pictures/01-shot.jpg)

- meaning: One piece of film from one camera start to the next cut.
- when to use: Plan the film as a list of shots first. Each shot gets its own prompt, length and camera move.
- good: One clear subject and one action, held long enough to read on a phone.
- bad: Two actions fighting in one shot, or a cut before the viewer sees the subject.
- brief phrase: `shot 3: wide, pad at dusk, locked-off, 4 s`
- aliases: single shot, take
- related: shot size, pacing
- picture: existing frame. Three frames from one After the Quiet clip (opening v4). No cut between them, so all three are one shot.
- id: `shot`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 2. shot size

![Shot size](pictures/02-shot-size.jpg)

- meaning: How much of the subject fills the frame, from extreme wide to extreme close-up.
- when to use: Name it in every shot line. Wide shows where we are. Close shows what matters.
- good: Sizes change between shots, so each cut gives new information.
- bad: Every shot the same size, so the cuts feel like jumps.
- brief phrase: `shot size: wide, the whole pad and tower in frame`
- aliases: framing, wide shot, close-up, close up, extreme wide, extreme close-up
- related: shot, insert shot
- picture: existing frame. Existing After the Quiet frames, from wide to closer.
- id: `shot-size`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 3. camera angle

![Camera angle](pictures/03-camera-angle.jpg)

- meaning: Where the camera sits against the subject: eye level, low angle looking up, high angle looking down, or overhead.
- when to use: Pick the angle for the feeling. A low angle makes the rocket look tall. Overhead shows the layout.
- good: The angle matches the story beat, and the horizon stays level unless a tilt is asked for.
- bad: An angle that hides the subject, or a tilted horizon nobody asked for.
- brief phrase: `camera angle: low, looking up at the rocket`
- aliases: low angle, high angle, eye level, overhead, bird's eye
- related: shot size, tilt
- picture: labeled local mockup. Labeled diagram drawn locally with PIL. The source frames have no low, high or overhead angle.
- id: `camera-angle`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 4. insert shot

![Insert shot](pictures/04-insert-shot.jpg)

- meaning: A close shot of one detail, such as a hand pressing a button or a clock.
- when to use: To show a small detail the story depends on, like the countdown clock reaching 0.
- good: The detail fills the frame and is sharp.
- bad: The detail is small, soft, or covered by another object.
- brief phrase: `insert shot: countdown clock, 0 in red, 1.5 s`
- aliases: insert, detail shot
- related: shot size, cutaway
- picture: labeled local mockup. Crop of an existing frame onto the countdown clock, labeled.
- id: `insert-shot`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 5. rule of thirds

![Rule of thirds](pictures/05-rule-of-thirds.jpg)

- meaning: Placing the subject a third of the way across the frame, not in the middle.
- when to use: When the subject looks or moves toward one side, leave space on that side.
- good: The subject sits on a third line, with open space where it faces.
- bad: The subject is dead center in every shot, or pushed to the edge with no reason.
- brief phrase: `composition: rule of thirds, rocket on the right third`
- aliases: thirds
- related: grid, whitespace
- picture: labeled local mockup. Existing frame with the thirds grid drawn on top.
- id: `rule-of-thirds`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## camera moves

### 6. push-in

![Push-in](pictures/06-push-in.jpg)

- meaning: The camera moves closer to the subject while the shot runs.
- when to use: To build attention on one thing, like the rocket before liftoff.
- good: Slow and steady, ending on the subject.
- bad: A fast or jerky move, or a push that ends on nothing.
- brief phrase: `camera move: slow push-in on the rocket, 3 s`
- aliases: push in, dolly in, dolly-in
- related: locked-off shot, tracking shot
- picture: labeled local mockup. Existing frame, then a tighter crop of the same frame, labeled start and end.
- id: `push-in`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 7. tilt

![Tilt](pictures/07-tilt.jpg)

- meaning: The camera turns up or down without moving.
- when to use: To follow something that rises or falls, like a rocket leaving the pad.
- good: The turn keeps the subject in frame from start to end.
- bad: The turn loses the subject, or starts and stops suddenly.
- brief phrase: `camera move: tilt up, follow the rocket off the top of frame`
- aliases: tilt up, tilt down
- related: camera angle, tracking shot
- picture: labeled local mockup. Existing liftoff frame with the camera's upward turn drawn on, labeled.
- id: `tilt`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 8. tracking shot

![Tracking shot](pictures/08-tracking-shot.jpg)

- meaning: The camera moves along with a moving subject.
- when to use: To stay with something that travels, like a satellite crossing the frame.
- good: The subject stays the same size and place in the frame while both move.
- bad: The camera lags behind or runs ahead of the subject.
- brief phrase: `camera move: tracking, follow the satellite left to right`
- aliases: tracking, follow shot
- related: push-in, tilt
- picture: labeled local mockup. Existing drawn-look frame with the camera path and subject path drawn on, labeled.
- id: `tracking-shot`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 9. locked-off shot

![Locked-off shot](pictures/09-locked-off-shot.jpg)

- meaning: The camera stays still.
- when to use: When the action inside the frame is enough, like the countdown on the pad.
- good: No drift, shake or zoom. Only the subject moves.
- bad: A slow drift or shake that makes a still shot look unfinished.
- brief phrase: `camera move: locked-off, no drift`
- aliases: locked off, locked-off, static shot, locked camera
- related: push-in, shot
- picture: labeled local mockup. Two frames from one clip with the frame edges marked fixed, labeled.
- id: `locked-off-shot`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## lens and focus

### 10. aperture

![Aperture](pictures/10-aperture.jpg)

- meaning: The opening in the lens that lets light in. A wide opening gives a shallow depth of field.
- when to use: Say it when the focus look matters. A wide aperture blurs the background. A narrow one keeps everything sharp.
- good: The aperture choice matches the depth of field asked for.
- bad: A blurred background in a shot that needs every detail sharp.
- brief phrase: `aperture: wide, shallow depth of field on the clock`
- aliases: f-stop, lens opening
- related: depth of field, bokeh
- picture: labeled local mockup. Labeled diagram of a wide and a narrow lens opening, drawn locally with PIL.
- id: `aperture`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 11. depth of field

![Depth of field](pictures/11-depth-of-field.jpg)

- meaning: How much of the picture, near to far, is sharp at once. Shallow means one sharp plane. Deep means everything sharp.
- when to use: Shallow separates the subject from the background. Deep keeps the whole scene readable.
- good: The sharp plane lands on the subject the story needs.
- bad: The subject is soft while the background is sharp.
- brief phrase: `depth of field: shallow, clock sharp, rocket soft`
- aliases: dof, shallow depth of field, deep depth of field, deep focus
- related: aperture, rack focus, bokeh
- picture: labeled local mockup. Existing frame, with blur added in code for the shallow version, labeled.
- id: `depth-of-field`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 12. rack focus

![Rack focus](pictures/12-rack-focus.jpg)

- meaning: Focus moves from one thing to another inside one shot. The sharp thing goes soft and the soft thing goes sharp.
- when to use: To move the viewer's eye from a near thing to the story thing without a cut. Here the countdown clock goes soft as the rocket comes into focus.
- good: One pull, 1 to 2 seconds, and the new sharp thing is what the story needs next.
- bad: Focus hunting back and forth, or a pull to something that does not matter.
- brief phrase: `focus: rack, clock (near) to rocket (far), 1.5 s`
- aliases: rack, focus pull, focus
- related: depth of field, aperture
- picture: labeled local mockup. Mockup from the proposal sample. Blur was added in editing to a real After the Quiet frame.
- id: `rack-focus`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 13. bokeh

![Bokeh](pictures/13-bokeh.jpg)

- meaning: The soft, round blur of lights that are out of focus.
- when to use: In night shots with shallow depth of field, where background lights turn into soft circles.
- good: Round, even circles of light behind a sharp subject.
- bad: Blur that smears the lights into streaks, or bokeh that covers the subject.
- brief phrase: `background: soft round bokeh from the pad lights`
- related: depth of field, aperture
- picture: labeled local mockup. Existing night frame with the city lights blurred into soft circles in code, labeled.
- id: `bokeh`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## light and color

### 14. lighting direction

![Lighting direction](pictures/14-lighting-direction.jpg)

- meaning: Where the main light comes from: front, side or back.
- when to use: Name it in the shot line. Front light shows detail. Side light shows shape. Back light makes a silhouette or a bright edge.
- good: One clear main direction, the same across the shots of a scene.
- bad: Light that comes from a different side in each shot of the same scene.
- brief phrase: `light: side light from camera left, warm`
- aliases: key light, light direction, front light, side light, backlight, back light
- related: golden hour, color grading
- picture: labeled local mockup. Labeled diagram of front, side and back light, drawn locally with PIL.
- id: `lighting-direction`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 15. golden hour

![Golden hour](pictures/15-golden-hour.jpg)

- meaning: The first hour after sunrise or the last hour before sunset, with warm, low, soft light.
- when to use: For warm, soft outdoor shots with long shadows.
- good: Warm low light and long soft shadows, the same in every shot of the scene.
- bad: Calling a shot golden hour when the light is high, blue or hard.
- brief phrase: `time: golden hour, warm low sun from camera right`
- aliases: magic hour
- related: lighting direction, white balance
- picture: labeled local mockup. Existing liftoff frame with a warm shift added in code, labeled as a mockup.
- id: `golden-hour`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 16. white balance

![White balance](pictures/16-white-balance.jpg)

- meaning: A camera setting that says what color of light counts as white, so white things look white.
- when to use: Pick one value for each scene and keep it, so cuts match. Change it on purpose to make a scene colder or warmer.
- good: The same value in every shot of a scene, then color grading on top.
- bad: Each shot made alone drifts. The two pad takes already differ: one leans blue, one leans purple.
- brief phrase: `white balance: neutral, white rocket body reads near grey-white, same in all pad shots`
- aliases: wb, color temperature
- related: color grading, golden hour
- picture: labeled local mockup. Mockup from the proposal sample. Color shifted in code on one real frame.
- id: `white-balance`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 17. color grading

![Color grading](pictures/17-color-grading.jpg)

- meaning: Adjusting the colors of the finished shots so they match and carry a mood.
- when to use: After the shots are made, to give the whole film one look.
- good: Every shot in a scene shares one grade, and the mood fits the story.
- bad: Shots that jump in color or brightness at each cut.
- brief phrase: `grade: warm dusk, orange sky, same in all pad shots`
- aliases: grade, grading, color grade
- related: white balance, accent color
- picture: labeled local mockup. Existing frame with two grades added in code, labeled.
- id: `color-grading`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## editing

### 18. montage

![Montage](pictures/18-montage.jpg)

- meaning: A run of short shots cut together to show time passing or to build one idea.
- when to use: To get from the ground to space to the whole country in seconds. Each shot gets about 0.5 to 1.5 seconds and shows one clear thing.
- good: One idea per shot, something that links them, and a clear last shot.
- bad: Shots that do not link, or each held too long, so it plays like a slideshow.
- brief phrase: `edit: montage, 4 shots, 0.75 s each, pad to liftoff to orbit to US at night`
- aliases: montage sequence
- related: match cut, cutaway, pacing
- picture: labeled local mockup. Mock order from the proposal sample, built from existing frames. Not an approved cut.
- id: `montage`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 19. match cut

![Match cut](pictures/19-match-cut.jpg)

- meaning: A cut that joins two shots by a shared shape, action or position.
- when to use: To move between places or times without losing the viewer, like the round countdown clock cutting to the round Earth.
- good: The shared shape or action sits in the same place in both frames.
- bad: A cut called a match cut where nothing lines up.
- brief phrase: `edit: match cut, clock circle to Earth circle, same center`
- aliases: match-cut
- related: montage, cutaway
- picture: labeled local mockup. Two existing frames with the shared round shape marked, labeled.
- id: `match-cut`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 20. cutaway

![Cutaway](pictures/20-cutaway.jpg)

- meaning: A brief shot away to something else, then back.
- when to use: To show a reaction or a related detail, or to cover a jump in the main shot.
- good: The cutaway adds something the main shot cannot show, then returns.
- bad: A cutaway that has nothing to do with the scene.
- brief phrase: `edit: cutaway to the countdown clock, 1 s, then back to the pad`
- aliases: cut away, cut-away
- related: insert shot, montage
- picture: labeled local mockup. Three existing frames in order main, away, back, labeled.
- id: `cutaway`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 21. pacing

![Pacing](pictures/21-pacing.jpg)

- meaning: How long each shot lasts and how fast the cuts come.
- when to use: Set it for the feeling. Slow shots build calm or tension. Fast cuts add energy.
- good: Shot lengths follow the music and the story, with time to read each shot.
- bad: Shots cut before the viewer can read them, or held so long the film drags.
- brief phrase: `pacing: slow build, 4 s shots, then fast cuts at liftoff`
- aliases: rhythm, cutting pace
- related: montage, shot
- picture: labeled local mockup. Labeled timeline of slow and fast cuts, drawn locally with PIL.
- id: `pacing`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## sound

### 22. sound design

![Sound design](pictures/22-sound-design.jpg)

- meaning: The added sounds that are not music or speech, such as whooshes, clicks and ambience.
- when to use: To make cuts, moves and actions feel real, like the rumble of liftoff.
- good: Each sound lands on its action and fits the place.
- bad: Sounds that arrive late, or a silent scene that should have ambience.
- brief phrase: `sound: low rumble at ignition, whoosh on each cut`
- aliases: sfx, sound effects
- related: ducking, pacing
- picture: labeled local mockup. Existing frame with labeled sound cues drawn under it.
- id: `sound-design`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 23. ducking

![Ducking](pictures/23-ducking.jpg)

- meaning: The music turns down while a voice plays, then back up.
- when to use: Whenever a voiceover or line of speech plays over music.
- good: The voice is clear, and the music dips and returns smoothly.
- bad: Music as loud as the voice, or a sudden jump in music level.
- brief phrase: `sound: duck music to half under the voiceover`
- aliases: duck, audio ducking
- related: sound design
- picture: labeled local mockup. Labeled level chart of music dipping under a voice, drawn locally with PIL.
- id: `ducking`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## typography

### 24. type hierarchy

![Type hierarchy](pictures/24-type-hierarchy.jpg)

- meaning: The order of importance shown by size, weight and color of text.
- when to use: On any screen or card with more than one line of text, so the eye reads the title first.
- good: The title is clearly the biggest or boldest, and smaller text steps down in order.
- bad: Every line the same size, so nothing leads.
- brief phrase: `type: title 40 px bold, body 18 px, caption 14 px grey`
- aliases: hierarchy, typographic hierarchy
- related: whitespace, contrast ratio
- picture: labeled local mockup. Labeled type sample, drawn locally with PIL.
- id: `type-hierarchy`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 25. kerning

![Kerning](pictures/25-kerning.jpg)

- meaning: The space between single pairs of letters.
- when to use: In large titles and logos, where a loose or tight pair stands out.
- good: Even gaps between letters, with pairs like AV or To tightened.
- bad: A gap that makes one word look like two, or letters that touch.
- brief phrase: `type: tighten kerning on the AV pair in the title`
- aliases: letter spacing, tracking (type)
- related: type hierarchy
- picture: labeled local mockup. Labeled letter pair sample, drawn locally with PIL.
- id: `kerning`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 26. tabular figures

![Tabular figures](pictures/26-tabular-figures.jpg)

- meaning: Digits that all have the same width, so a changing number does not move its neighbors.
- when to use: For countdowns, timers, prices and tables of numbers.
- good: The countdown digits stay in place as they change.
- bad: Proportional digits, so the number jumps sideways on every change.
- brief phrase: `type: tabular figures for the countdown clock`
- aliases: tabular numbers, monospaced figures
- related: kerning, type hierarchy
- picture: labeled local mockup. Labeled digit width sample, drawn locally with PIL.
- id: `tabular-figures`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## layout

### 27. grid

![Grid](pictures/27-grid.jpg)

- meaning: The set of lines that keeps columns, gaps and edges lined up.
- when to use: On any layout with more than one element, so edges and gaps repeat.
- good: Columns, gaps and margins share the same sizes across the page.
- bad: Elements a few pixels off their neighbors, or a new gap size on every row.
- brief phrase: `layout: 4 column grid, 16 px gaps, 24 px margins`
- aliases: layout grid, column grid
- related: whitespace, rule of thirds
- picture: labeled local mockup. Labeled grid layout, drawn locally with PIL.
- id: `grid`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 28. whitespace

![Whitespace](pictures/28-whitespace.jpg)

- meaning: The empty space around and between elements that lets the important thing stand out.
- when to use: Around titles, buttons and pictures, so each one is easy to find.
- good: Clear space around the main element, and smaller gaps inside a group.
- bad: Elements crowded edge to edge, or empty bands that look unfinished.
- brief phrase: `layout: 48 px whitespace above and below the title`
- aliases: white space, negative space
- related: grid, type hierarchy
- picture: labeled local mockup. Labeled layout pair, crowded and spaced, drawn locally with PIL.
- id: `whitespace`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

## design color

### 29. accent color

![Accent color](pictures/29-accent-color.jpg)

- meaning: One color saved for the one job that needs attention, such as the main button.
- when to use: On the main action or the one number that matters, and almost nowhere else.
- good: The accent appears once or twice per screen, on what matters most.
- bad: The accent on many elements, so none of them stands out.
- brief phrase: `color: accent #F97316 on the main button only`
- aliases: accent, highlight color
- related: contrast ratio, color grading
- picture: labeled local mockup. Labeled screen mockup with one accent, drawn locally with PIL.
- id: `accent-color`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO

### 30. contrast ratio

![Contrast ratio](pictures/30-contrast-ratio.jpg)

- meaning: How different in brightness two colors are, written as a number such as 4.5:1, which decides if text is readable.
- when to use: Check it for every text and background pair, especially small text on a phone.
- good: Body text at 4.5:1 or higher against its background.
- bad: Grey text on a grey background, below 4.5:1, hard to read on a phone.
- brief phrase: `color: body text contrast ratio 4.5:1 or higher`
- aliases: contrast
- related: accent color, type hierarchy
- picture: labeled local mockup. Labeled text samples with measured contrast ratios, drawn locally.
- id: `contrast-ratio`
- status: approved. `OK the 30 as is`, 2026-12-09, America/New_York, relayed via MOMO
