# animation and motion glossary

Domain: animation, motion graphics, filmmaking and AI video. 530 terms in 26 categories, each with a plain-English definition and a short note on when to use it.

- source: [@pratishhhhh on X](https://x.com/pratishhhhh/status/2138869198680150369), posted 2027-01-01 00:25 ET; full post text read 2027-01-01 (ET).
- attribution: category names, their order and the listed terms come from the post. The post gives short labels for some terms but no full definitions; the definitions here were written for this shared glossary.
- scope: general reference for any animation, app intro, logo, video, game or film.
- index of all glossaries: [README.md](../README.md)
- related glossaries: [core film and design glossary](../glossary.md), [UI/UX craft glossary](../ui-ux-craft.md), [game-dev glossary](../domains/game-dev.md).

**Filmmaking use (Nolan):** use this file when writing shot lists, planning storyboards or directing live-action, animated or AI-generated scenes. Start with Story & Pre-Production, then use Shot Sizes, Camera Angles, Camera Movement, Lens & Focus, Composition & Staging, Cuts & Transitions, Lighting, Colour and Sound to describe each shot. AI Video Controls and AI Consistency & Quality Checks cover generated footage, and Delivery covers the finished export. The core [film and design glossary](../glossary.md) has pictures for some of these terms. For story structure, see [Pixar's 22 storytelling rules](../../visual-refs/2027-01-01-spartanknightx-pixar-22-rules/index.md) and the [Stone & Parker beat check](../../visual-refs/2027-01-01-stone-parker-but-therefore/index.md).

How to read an entry: **definition** says what the term means. **when to use** says where it applies or what to check. **also known as** lists other names. **see also** links related terms. A repeated concept is defined once, and its later entry links back to the first definition.

Use: pick the few terms that matter for a shot and tie each one to what should happen on screen. Do not paste the whole glossary into one prompt.

Note on The 12 Principles: the post calls the ninth principle "Timing Contrast". The traditional Disney principle is "Timing", which this post lists under Frame Rate & Timing.

## contents

1. [Frame Rate & Timing](#frame-rate--timing): terms 1-25, 25 terms
2. [The 12 Principles](#the-12-principles): terms 26-37, 12 terms
3. [Posing & Acting](#posing--acting): terms 38-59, 22 terms
4. [Keyframes & Curves](#keyframes--curves): terms 60-79, 20 terms
5. [Body Mechanics](#body-mechanics): terms 80-99, 20 terms
6. [Face & Dialogue](#face--dialogue): terms 100-113, 14 terms
7. [2D & Anime Craft](#2d--anime-craft): terms 114-142, 29 terms
8. [Shot Sizes](#shot-sizes): terms 143-157, 15 terms
9. [Camera Angles](#camera-angles): terms 158-173, 16 terms
10. [Camera Movement](#camera-movement): terms 174-201, 28 terms
11. [Lens & Focus](#lens--focus): terms 202-223, 22 terms
12. [Speed & Time Effects](#speed--time-effects): terms 224-239, 16 terms
13. [Composition & Staging](#composition--staging): terms 240-258, 19 terms
14. [Cuts & Transitions](#cuts--transitions): terms 259-284, 26 terms
15. [Lighting](#lighting): terms 285-308, 24 terms
16. [Colour](#colour): terms 309-325, 17 terms
17. [Styles & Media](#styles--media): terms 326-358, 33 terms
18. [FX Animation](#fx-animation): terms 359-378, 20 terms
19. [3D, Rigging & Simulation](#3d-rigging--simulation): terms 379-400, 22 terms
20. [Motion Graphics & Type](#motion-graphics--type): terms 401-417, 17 terms
21. [Rendering, Compositing & Finish](#rendering-compositing--finish): terms 418-438, 21 terms
22. [Sound](#sound): terms 439-451, 13 terms
23. [Story & Pre-Production](#story--pre-production): terms 452-469, 18 terms
24. [AI Video Controls](#ai-video-controls): terms 470-498, 29 terms
25. [AI Consistency & Quality Checks](#ai-consistency--quality-checks): terms 499-520, 22 terms
26. [Delivery](#delivery): terms 521-530, 10 terms

## Frame Rate & Timing

25 terms.

### 1. 24 FPS (Film Standard)

- definition: Showing 24 image frames every second, the traditional frame rate of cinema. Digital video often uses the nearly identical 23.976 FPS.
- when to use: Use for films and animations that should feel cinematic.

### 2. 12 FPS (Hand-Drawn Feel)

- definition: Showing 12 distinct images every second, usually by holding each drawing for two frames in a 24 FPS video.
- when to use: Use when you want movement that visibly feels drawn by hand.
- see also: [8. Animating on 2s](#8-animating-on-2s)

### 3. 8 FPS (Limited Anime)

- definition: Showing 8 distinct images every second, or one new drawing every three frames at 24 FPS.
- when to use: Use for simple anime-style action where only some parts of the character move.
- see also: [9. Animating on 3s](#9-animating-on-3s)

### 4. 6 FPS (Choppy / Storybook)

- definition: Showing 6 distinct images every second, or one new drawing every four frames at 24 FPS. Motion looks distinctly jumpy.
- when to use: Use for illustrated storybooks, paper animation or deliberately rough motion.
- see also: [10. Animating on 4s](#10-animating-on-4s)

### 5. 30 FPS (Broadcast / Social)

- definition: Showing 30 image frames every second. Many television broadcasts use the close equivalent 29.97 FPS.
- when to use: Use for everyday social video, screen recordings and natural-looking app motion.

### 6. 60 FPS (Hyper-Smooth)

- definition: Showing 60 image frames every second, with very little change between one frame and the next, so fast movement looks especially fluid.
- when to use: Use for games, sports and fast interface motion.

### 7. Animating on 1s

- definition: Making a new drawing or pose for every single frame of the video.
- when to use: Use for very fast turns, quick actions or especially fluid movement.

### 8. Animating on 2s

- definition: Holding each drawing or pose for two consecutive frames before showing the next, which gives 12 new drawings per second at 24 FPS.
- when to use: Use as a common default for hand-drawn character animation.
- see also: [2. 12 FPS (Hand-Drawn Feel)](#2-12-fps-hand-drawn-feel)

### 9. Animating on 3s

- definition: Holding each drawing or pose for three consecutive frames, which gives 8 new drawings per second at 24 FPS.
- when to use: Use for slower or stylised actions and to save drawing work.
- see also: [3. 8 FPS (Limited Anime)](#3-8-fps-limited-anime)

### 10. Animating on 4s

- definition: Holding each drawing or pose for four consecutive frames, which gives 6 new drawings per second at 24 FPS.
- when to use: Use for very slow, limited or deliberately jerky movement.
- see also: [4. 6 FPS (Choppy / Storybook)](#4-6-fps-choppy--storybook)

### 11. Mixed Frame Rates (Character on 2s, Camera on 1s)

- definition: Animating different parts of the same shot at different rates, for example changing the character drawing every two frames while the camera moves every frame.
- when to use: Use when you want stylised characters inside a smoothly moving camera shot.

### 12. Frame Modulation

- definition: Changing how many frames each drawing is held during an action, such as switching between ones, twos and threes in the same shot.
- when to use: Use to make fast moments fluid and slow moments more stepped.

### 13. Stepped Animation

- definition: Animation that jumps from one pose to the next and holds each pose in between, with no smooth transition calculated between them.
- when to use: Use for rough pose planning or a stop-motion look.

### 14. Limited Animation

- definition: Animation that moves only a few parts of a scene, reuses drawings and holds many images, such as a still body with a moving mouth.
- when to use: Use for dialogue scenes, anime and stylised productions with less drawing.

### 15. Full Animation

- definition: Animation that creates many new drawings throughout the action, with detailed movement across the whole character and scene.
- when to use: Use for rich feature-style character performances.

### 16. Timing

- definition: How long an action takes, measured in frames or seconds. It tells the viewer about speed, weight and mood.
- when to use: Set the length of each action before refining its details.
- see also: [34. Timing Contrast](#34-timing-contrast)

### 17. Spacing

- definition: How far an object travels between successive frames. Large gaps read as fast movement; small gaps read as slow movement.
- when to use: Use to control acceleration and slowing even when the total duration stays fixed.

### 18. Timing Charts

- definition: Small diagrams that mark where each in-between drawing sits between two key poses.
- when to use: Use to tell another animator exactly how movement should speed up or slow down.

### 19. Exposure Sheet (X-Sheet)

- definition: A table listing, frame by frame, which drawing, background layer, camera action and sound appears at each moment.
- when to use: Use to coordinate drawings, dialogue and camera instructions in 2D production.
- also known as: dope sheet

### 20. Holds

- definition: Keeping the same pose or image unchanged for several frames while the video continues.
- when to use: Use to give the viewer time to read a pose or punctuate an action.

### 21. Moving Holds

- definition: Keeping a character in essentially the same pose while adding tiny movements such as breathing or a slight sway.
- when to use: Use when a character should pause but still feel alive.

### 22. Freeze Frame

- definition: Stopping all movement and showing one frame for an extended time.
- when to use: Use for a dramatic ending, an introduction caption or a comic surprise.

### 23. Beats & Pauses

- definition: A beat is a short unit of action or meaning; a pause is a deliberate moment of stillness or silence between actions.
- when to use: Use to pace dialogue and give reactions or jokes time to land.

### 24. Snappy Timing

- definition: Moving between poses very quickly, often with little travel time and longer holds on the poses themselves.
- when to use: Use for energetic comedy, cartoon action and punchy graphic reveals.

### 25. Pose-to-Pose Snap

- definition: Changing from one clear pose to another in just a few frames, then holding the new pose.
- when to use: Use for sudden reactions and stylised dance or action poses.

## The 12 Principles

12 terms.

### 26. Squash & Stretch

- definition: Compressing or elongating an object to show force and flexibility, while keeping its apparent amount of material roughly constant.
- when to use: Use for bouncing balls, landings, jumps and elastic interface elements.

### 27. Anticipation

- definition: A small movement in the opposite direction that prepares the viewer for a bigger action, such as crouching before a jump.
- when to use: Use before jumps, throws, launches and other sudden actions.

### 28. Staging

- definition: Arranging poses, camera, lighting and action so the main idea of a shot is immediately clear.
- when to use: Use whenever several elements compete for the viewer's attention.

### 29. Straight Ahead vs Pose to Pose

- definition: Straight ahead means animating one frame after another from the start; pose to pose means setting the important poses first and filling the gaps later.
- when to use: Use straight ahead for loose effects like fire, and pose to pose for planned acting.

### 30. Follow-Through & Overlapping Action

- definition: Follow-through is loose parts continuing to move after the main body stops; overlapping action is different parts starting and stopping at different times.
- when to use: Use for hair, tails, clothing and limbs, so a character doesn't move like one rigid block.
- see also: [93. Drag](#93-drag)

### 31. Slow In & Slow Out

- definition: Frames bunch closer together near the start or end of a movement, so the object speeds up gradually or slows gently to a stop.
- when to use: Use for most natural starts and stops. Easing is the usual name in keyframe software.
- see also: [68. Ease In / Ease Out](#68-ease-in--ease-out)

### 32. Arcs

- definition: Most natural movements trace curved paths rather than straight lines, such as a hand swinging through the air.
- when to use: Use for limbs, thrown objects and head turns unless a mechanical look is intended.

### 33. Secondary Action

- definition: A smaller action that supports the main one without distracting from it, such as swinging arms during a walk.
- when to use: Use to add life and personality to a main movement.

### 34. Timing Contrast

- definition: Placing slow movements or long holds next to very fast ones so each feels more pronounced. The post uses this name for the ninth principle, which Disney calls timing.
- when to use: Use to make a sudden strike or comic reveal stand out after a slow build.
- see also: [16. Timing](#16-timing)

### 35. Exaggeration

- definition: Pushing poses, expressions, timing or shapes beyond realistic limits while keeping the action believable within its style.
- when to use: Use to make emotions and actions read clearly, especially in comedy.

### 36. Solid Drawing

- definition: Drawing characters and objects so they look three-dimensional, with consistent volume, perspective and weight from frame to frame.
- when to use: Use to keep a character's shape stable during turns and poses.

### 37. Appeal

- definition: The quality that makes a character or object interesting and pleasant to watch, through clear shapes, expressions and personality.
- when to use: Use when designing any character, including unsympathetic ones, that should hold attention.

## Posing & Acting

22 terms.

### 38. Key Poses

- definition: The main poses that tell the story of an action, such as the start, the high point and the end of a jump.
- when to use: Set these first when planning a performance.
- see also: [115. Genga (Key Animation)](#115-genga-key-animation)

### 39. Golden Pose

- definition: The single strongest pose in an action, the one that best expresses the character's emotion or the meaning of the moment.
- when to use: Use to define and test the main idea of a shot.

### 40. Extremes

- definition: The poses at the farthest point of a movement, such as the highest point of a jump or the lowest point of a crouch.
- when to use: Use to set the range and energy limits of an action.

### 41. Breakdowns

- definition: Important drawings between key poses that describe how the character travels from one to the next, including its path and shape.
- when to use: Use when the straightest route between two key poses would lose the intended motion.

### 42. In-Betweens

- definition: The remaining frames drawn or calculated between keys and breakdowns to complete a continuous movement.
- when to use: Use after the main poses and breakdowns are working.
- also known as: inbetweens, tweens
- see also: [116. Douga (In-Between Animation)](#116-douga-in-between-animation)

### 43. Line of Action

- definition: An imaginary curve running through a pose that shows the direction and energy of the whole body.
- when to use: Use when sketching a pose that needs to read as dynamic.

### 44. Silhouette Test

- definition: Filling a character entirely with one dark colour and checking whether the pose is still readable from its outline.
- when to use: Use to check that limbs don't hide important gestures.

### 45. Contrapposto

- definition: A relaxed standing pose in which most weight rests on one leg, tilting the hips and shoulders in opposite directions.
- when to use: Use for natural standing poses instead of stiff, evenly balanced ones.

### 46. Weight Shift

- definition: Moving the body's weight from one support to another, such as from the left foot to the right.
- when to use: Use before steps, turns and changes of stance.

### 47. Twinning (Avoid Mirrored Poses)

- definition: A pose in which the left and right sides of the body mirror each other. Animators usually avoid it because it looks stiff or unnatural.
- when to use: Check character poses for twinning and vary one side, unless symmetry is a deliberate choice.

### 48. Negative Space in the Pose

- definition: The empty shapes around and between a character's limbs, such as the gap between an arm and the torso.
- when to use: Use to separate limbs from the body and make gestures clearer.
- see also: [246. Negative Space](#246-negative-space)

### 49. Reversal of the Spine

- definition: Bending the spine in one curve and then changing it to the opposite curve during a movement, such as leaning back before swinging forward.
- when to use: Use to add energy to jumps, throws, dances and big reactions.

### 50. Gesture

- definition: A specific movement, often of the hands or head, that expresses an idea or feeling.
- when to use: Use during dialogue and reactions to support what a character means.

### 51. Double Take

- definition: A reaction in which a character glances away from something surprising and then quickly looks back at it.
- when to use: Use for comedy or to show that a character has just realised something unexpected.

### 52. Thought Before Action

- definition: Showing a brief moment in which the character notices or decides something before moving.
- when to use: Use to make a character's actions feel intentional rather than mechanical.

### 53. Eye Leads, Head Follows, Body Last

- definition: A common order for reacting to something: the eyes look first, the head turns next, and the rest of the body follows.
- when to use: Use when a character notices a sound, person or object off to the side.

### 54. Subtext

- definition: What a character really thinks or feels beneath what they say or do, shown through expression, pause or body language.
- when to use: Use when a character is hiding an emotion or saying something insincere.

### 55. Micro-Expressions

- definition: Very small, brief changes in the face that reveal a feeling, such as a slight tightening of the lips.
- when to use: Use in close-ups for subtle or restrained acting.

### 56. Idle Animation

- definition: A repeating or continuous animation played while a character or object is waiting, keeping it from looking frozen.
- when to use: Use for games between player inputs and for quiet moments in a scene.

### 57. Breathing Cycle

- definition: A repeating rise and fall of the chest and shoulders that shows breathing.
- when to use: Use to keep resting or talking characters alive and to show calm, fear or exhaustion.

### 58. Character Attitude Walk

- definition: A walk shaped to express personality or mood, such as a proud strut, a nervous shuffle or a tired trudge.
- when to use: Use to show who a character is or how they feel without dialogue.

### 59. Reference Footage

- definition: Real recorded video of a person, animal or effect that an animator studies to understand movement.
- when to use: Use when planning an unfamiliar action or checking whether a performance looks believable.

## Keyframes & Curves

20 terms.

### 60. Keyframes

- definition: Marked points on a timeline that store a property's value, such as position or rotation, at a specific moment.
- when to use: Set them to define where and when a change happens.

### 61. Blocking

- definition: In animation production, the early stage of placing the main poses and setting their timing before adding smooth detail.
- when to use: Use to approve the action and pace before spending time on polish.
- see also: [254. Blocking (Character Movement)](#254-blocking-character-movement)

### 62. Blocking Plus

- definition: A later blocking stage that adds breakdowns and more detail to the main poses while still allowing easy timing changes.
- when to use: Use to clarify how actions connect before smoothing the animation.

### 63. Splining

- definition: Turning held or stepped poses into smooth motion by calculating curves between the keyframes.
- when to use: Use after blocking is approved.

### 64. Polish Pass

- definition: The final animation pass that fixes small details such as foot contact, arcs, offsets, facial timing and unwanted jitter.
- when to use: Use once the main motion and transitions are working.

### 65. Graph Editor

- definition: A tool that shows animation values as lines on a graph, with time along the horizontal axis.
- when to use: Use to inspect and adjust speed, timing and smoothness.

### 66. Bezier Handles

- definition: Adjustable control points on an animation curve keyframe that change how the curve enters and leaves that point.
- when to use: Use to fine-tune how gradually a movement starts, changes or stops.

### 67. Linear Interpolation

- definition: Calculating values between two keyframes at a constant rate, so every equal span of time produces an equal change.
- when to use: Use for steady mechanical motion, continuous rotation or scrolling.

### 68. Ease In / Ease Out

- definition: Easing means starting slowly and speeding up (ease in), or slowing down before stopping (ease out).
- when to use: Use for most object, camera and interface entrances and exits. See also slow in and slow out.
- also known as: easing
- see also: [31. Slow In & Slow Out](#31-slow-in--slow-out)

### 69. Overshoot & Settle

- definition: An object moves slightly past its destination, then comes back and rests on it.
- when to use: Use for lively stops, pop-ups and objects with momentum.

### 70. Bounce Easing

- definition: Motion that hits an end point and rebounds several times, each rebound smaller than the last.
- when to use: Use for playful landings and objects that appear to drop onto a surface.

### 71. Elastic Easing

- definition: Motion that swings back and forth around its end point like a stretched spring, with each swing getting smaller.
- when to use: Use sparingly for springy, rubber-like effects.

### 72. Back Easing

- definition: Motion that pulls back before starting or goes past the end before returning.
- when to use: Use for a quick, slightly exaggerated entrance or exit.

### 73. Offset Keys

- definition: Shifting the keyframes of one part earlier or later than those of another, so the parts don't all move together.
- when to use: Use to make overlapping parts, rows of letters or groups move in sequence.

### 74. Motion Paths / Motion Trails

- definition: Lines or markers showing the route an object takes through space over time. In an editor, uneven marker spacing also reveals changes in speed.
- when to use: Use to check arcs and spacing, or to show a visible path on screen.
- see also: [235. Echo / Motion Trails](#235-echo--motion-trails)

### 75. Cycles & Loops

- definition: A cycle is a sequence of movements designed to repeat, such as walking; a loop plays a sequence again from the beginning.
- when to use: Use for walks, idles, backgrounds and repeating decorative motion.
- see also: [414. Seamless Loop](#414-seamless-loop); [239. Loop / Boomerang](#239-loop--boomerang)

### 76. Animation Layers

- definition: Separate animation tracks stacked on the same character or object, each controlling some changes without erasing the others.
- when to use: Use to adjust breathing or a gesture while keeping the base movement intact.

### 77. Additive Motion

- definition: Movement added on top of existing animation, such as a small head bob layered over a walk.
- when to use: Use to add variation while reusing a base animation.

### 78. Speed Graph vs Value Graph

- definition: A value graph shows how a property changes over time; a speed graph shows how fast that property is changing.
- when to use: Use the value graph to judge positions and the speed graph to judge sudden changes or uneven pacing.

### 79. Gimbal Lock

- definition: A problem with some three-axis rotation systems in which two rotation axes line up, leaving the object unable to rotate independently in one direction.
- when to use: Watch for it when a 3D object or camera suddenly flips or twists during rotation.

## Body Mechanics

20 terms.

### 80. Bouncing Ball

- definition: A basic animation exercise showing gravity, speed and energy loss: a ball falls faster, squashes on contact and rises a little less after each bounce.
- when to use: Use as a study or reference for anything that falls, hits and rebounds.

### 81. Pendulum

- definition: Movement back and forth around a fixed pivot, fastest at the bottom and slowest at each end, usually shrinking over time as energy is lost.
- when to use: Use for swings, hanging signs, tails and swinging arms.

### 82. Walk Cycle (Contact, Down, Passing, Up)

- definition: A repeating walk built from four poses per step: the foot touches the ground, the body drops onto that foot, the other foot passes the supporting foot, and the body rises again.
- when to use: Use for characters who walk repeatedly.

### 83. Run Cycle

- definition: A repeating running movement in which both feet leave the ground during each stride, unlike a normal walk.
- when to use: Use for chases, exercise and urgent movement.

### 84. Sneak

- definition: Moving slowly and carefully, often crouched, placing each foot gently to avoid noise.
- when to use: Use when a character is trying not to be noticed.

### 85. Jump Cycle

- definition: The sequence of crouching, pushing off, travelling through the air, landing and recovering.
- when to use: Use for characters jumping once or repeatedly.

### 86. Sit to Stand

- definition: The action of leaning forward, shifting weight over the feet and straightening the legs to rise from a seat, or the reverse when sitting.
- when to use: Use for everyday scenes where a character changes posture.

### 87. Lift & Carry

- definition: Picking up an object and moving with it, adjusting posture, speed and effort to show how heavy it is.
- when to use: Use to make the weight of a held object believable.

### 88. Push & Pull

- definition: Applying force to move something away from or toward the body, with the feet braced and the body leaning into or away from the load.
- when to use: Use for opening doors, dragging boxes and moving heavy objects.

### 89. Centre of Gravity

- definition: The point where an object's weight can be treated as balanced. A standing body stays upright when this point lies above its area of support.
- when to use: Use to check poses for balance and to show when a character will tip over.
- also known as: center of mass

### 90. Balance & Counterbalance

- definition: Keeping the body stable by moving one part to offset another, such as spreading the arms when walking on a narrow ledge.
- when to use: Use for unstable footing, heavy loads and reaching movements.

### 91. Weight & Momentum

- definition: Weight is how heavy something appears; momentum is its tendency to keep moving once it is in motion. Heavy objects are usually harder to start and stop.
- when to use: Use to make starts, stops, falls and collisions feel physical.

### 92. Hip Lead

- definition: Movement in which the hips start the action and the chest, shoulders and arms follow a moment later.
- when to use: Use for walks, runs, dances and full-body turns.

### 93. Drag

- definition: The tendency of a loose part to lag behind the part pulling it, such as hair trailing behind a moving head.
- when to use: Use to show speed and flexibility in loose limbs, fabric and accessories.
- see also: [30. Follow-Through & Overlapping Action](#30-follow-through--overlapping-action)

### 94. Successive Breaking of Joints

- definition: A movement that travels through connected joints one after another, such as the shoulder, elbow, wrist and fingers.
- when to use: Use for waves, whips, throws and fluid dance movement.

### 95. Figure-8 Motion

- definition: A repeating path shaped like the number 8, crossing itself between two loops.
- when to use: Use for natural swaying, floating and cycling limb movements.

### 96. Wave Motion

- definition: A sequence of bends that travels along a flexible object from one end to the other.
- when to use: Use for ropes, flags, tails, snakes and water.

### 97. Quadruped Gait

- definition: The pattern of leg movements used by a four-legged animal, such as walking, trotting, cantering or galloping.
- when to use: Use when animating dogs, horses and other four-legged creatures.

### 98. Flight Cycle

- definition: A repeating sequence of wing beats and body movement used to show a creature flying.
- when to use: Use for birds, insects and winged fantasy creatures.

### 99. Foot Planting (No Sliding)

- definition: Keeping each supporting foot fixed in place on the ground until the character lifts it.
- when to use: Use for any walk, run, turn or standing action to prevent unwanted sliding.
- see also: [509. Foot Sliding](#509-foot-sliding)

## Face & Dialogue

14 terms.

### 100. Lip Sync

- definition: Matching mouth movements to spoken words or sung sounds.
- when to use: Use for any character who speaks or sings on screen.
- see also: [496. AI Lip Sync](#496-ai-lip-sync)

### 101. Phonemes / Visemes

- definition: A phoneme is a distinct speech sound; a viseme is a mouth shape used to represent one or more speech sounds.
- when to use: Use to convert a dialogue recording into mouth poses.

### 102. Mouth Chart

- definition: A reference set of mouth shapes, each linked to the sounds it represents, such as closed lips for M, B and P.
- when to use: Use to keep lip sync consistent for a character.

### 103. Jaw First, Lips Second

- definition: An approach to mouth animation that sets the main opening and closing of the jaw before refining the lips.
- when to use: Use when building dialogue animation from broad movement to fine detail.

### 104. Blinks

- definition: Quick closing and reopening of the eyelids. Regular blinking keeps a face alive, and a blink can mark a change of thought.
- when to use: Use for living characters, varying the timing so it doesn't look mechanical.

### 105. Eye Darts (Saccades)

- definition: Very quick jumps of the eyes from one point to another, usually followed by a brief moment when the eyes stay fixed.
- when to use: Use to make a character look like they are thinking or scanning a scene.

### 106. Eyeline

- definition: The direction a character is looking, toward a person or object inside or outside the frame.
- when to use: Use to make sure characters appear to look at the right thing across shots.

### 107. Brow Poses

- definition: Positions and shapes of the eyebrows, such as raised, lowered or pulled together, that help express emotion.
- when to use: Use to clarify surprise, anger, worry and doubt.

### 108. Asymmetry

- definition: Making the two sides of a face or pose slightly different.
- when to use: Use to avoid stiff expressions and add personality.

### 109. Cheek Squash

- definition: The cheeks rising and compressing under the eyes during a big smile or squint.
- when to use: Use for genuine smiles and strong facial expressions.

### 110. Head Accents on Stressed Words

- definition: Small nods or head movements timed to the most emphasised words in a sentence.
- when to use: Use to support dialogue without moving the head constantly.

### 111. Expression Sheet

- definition: A reference page showing the same character with several emotions, such as happy, sad, angry and surprised.
- when to use: Use to keep facial acting consistent across shots.

### 112. Wet Eyes / Catchlights

- definition: The moist, reflective surface of the eyes and the small bright reflections of light sources on them.
- when to use: Use to make eyes look alive and to show where the light comes from.

### 113. Pupil Dilation

- definition: The dark centre of the eye becoming larger or smaller in response to light or emotion.
- when to use: Use subtly in close-ups for fear, surprise or changes in lighting.

## 2D & Anime Craft

29 terms.

### 114. Sakuga

- definition: An anime term for animation itself that fans commonly use for especially impressive, expressive or fluidly animated sequences.
- when to use: Use for standout action or emotional scenes that should show off the animation.

### 115. Genga (Key Animation)

- definition: The Japanese term for the key drawings that establish the main poses and timing of an animated shot.
- when to use: Use when referring to the main animation drawings in an anime production.
- see also: [38. Key Poses](#38-key-poses)

### 116. Douga (In-Between Animation)

- definition: The Japanese term for the drawings made between key drawings, often as clean final lines ready for colouring.
- when to use: Use when referring to in-between work in an anime production.
- see also: [42. In-Betweens](#42-in-betweens)

### 117. Smear Frames

- definition: A distorted drawing, usually stretched across a large distance, shown very briefly to convey fast movement.
- when to use: Use for quick punches, turns and passes between poses.

### 118. Multiples

- definition: A single frame showing several copies of the same body part or object to suggest very rapid movement.
- when to use: Use for flailing arms, fast running legs or comic bursts of speed.

### 119. Impact Frames

- definition: One or a few striking frames at the moment of contact, often using inverted colours, high contrast or distorted shapes.
- when to use: Use to emphasise a punch, crash or explosion.
- see also: [Impact frame](game-dev.md#5-impact-frame) in the game-dev glossary

### 120. Speed Lines

- definition: Streaks drawn across or around a subject to show the direction and speed of movement.
- when to use: Use for fast travel, rushing action and comic emphasis.

### 121. Afterimages

- definition: Faint copies of a moving subject left behind along its recent path.
- when to use: Use to show speed, magic or a lingering trace of movement.

### 122. Itano Circus (Missile Swarm)

- definition: An anime action effect named after animator Ichiro Itano, showing many missiles flying in twisting trails and converging on a target.
- when to use: Use for elaborate aerial battles and swarms of projectiles.

### 123. Obake Frames

- definition: See [117. Smear Frames](#117-smear-frames).
- when to use: Use as another name for hand-drawn distorted frames in very fast anime action.

### 124. Rotoscoping

- definition: Drawing animation by tracing over recorded live-action footage, frame by frame.
- when to use: Use when drawn movement needs to follow the exact motion of real footage.
- see also: [425. Rotoscope Mattes](#425-rotoscope-mattes)

### 125. Onion Skinning

- definition: Showing faint previous and next frames together with the current one while editing.
- when to use: Use to compare neighbouring drawings and keep motion consistent.

### 126. Line Boil

- definition: Slight changes in the outline from frame to frame, making a drawn line appear to wobble or vibrate.
- when to use: Use to give still or slow drawings a handmade, lively texture.

### 127. Line Weight

- definition: The thickness of drawn lines. Thicker lines can show outer contours or shadows, while thinner lines show details.
- when to use: Use to separate forms and add depth to a drawing.

### 128. Clean-Up

- definition: Redrawing rough animation as neat, consistent final lines that follow the character design.
- when to use: Use after the rough motion is approved and before colouring.

### 129. Ink & Paint

- definition: Turning finished line drawings into clean outlines and filling them with colour, traditionally on transparent sheets and now usually digitally.
- when to use: Use for the finishing stage of traditional 2D animation.

### 130. Cel Shading

- definition: Colouring a character or object with flat areas of colour and clearly separated shadows, like a hand-painted animation cell.
- when to use: Use for cartoons, anime and stylised 3D that should look drawn.

### 131. Rough Animation

- definition: Loose early drawings that work out poses and movement without finished details.
- when to use: Use to test acting and timing quickly.

### 132. Pencil Test

- definition: A playback of rough or pencil drawings, or an early digital equivalent, used to check movement before finishing the artwork.
- when to use: Use to review timing and acting before clean-up and colour.

### 133. Animatic

- definition: A timed sequence of storyboard images, often with temporary sound or dialogue, used as an early moving version of a film.
- when to use: Use to test story, pacing and shot length before full animation.

### 134. Bank Animation (Reused Cuts)

- definition: Previously animated footage reused later, such as a recurring transformation or attack sequence.
- when to use: Use for repeated signature actions or to save production work.

### 135. Background Paintings

- definition: Finished artwork of the environment behind the animated characters and foreground objects.
- when to use: Use to establish a place in 2D animation.

### 136. Multiplane Camera

- definition: A camera setup that films several flat artwork layers placed at different distances, so they move at different apparent speeds.
- when to use: Use to create depth in traditional 2D animation.

### 137. Hair & Cloth Flutter

- definition: Small, rapid movements of hair and fabric caused by wind or the character's motion.
- when to use: Use to show a breeze or add life to a held pose.

### 138. Dramatic Still (Postcard Memory)

- definition: A highly finished still image held on screen at a dramatic moment, sometimes with small details still moving. This anime technique is often called a postcard memory.
- when to use: Use for emotional peaks or striking compositions in limited animation.

### 139. Chibi / Super-Deformed

- definition: A cute, simplified version of a character with a very large head, small body and short limbs.
- when to use: Use for comic reactions, playful asides and sticker-style artwork.

### 140. Eye Shine

- definition: Bright highlights or sparkling shapes drawn in the eyes to show excitement, wonder or strong emotion.
- when to use: Use for anime-style reactions and expressive character close-ups.

### 141. Character Turnaround

- definition: A set of drawings or renders showing the same character from the front, side, back and intermediate angles.
- when to use: Use to keep a character's design consistent from every angle.

### 142. Model Sheet

- definition: A reference sheet that records a character's proportions, clothing, colours, expressions and important details.
- when to use: Use throughout production so every artist or shot follows the same design.

## Shot Sizes

15 terms.

### 143. Extreme Wide Shot

- definition: A shot taken from very far away, where the subject appears tiny within a large environment.
- when to use: Use to show vast landscapes, isolation or scale.

### 144. Establishing Shot

- definition: A shot, often wide, that shows where and sometimes when a scene takes place.
- when to use: Use at the beginning of a scene to orient the viewer.

### 145. Wide Shot

- definition: A shot that shows a large part of the environment together with the subject and the space around it.
- when to use: Use to show relationships between characters and their surroundings.

### 146. Full Shot

- definition: A shot that frames a person's entire body from head to feet.
- when to use: Use when a whole-body action, dance or outfit needs to be visible.

### 147. Cowboy Shot

- definition: A shot that frames a person from roughly the middle of the thighs upward, originally wide enough to show a cowboy's holsters.
- when to use: Use for confrontations and scenes where hands near the hips matter.

### 148. Medium Shot

- definition: A shot that shows a person from about the waist upward.
- when to use: Use for conversations and actions that involve the hands and upper body.

### 149. Medium Close-Up

- definition: A shot that frames a person from about the chest upward.
- when to use: Use to connect facial expression with some upper-body gesture.

### 150. Close-Up

- definition: A shot that fills much of the frame with a face or a small object.
- when to use: Use to emphasise emotion or an important detail.

### 151. Extreme Close-Up

- definition: A very tight shot showing only a small detail, such as an eye or fingertip.
- when to use: Use for intense emotion, suspense or tiny details.

### 152. Insert Shot

- definition: A short shot of a detail within the main scene, such as a hand pressing a button.
- when to use: Use to show information the viewer needs to notice.
- see also: [insert shot](../glossary.md#4-insert-shot) in the core film and design glossary

### 153. Macro Shot

- definition: An extremely close view of a tiny subject, making details such as an insect's eye or fabric fibres fill the frame.
- when to use: Use to reveal textures and objects too small to see clearly otherwise.
- see also: [212. Macro Lens](#212-macro-lens)

### 154. Two-Shot

- definition: A shot containing two main subjects, usually two people, in the same frame.
- when to use: Use to show the relationship or interaction between two characters.

### 155. Group Shot

- definition: A shot that includes three or more characters together.
- when to use: Use to show a team, family, crowd or group reaction.

### 156. Over-the-Shoulder

- definition: A shot looking toward one person past the back of another person's shoulder and head.
- when to use: Use for conversations and to connect a character with what they are viewing.

### 157. Cutaway

- definition: A shot that briefly leaves the main action to show something else, such as a detail or another character's reaction.
- when to use: Use to add information, create humour or hide a cut in time.
- see also: [cutaway](../glossary.md#20-cutaway) in the core film and design glossary

## Camera Angles

16 terms.

### 158. Eye Level

- definition: The camera is at the same height as the subject's eyes and looks straight at them.
- when to use: Use for a neutral, natural viewpoint.

### 159. Low Angle

- definition: The camera looks upward at the subject from below.
- when to use: Use to make a subject seem powerful, tall or threatening.

### 160. High Angle

- definition: The camera looks down at the subject from above.
- when to use: Use to make a subject seem small or vulnerable, or to show more of its surroundings.

### 161. Worm's-Eye View

- definition: An extreme low angle looking steeply upward from near the ground.
- when to use: Use for dramatic views of tall buildings, giants or dominant characters.

### 162. Bird's-Eye View

- definition: A view from high above the scene, often looking steeply or directly downward.
- when to use: Use to show the layout of a large area or the movement of many subjects.
- see also: [163. Overhead / Top-Down](#163-overhead--top-down)

### 163. Overhead / Top-Down

- definition: The camera is directly above the subject and points straight down.
- when to use: Use for tabletops, maps, choreography and graphic compositions.
- see also: [162. Bird's-Eye View](#162-birds-eye-view)

### 164. Dutch Angle

- definition: The camera is tilted sideways so the horizon and vertical lines appear diagonal.
- when to use: Use for unease, confusion or a stylised energetic moment.
- also known as: canted angle

### 165. Ground Level

- definition: The camera is placed at or very near the ground.
- when to use: Use to emphasise footsteps, small creatures or objects close to the floor.

### 166. Hip Level

- definition: The camera is positioned around the subject's waist height.
- when to use: Use for hands, clothing and actions around the waist, or a slightly lowered viewpoint.

### 167. Point of View (POV)

- definition: A shot showing what a particular character sees.
- when to use: Use to let the viewer share a character's perspective.
- see also: [168. First-Person](#168-first-person)

### 168. First-Person

- definition: A view presented as if through the viewer's or character's own eyes, often showing their hands entering the frame.
- when to use: Use for immersive scenes, games and actions experienced directly by the audience.
- see also: [167. Point of View (POV)](#167-point-of-view-pov)

### 169. Third-Person Follow

- definition: The camera stays outside and usually behind a character while following them.
- when to use: Use for games and scenes where the viewer travels with a visible character.

### 170. Profile

- definition: A view of the subject directly from the side.
- when to use: Use to show a clear outline or walking, running and travelling across the frame.

### 171. Three-Quarter View

- definition: A view between the front and the side, showing both the front and one side of the subject.
- when to use: Use for characters and products because it shows facial features and depth together.

### 172. Isometric

- definition: A parallel view in which lines that are parallel in the scene stay parallel on screen, with three main axes spaced 120 degrees apart. Distances along those axes are drawn at the same scale.
- when to use: Use for maps, rooms, technical diagrams and stylised game worlds.
- see also: [355. Isometric Animation](#355-isometric-animation)

### 173. Reverse Angle

- definition: A shot taken from roughly the opposite direction, showing the other side of a conversation or scene.
- when to use: Use to switch between two people talking or looking at each other.

## Camera Movement

28 terms.

### 174. Static / Locked-Off

- definition: The camera does not move at all during the shot.
- when to use: Use when the action inside the frame should provide all the movement.
- also known as: locked-off shot
- see also: [locked-off shot](../glossary.md#9-locked-off-shot) in the core film and design glossary

### 175. Pan

- definition: The camera rotates horizontally to the left or right while staying in the same place.
- when to use: Use to reveal a wide scene or follow a subject moving sideways.

### 176. Tilt

- definition: The camera rotates vertically up or down while staying in the same place.
- when to use: Use to reveal something tall or to move attention between high and low parts of a scene.
- see also: [tilt](../glossary.md#7-tilt) in the core film and design glossary

### 177. Whip Pan

- definition: A very fast horizontal turn of the camera that blurs the image heavily.
- when to use: Use for sudden changes of attention or energetic cuts.
- see also: [269. Whip-Pan Transition](#269-whip-pan-transition)

### 178. Push-In

- definition: The camera moves closer to the subject.
- when to use: Use to increase emphasis, intimacy or tension.
- see also: [push-in](../glossary.md#6-push-in) in the core film and design glossary

### 179. Pull-Out

- definition: The camera moves away from the subject, revealing more of the surroundings.
- when to use: Use for reveals, endings or to show how a subject relates to its environment.

### 180. Dolly

- definition: A wheeled support that carries the camera smoothly, or the movement made with it, commonly forward or backward.
- when to use: Use when the camera should physically travel through the scene rather than zoom.

### 181. Truck / Tracking Shot

- definition: A truck moves the camera sideways left or right; a tracking shot travels alongside or behind a moving subject.
- when to use: Use to move with a walking character or reveal a scene sideways.
- see also: [tracking shot](../glossary.md#8-tracking-shot) in the core film and design glossary

### 182. Pedestal

- definition: The entire camera moves straight up or down without tilting.
- when to use: Use to change camera height while keeping the same viewing direction.

### 183. Crane / Jib

- definition: The camera is mounted on a long arm that can raise, lower and sweep it through a large space. A jib is generally a smaller version.
- when to use: Use for sweeping reveals and moves from a close subject to a high wide view.

### 184. Orbit / Arc Shot

- definition: The camera travels along a curved path around the subject while keeping the subject in view.
- when to use: Use to show a character or object from several sides.

### 185. 360 Rotation

- definition: The camera or subject turns through a complete circle.
- when to use: Specify whether the camera circles the subject or the subject itself spins. Use for a complete reveal of a design.

### 186. Dolly Zoom (Vertigo Effect)

- definition: The camera moves toward or away from the subject while the lens zooms the opposite way, keeping the subject about the same size as the background appears to stretch or compress.
- when to use: Use for shock, realisation or disorientation.

### 187. Crash Zoom

- definition: An extremely fast zoom that abruptly enlarges the subject.
- when to use: Use for surprise, comedy or sudden emphasis.
- see also: [188. Snap Zoom](#188-snap-zoom)

### 188. Snap Zoom

- definition: A rapid zoom that lands quickly on a subject or detail, closely related to a crash zoom.
- when to use: Use to snap attention to a reaction or important object.
- see also: [187. Crash Zoom](#187-crash-zoom)

### 189. Handheld

- definition: The camera is held by an operator, producing small natural movements and shakes.
- when to use: Use for a documentary feel, urgency or intimacy.

### 190. Steadicam

- definition: A body-worn camera support that smooths out most of the operator's footsteps and shakes while allowing free movement.
- when to use: Use for long moving shots through spaces and alongside characters.

### 191. Gimbal Glide

- definition: A very smooth camera movement made with a motorised stabiliser that keeps the camera level.
- when to use: Use for flowing travel shots with little shake.

### 192. FPV Drone

- definition: A fast, highly manoeuvrable drone view, named after first-person view, that can dive, bank and pass through narrow spaces.
- when to use: Use for energetic flights through environments.

### 193. Fly-Through

- definition: The camera travels forward through an opening, environment or object.
- when to use: Use to move from one space into another or enter a graphic world.

### 194. Leading Shot

- definition: The camera moves backward in front of a subject and looks at the subject as it approaches.
- when to use: Use to show a character's face while they walk or run.

### 195. Follow Shot

- definition: The camera travels with a moving subject, commonly from behind.
- when to use: Use to stay with a character as they enter or cross a space.

### 196. SnorriCam (Body-Mounted)

- definition: A camera attached to a rig worn by a character and pointed at them, so the character stays fixed in the frame while the background moves.
- when to use: Use for dizziness, panic or an intense subjective feeling.

### 197. Robo Arm

- definition: A programmable mechanical arm that moves a camera along a precise, repeatable path.
- when to use: Use for complex product shots or camera moves that must be repeated exactly.

### 198. Roll

- definition: The camera rotates around the axis pointing through its lens, turning the horizon diagonally or upside down.
- when to use: Use for disorientation, action or a stylised transition.

### 199. Camera Shake

- definition: A sudden or continuous vibration of the camera image.
- when to use: Use for impacts, explosions, earthquakes or tense action.
- see also: [Screen shake / trauma](game-dev.md#6-screen-shake--trauma) in the game-dev glossary

### 200. Parallax

- definition: Nearby objects appear to move farther across the screen than distant objects when the camera changes position.
- when to use: Use to create a sense of depth between layers.

### 201. One-Take / Oner

- definition: A sequence presented as one continuous shot without visible cuts.
- when to use: Use to keep the viewer immersed and connect several actions in continuous time.

## Lens & Focus

22 terms.

### 202. Focal Length

- definition: A lens measurement in millimetres that determines how wide or narrow the view is on a given sensor. View comparisons below assume a full-frame 35mm camera.
- when to use: Specify a focal length to control framing and the apparent compression of a shot.

### 203. 14mm Ultra-Wide

- definition: A very wide focal length that captures a huge area, making nearby objects look large and distant ones look far away.
- when to use: Use for dramatic interiors, expansive environments and exaggerated perspective.

### 204. 24mm Wide

- definition: A wide focal length that includes a lot of the surroundings and makes foreground-to-background distances feel pronounced.
- when to use: Use for interiors, action and scenes where the environment matters.

### 205. 35mm

- definition: A moderately wide focal length that shows the subject together with some of its surroundings.
- when to use: Use for documentary-style scenes and medium shots with context.

### 206. 50mm Natural

- definition: A standard focal length with a moderate field of view and relatively unremarkable perspective, often described as natural.
- when to use: Use for neutral dialogue, products and everyday scenes.

### 207. 85mm Portrait

- definition: A short telephoto focal length commonly used for portraits, giving flattering facial proportions when the camera is placed farther back.
- when to use: Use for close-ups of faces and subjects separated from the background.

### 208. 135mm+ Telephoto Compression

- definition: Long lenses magnify distant subjects. To keep the same subject framing, the camera moves farther away, which makes the background appear larger and closer to the subject.
- when to use: Use for compressed cityscapes, sports and distant observation.

### 209. Fisheye

- definition: An ultra-wide lens that strongly bends straight lines into curves, often creating a rounded view.
- when to use: Use for distorted comic views, skate videos and surreal scenes.

### 210. Anamorphic

- definition: A lens or lens effect associated with wide cinematic images, often with oval blurred highlights and horizontal lens flares.
- when to use: Use for a widescreen cinematic look.

### 211. Tilt-Shift (Miniature)

- definition: A lens that can tilt its focus plane or shift its image to correct perspective. A narrow tilted focus band can make a real scene look like a miniature model.
- when to use: Use for miniature-like city views or architectural images with corrected vertical lines.

### 212. Macro Lens

- definition: A lens designed to focus very closely on small subjects and reproduce them at or near life size on the camera sensor.
- when to use: Use for tiny product details, textures and nature.
- see also: [153. Macro Shot](#153-macro-shot)

### 213. Probe Lens

- definition: A long, thin lens that can be placed inside narrow spaces or very close to small objects, usually giving a wide view with deep focus.
- when to use: Use for travelling through miniature spaces and close product shots.

### 214. Shallow Depth of Field

- definition: Only a narrow range of distances appears sharp, while objects nearer or farther than that range are blurred.
- when to use: Use to isolate a subject from its background.

### 215. Deep Focus

- definition: Objects near the camera and far from it all appear reasonably sharp at the same time.
- when to use: Use when action in several parts of the scene needs to remain readable.

### 216. Rack Focus

- definition: Changing which distance is sharp during a shot, moving attention from one subject to another.
- when to use: Use to reveal a subject or shift attention without cutting.
- see also: [rack focus](../glossary.md#12-rack-focus) in the core film and design glossary

### 217. Split Diopter

- definition: A partial lens placed over half of the camera lens, making a near subject and a far subject sharp at the same time, often with a visible blurred divide.
- when to use: Use for stylised compositions with two important subjects at different depths.

### 218. Bokeh

- definition: The visual quality of out-of-focus areas, especially the shape and softness of blurred points of light.
- when to use: Use for soft backgrounds with city lights or decorative highlights.
- see also: [bokeh](../glossary.md#13-bokeh) in the core film and design glossary

### 219. Lens Flare

- definition: Bright streaks, rings or spots caused by strong light reflecting inside a lens.
- when to use: Use sparingly to suggest a bright light source aimed toward the camera.
- see also: [Lens flare](game-dev.md#252-lens-flare) in the game-dev glossary

### 220. Lens Breathing

- definition: A slight change in framing that happens when the lens changes focus.
- when to use: Use subtly for a realistic lens feel, or avoid it when framing must stay exact.

### 221. Shutter Angle (180°)

- definition: The shutter angle describes how long each frame is exposed. At 180 degrees, exposure lasts half of each frame's time, such as 1/48 second at 24 FPS, giving natural motion blur.
- when to use: Use as the usual starting point for cinematic movement.

### 222. Motion Blur

- definition: The streaking of moving objects or the whole image because movement occurs while a frame is being exposed.
- when to use: Use to make fast movement look natural and smooth.
- see also: [Motion blur](game-dev.md#250-motion-blur) in the game-dev glossary

### 223. Forced Perspective

- definition: Placing or sizing objects and the camera so they appear larger, smaller, nearer or farther than they really are.
- when to use: Use for visual tricks, such as a nearby hand appearing to hold a distant building.

## Speed & Time Effects

16 terms.

### 224. Burst Shot

- definition: A rapid series of separate images captured or shown in quick succession, like a camera taking many photos.
- when to use: Use for freeze-like photo sequences, montages or staccato action.

### 225. Speed Ramp

- definition: Changing playback speed during a single shot, such as moving from normal speed into slow motion and back.
- when to use: Use to emphasise one moment within an action.

### 226. Slow Motion

- definition: Playing action more slowly than it happened, often using footage captured at a higher frame rate.
- when to use: Use to show detail, grace or drama in a fast event.

### 227. Fast Motion

- definition: Playing action faster than it happened.
- when to use: Use for comedy, urgency or shortening a routine activity.

### 228. Bullet Time

- definition: The camera moves around a subject while the subject's action is frozen or moves extremely slowly.
- when to use: Use for dramatic action moments viewed from multiple angles.

### 229. Time Freeze

- definition: Everything in the scene stops, or nearly everything stops, while one element such as a character or the camera may continue to move.
- when to use: Use for supernatural moments or to highlight a single detail.

### 230. Hit Stop

- definition: A very brief pause in movement at the moment of impact.
- when to use: Use for punches, collisions and satisfying game or interface feedback.
- also known as: hitstop, hit freeze
- see also: [Hitstop](game-dev.md#4-hitstop) in the game-dev glossary

### 231. Timelapse

- definition: Capturing images at long intervals and playing them back at normal speed, compressing minutes or hours into seconds.
- when to use: Use for sunsets, crowds, construction or growing plants.

### 232. Hyperlapse

- definition: A timelapse in which the camera also moves through the environment between captures.
- when to use: Use to show a journey through a city or landscape in compressed time.

### 233. Reverse Motion

- definition: Playing recorded or animated movement backward.
- when to use: Use for undoing actions, magical reassembly or surreal effects.

### 234. Step Printing

- definition: Repeating selected frames to hold them longer, creating slowed or choppy movement.
- when to use: Use for a stylised, slightly stuttering slow-motion effect.

### 235. Echo / Motion Trails

- definition: See [121. Afterimages](#121-afterimages).
- when to use: Use here for repeated fading copies that follow a moving subject over time.
- see also: [74. Motion Paths / Motion Trails](#74-motion-paths--motion-trails)

### 236. Stutter Frames

- definition: Repeating or dropping frames so movement advances in uneven or deliberate jumps.
- when to use: Use for glitches, nervous energy or a stylised mechanical rhythm.

### 237. Long Exposure / Light Painting

- definition: Keeping the shutter open for a long time so moving lights leave continuous bright streaks.
- when to use: Use for traffic trails, stars or drawing shapes with a moving light.

### 238. Strobe / Stroboscopic Motion

- definition: Showing movement through brief, regular flashes or separated snapshots, so continuous motion appears as a series of distinct positions.
- when to use: Use sparingly for rhythmic dance or action effects; flashing can be uncomfortable for some viewers.

### 239. Loop / Boomerang

- definition: A loop repeats a clip from the beginning; a boomerang plays a clip forward and then backward repeatedly.
- when to use: Use for short repeating social clips and seamless backgrounds.
- see also: [75. Cycles & Loops](#75-cycles--loops)

## Composition & Staging

19 terms.

### 240. Rule of Thirds

- definition: Dividing the frame into three equal parts horizontally and vertically, then placing important elements along those lines or where they cross.
- when to use: Use for a balanced composition that places the subject off-centre.
- see also: [rule of thirds](../glossary.md#5-rule-of-thirds) in the core film and design glossary

### 241. Centre Framing

- definition: Placing the main subject in the middle of the frame.
- when to use: Use for direct attention, portraits, logos and formal compositions.

### 242. Symmetry

- definition: Arranging the frame so one side mirrors the other, or nearly does.
- when to use: Use for order, control, formality or an intentionally uncanny stillness.

### 243. Leading Lines

- definition: Lines within the scene, such as roads, rails or shadows, that guide the eye toward a subject.
- when to use: Use to direct attention through a complex image.

### 244. Frame Within a Frame

- definition: Using an element such as a doorway, window or arch to surround the subject inside the main image.
- when to use: Use to add depth or make the viewer feel as if they are looking into a space.

### 245. Foreground, Midground, Background

- definition: The three depth areas of a scene: the closest objects, the main area in the middle where action often happens, and the distant scenery.
- when to use: Use to organise a scene and make its depth readable.

### 246. Negative Space

- definition: The relatively empty area around or between subjects.
- when to use: Use to give a subject room, create a feeling of isolation or leave space for text.
- also known as: whitespace
- see also: [48. Negative Space in the Pose](#48-negative-space-in-the-pose); [whitespace](../glossary.md#28-whitespace) in the core film and design glossary

### 247. Headroom

- definition: The space between the top of a subject's head and the top edge of the frame.
- when to use: Adjust it to keep a person comfortably framed or to create a deliberately tight or spacious shot.

### 248. Lead Room / Nose Room

- definition: The open space left in front of a subject in the direction they are looking or moving.
- when to use: Use for most moving or looking characters; reducing it can create tension.

### 249. Depth Layering

- definition: Arranging scene elements at several distances from the camera and separating them through size, overlap, focus or colour.
- when to use: Use to make a flat image feel three-dimensional.

### 250. Overlap

- definition: Placing one object partly in front of another so it hides part of it.
- when to use: Use to show clearly which object is closer to the camera.

### 251. Clear Focal Point

- definition: One main place in the image that attracts the viewer's attention.
- when to use: Use so the viewer immediately knows where to look.

### 252. Visual Hierarchy

- definition: Arranging elements by size, contrast, colour and position so the viewer reads them in order of importance.
- when to use: Use for titles, interface scenes and any image with several pieces of information.
- see also: [Visual hierarchy](game-dev.md#81-visual-hierarchy) in the game-dev glossary

### 253. Scale Contrast

- definition: Placing very large and very small things together to emphasise the difference in their size.
- when to use: Use to show grandeur, vulnerability or comic size differences.

### 254. Blocking (Character Movement)

- definition: Planning where actors or characters stand and how they move within a scene, in relation to each other and the camera.
- when to use: Use when planning a scene with dialogue or several interacting characters. Compare with [61. Blocking](#61-blocking) in animation production.
- see also: [61. Blocking](#61-blocking)

### 255. Entrances & Exits

- definition: The moments when a character or object comes into the frame or leaves it.
- when to use: Use to plan where movement starts and ends and to keep movement consistent across shots.

### 256. Tangents (Avoid)

- definition: Distracting visual touches where the edges of two unrelated objects just meet or line up, such as a pole appearing to grow out of someone's head.
- when to use: Check compositions for these accidental alignments and separate the shapes.

### 257. Aspect Ratio (16:9, 9:16, 1:1, 2.39:1)

- definition: The proportion of an image's width to its height: 16:9 is standard widescreen, 9:16 is vertical phone video, 1:1 is square, and 2.39:1 is a wide cinema format.
- when to use: Choose it before composing shots so important content fits the intended screen.

### 258. Safe Zones for Captions & UI

- definition: Areas of the frame where important content remains visible without being cropped or covered by captions, buttons or app controls.
- when to use: Use when placing titles, faces and logos, especially in vertical social video.

## Cuts & Transitions

26 terms.

### 259. Hard Cut

- definition: An instant change from one shot to another with no transition effect.
- when to use: Use as the default way to join shots.

### 260. Match Cut

- definition: A cut between two shots that share a similar shape, composition, colour or movement.
- when to use: Use to connect different times or places through a visual similarity.
- see also: [match cut](../glossary.md#19-match-cut) in the core film and design glossary

### 261. Match on Action

- definition: Cutting between two views during a continuous action, such as a person starting to sit in one shot and finishing in another.
- when to use: Use to make a change of camera angle feel smooth.

### 262. Jump Cut

- definition: A cut that removes part of the same continuous shot, making the subject appear to jump forward in time.
- when to use: Use to shorten speech or create a quick, energetic rhythm.

### 263. Smash Cut

- definition: An abrupt cut between two very different images or sounds, such as a loud action suddenly followed by a quiet scene.
- when to use: Use for shock, comedy or a strong change of mood.

### 264. Cross-Cut

- definition: Alternating between two or more scenes, usually to show that they happen at the same time.
- when to use: Use for chases, parallel actions and building suspense.

### 265. J-Cut

- definition: An edit in which the sound of the next shot begins before its picture appears.
- when to use: Use to introduce the next scene naturally or lead the viewer into it.

### 266. L-Cut

- definition: An edit in which the sound of the previous shot continues after the picture changes to the next shot.
- when to use: Use to show a reaction while someone is still speaking.

### 267. Cut on Beat

- definition: Changing shots in time with musical beats.
- when to use: Use for music videos, montages and rhythmic logo animation.

### 268. Invisible Cut

- definition: A cut hidden by movement, an object covering the lens, darkness or digital effects, so separate shots appear continuous.
- when to use: Use to combine several shots into an apparently continuous take.

### 269. Whip-Pan Transition

- definition: A transition that joins two shots through a very fast, blurred horizontal camera movement.
- when to use: Use sparingly for energetic changes between locations.
- see also: [177. Whip Pan](#177-whip-pan)

### 270. Crossfade / Dissolve

- definition: One shot gradually becomes transparent while the next shot becomes visible, with both briefly overlapping.
- when to use: Use for a gentle change of scene or the passage of time.

### 271. Fade to Black

- definition: The image gradually darkens until the screen is completely black.
- when to use: Use to end a film or mark the end of a major section.

### 272. Wipe

- definition: The next shot replaces the previous one along a moving edge that travels across the frame.
- when to use: Use for a clear, stylised change between scenes.

### 273. Iris In / Iris Out

- definition: A circular opening expands to reveal a scene, or shrinks around a subject until the screen is dark.
- when to use: Use for a classic cartoon or silent-film opening or ending.

### 274. Morph

- definition: One image or shape gradually changes into a different image or shape.
- when to use: Use for transformations and creative transitions between related subjects.
- see also: [408. Morphing Shapes](#408-morphing-shapes)

### 275. Object Wipe

- definition: An object passes close to the camera and covers the frame, hiding the change to another shot.
- when to use: Use for a transition that feels part of the scene.

### 276. Zoom Transition

- definition: The camera rapidly zooms into a detail, which becomes or leads into the next shot.
- when to use: Use to move quickly from one scene into another.

### 277. Ink / Paint Transition

- definition: Spreading ink or painted strokes cover the screen and reveal the next scene.
- when to use: Use for illustrated, hand-painted or artistic transitions.

### 278. Montage

- definition: A sequence of short shots edited together to compress time or build an idea or feeling.
- when to use: Use to show training, travel, a process or the passing of days.
- see also: [montage](../glossary.md#18-montage) in the core film and design glossary

### 279. Shot / Reverse Shot

- definition: Alternating between shots of two subjects facing each other, usually during a conversation.
- when to use: Use for dialogue and exchanges of looks.

### 280. 180-Degree Rule

- definition: Keeping the camera on the same side of an imaginary line between two subjects, so their left and right positions stay consistent.
- when to use: Use to keep viewers oriented during conversations and action.

### 281. 30-Degree Rule

- definition: When cutting between two shots of the same subject, changing the camera angle by at least about 30 degrees, or changing the shot size clearly, to avoid an awkward jump.
- when to use: Use when cutting between similar views of one subject.

### 282. Screen Direction

- definition: The direction a subject faces or moves within the frame, such as left to right.
- when to use: Keep it consistent across cuts unless a change is intended and clearly shown.

### 283. Eyeline Match

- definition: A cut from a character looking at something to a shot of what they are looking at.
- when to use: Use to connect a character with an object or person they notice.

### 284. Cutting Rhythm

- definition: The pattern of shot lengths and cuts over time, from long, calm shots to short, rapid ones.
- when to use: Use to control pace and match the emotion or music of a sequence.

## Lighting

24 terms.

### 285. Key Light

- definition: The main light illuminating the subject, usually determining the direction of its strongest shadows.
- when to use: Set it first to establish where the scene's light comes from.

### 286. Fill Light

- definition: A secondary light that softens the shadows created by the key light.
- when to use: Use to control contrast and keep details visible in darker areas.

### 287. Rim Light / Backlight

- definition: Light coming from behind or behind the side of a subject, often creating a bright outline around its edges.
- when to use: Use to separate the subject from the background.

### 288. Three-Point Lighting

- definition: A lighting setup combining a key light, a fill light and a backlight.
- when to use: Use as a starting point for portraits and character scenes.

### 289. High Key

- definition: Bright lighting with soft shadows and mostly light tones.
- when to use: Use for cheerful, clean or gentle scenes.

### 290. Low Key

- definition: Dark lighting dominated by deep shadows and strong contrast.
- when to use: Use for mystery, suspense and dramatic moods.

### 291. Chiaroscuro

- definition: Strong contrast between bright areas and deep darkness, used to shape forms dramatically, as in some classical paintings.
- when to use: Use for painterly portraits and intense dramatic scenes.

### 292. Rembrandt Lighting

- definition: A portrait lighting pattern with a small triangle of light on the cheek on the shadow side of the face.
- when to use: Use for thoughtful or dramatic character portraits.

### 293. Silhouette Lighting

- definition: Lighting the background so the subject appears as a dark shape with little or no detail.
- when to use: Use for mysterious reveals and strong graphic shapes.

### 294. Golden Hour

- definition: The period shortly after sunrise or before sunset, when sunlight is warm, low and relatively soft, casting long shadows.
- when to use: Use for warm, nostalgic or romantic outdoor scenes.
- see also: [golden hour](../glossary.md#15-golden-hour) in the core film and design glossary

### 295. Blue Hour

- definition: The twilight period before sunrise or after sunset when the sun is below the horizon and the sky has a deep blue colour.
- when to use: Use for calm, melancholy or quiet city scenes.

### 296. Moonlight

- definition: Cool, dim light suggesting the moon. In films it is often brighter and bluer than actual moonlight so the scene remains visible.
- when to use: Use for outdoor night scenes.

### 297. Overcast Soft Light

- definition: Diffuse light spread by clouds, producing few hard shadows.
- when to use: Use for neutral, subdued or gloomy daytime scenes.

### 298. Hard Light

- definition: Light from a small or direct source that creates sharp-edged, well-defined shadows.
- when to use: Use for strong drama, midday sun or graphic patterns.

### 299. Practical Lights

- definition: Light sources visible within the scene itself, such as lamps, candles, screens or streetlights.
- when to use: Use to make the lighting feel motivated by objects in the environment.

### 300. Neon

- definition: Bright, strongly coloured artificial light resembling neon signs.
- when to use: Use for nightlife, futuristic settings and vivid stylised scenes.

### 301. Volumetric Light / God Rays

- definition: Visible beams of light caused by light scattering through fog, dust or smoke.
- when to use: Use for sunlight through windows or trees, and for atmospheric depth.

### 302. Dappled Light (Gobo)

- definition: Broken patterns of light and shadow, such as sunlight through leaves. A gobo is a shaped screen or stencil placed in front of a light to create such patterns.
- when to use: Use to add texture and suggest nearby objects outside the frame.

### 303. Underlighting

- definition: Light coming from below the subject, casting shadows upward.
- when to use: Use for horror, suspense or a face lit by a campfire or screen.

### 304. Bounce Light

- definition: Light reflected from a surface such as a wall, ceiling or reflector, usually making it softer.
- when to use: Use for gentle, natural-looking fill.

### 305. Flicker

- definition: Irregular or repeated changes in light brightness.
- when to use: Use for candles, fire, faulty lamps and unsettling scenes.

### 306. Light Sweep

- definition: A band of light or a highlight that travels across a surface over time.
- when to use: Use to reveal the shape or finish of a logo or product.

### 307. Two-Tone Shadow

- definition: Shading that divides a surface into two main tones, one lit and one in shadow, with a clear boundary.
- when to use: Use for graphic, cel-shaded or screen-printed looks.

### 308. Colour Temperature

- definition: A description of how warm or cool white light appears, measured in kelvin. Lower values such as candlelight look orange; higher values such as shade look blue.
- when to use: Use to describe and balance warm and cool lighting.

## Colour

17 terms.

### 309. Colour Script

- definition: A series of small colour images showing how the palette changes through an entire story.
- when to use: Use during planning to track mood and colour across scenes.
- see also: [467. Colour Keys](#467-colour-keys)

### 310. Limited Palette

- definition: Using only a small set of colours throughout an image or piece.
- when to use: Use for a cohesive, recognisable visual style.

### 311. Complementary Colours

- definition: Colours opposite each other on a traditional colour wheel, such as blue and orange or red and green.
- when to use: Use to create strong contrast between a subject and its surroundings.

### 312. Analogous Colours

- definition: Colours next to each other on the colour wheel, such as blue, blue-green and green.
- when to use: Use for a calm, harmonious palette.

### 313. Triadic Palette

- definition: Three colours spaced evenly around the colour wheel, such as red, yellow and blue.
- when to use: Use for a varied, lively palette that still feels organised.

### 314. Warm vs Cool Contrast

- definition: Placing warm colours such as orange and red against cool colours such as blue to separate subjects or suggest mood.
- when to use: Use to distinguish foreground from background or two opposing characters.

### 315. Saturation Control

- definition: Adjusting how intense or muted colours are. Highly saturated colours look vivid; low-saturation colours look closer to grey.
- when to use: Use to guide attention or make a scene feel energetic or subdued.

### 316. Value Structure

- definition: The arrangement of light and dark areas in an image, ignoring colour differences.
- when to use: Check it in greyscale to see whether the subject separates clearly from the background.

### 317. Colour as Emotion

- definition: Choosing colours to support a feeling or story meaning, such as muted blue for loneliness.
- when to use: Use consistently so colour changes help communicate the story.

### 318. Accent Colour

- definition: A colour used in a small area to stand out from the dominant palette.
- when to use: Use to draw attention to one object, action or detail.
- see also: [accent color](../glossary.md#29-accent-color) in the core film and design glossary

### 319. Teal & Orange

- definition: A colour combination pairing blue-green tones, often in shadows and backgrounds, with orange tones, often in skin and warm lights.
- when to use: Use when a warm subject should contrast with a cool environment.

### 320. Pastel

- definition: Light, soft colours with relatively low intensity, such as pale pink, mint and powder blue.
- when to use: Use for gentle, airy or nostalgic scenes.

### 321. Monochrome

- definition: Using variations of a single colour, or an image made only of shades such as black, white and grey.
- when to use: Use for a unified, restrained or classic look.

### 322. Duotone

- definition: An image made primarily from two colours, with one usually representing darker areas and the other lighter areas.
- when to use: Use for posters, graphic treatments and stylised photography.

### 323. Colour Grading

- definition: Adjusting the colours, contrast and tones of finished footage to create a consistent look or mood.
- when to use: Use near the end of production to unify shots.
- see also: [color grading](../glossary.md#17-color-grading) in the core film and design glossary

### 324. LUT

- definition: A lookup table: a file that maps input colours to new colours, used to apply a colour conversion or a repeatable visual look.
- when to use: Use to preview or apply a consistent grade across several shots.

### 325. Film Emulation

- definition: Processing digital images to resemble the colours, contrast, grain and highlight behaviour of photographic film.
- when to use: Use for a specific analogue film look.

## Styles & Media

33 terms.

### 326. Traditional Hand-Drawn

- definition: Animation in which individual frames are drawn one by one, on paper or digitally.
- when to use: Use for expressive, line-based character animation.

### 327. 2D Vector / Rigged Cut-Out

- definition: Flat digital artwork made from scalable shapes, often divided into parts controlled by joints so the parts can move without redrawing every frame.
- when to use: Use for clean graphic characters and reusable animation.

### 328. 3D CGI

- definition: Computer-generated images built from three-dimensional models that can be viewed and lit from different angles.
- when to use: Use for objects, environments and cameras that need real spatial depth.

### 329. 2.5D

- definition: A combination of flat artwork and limited depth, such as layered illustrations placed at different distances in a 3D scene.
- when to use: Use to add camera movement and depth to illustrations.
- see also: [412. 2.5D Camera](#412-25d-camera)

### 330. Toon-Shaded 3D

- definition: Three-dimensional models rendered to look like cartoons, often with flat shading and outlines.
- when to use: Use for anime-style or comic looks with the freedom of a 3D camera.

### 331. 3D with 2D Overlays

- definition: A three-dimensional scene combined with flat drawn elements, such as hand-drawn effects or textures.
- when to use: Use to add illustrated detail to a 3D world.

### 332. Stop Motion

- definition: Animation made by photographing physical objects, moving them slightly between photos and playing the photos in sequence.
- when to use: Use for a tactile, handmade look.

### 333. Claymation

- definition: Stop motion using figures and objects made from modelling clay or similar soft material.
- when to use: Use for playful characters and objects that squash, bend or change shape.

### 334. Puppet Animation

- definition: Animating a physical puppet with movable joints, usually frame by frame in stop motion.
- when to use: Use for characters made from fabric, wood or sculpted materials.

### 335. Paper Cut-Out

- definition: Animation using flat pieces of paper or images that look like paper, moved or replaced frame by frame.
- when to use: Use for storybook and craft-style visuals.

### 336. Pixilation

- definition: Stop motion using real people or live-action subjects, photographed in successive poses.
- when to use: Use for surreal live-action movement.

### 337. Sand Animation

- definition: Creating and changing images by moving sand across a lit surface while recording.
- when to use: Use for fluid transformations and textured storytelling.

### 338. Paint on Glass

- definition: Painting and repainting images on a glass surface, capturing each small change.
- when to use: Use for expressive, continuously changing painterly animation.

### 339. Silhouette Animation

- definition: Animation showing characters and objects as dark, mostly featureless shapes against a lighter background.
- when to use: Use for shadow-puppet stories and bold graphic scenes.

### 340. Felt / Needle-Felted

- definition: A style resembling soft wool felt, with fibrous surfaces and rounded handmade forms. Needle felting shapes loose wool by repeatedly poking it with needles.
- when to use: Use for cosy, tactile characters and miniature scenes.

### 341. Low Poly

- definition: 3D artwork built from a relatively small number of flat faces, making the geometric structure visible.
- when to use: Use for stylised games, landscapes and objects.

### 342. Voxel

- definition: 3D artwork built from many small cube-like units.
- when to use: Use for blocky game worlds and modular objects.

### 343. Pixel Art

- definition: Digital artwork in which individual square pixels are deliberately visible.
- when to use: Use for retro games and small, graphic animations.

### 344. Halftone / Comic Print

- definition: A printed look that builds shading from dots or lines, often combined with bold comic outlines.
- when to use: Use for comic books, pop art and retro print styles.

### 345. Watercolour

- definition: A painting style using transparent washes of colour, soft edges and visible paper texture.
- when to use: Use for delicate, gentle or dreamlike scenes.

### 346. Gouache

- definition: A painting style using opaque, matte colour, often applied in flat shapes.
- when to use: Use for illustrated posters and bold storybook artwork.

### 347. Oil Paint

- definition: A painting style with rich colour, blended tones and visible brush texture.
- when to use: Use for classical, dramatic or heavily textured scenes.

### 348. Charcoal

- definition: A drawing style using black or grey carbon marks, with smudges, rough strokes and strong contrast.
- when to use: Use for raw, dramatic or sketch-like monochrome images.

### 349. Ink Wash

- definition: A painting style using diluted ink in shades from pale grey to deep black, often with fluid brushwork.
- when to use: Use for expressive landscapes and minimalist brush painting.

### 350. Risograph

- definition: A print style resembling risograph duplicator printing, with a few separate ink colours, grainy textures and slight misalignment between layers.
- when to use: Use for zines, posters and retro graphic design.

### 351. Rubber Hose

- definition: A 1920s and 1930s cartoon style in which characters have flexible, noodle-like limbs without clearly defined elbows or knees.
- when to use: Use for bouncy, musical vintage cartoons.

### 352. 90s Cel Anime

- definition: A style recalling 1990s Japanese animation, with hand-painted-looking colours, cel shading and painted backgrounds.
- when to use: Use for nostalgic anime visuals.

### 353. Motion Comic

- definition: Animating comic-book panels with limited movement, camera moves, layered art and sometimes sound.
- when to use: Use to turn illustrated panels into a video with minimal character animation.

### 354. Whiteboard Animation

- definition: A video showing drawings or writing appearing on a plain board, often as if a hand were drawing them.
- when to use: Use for explainers and tutorials.

### 355. Isometric Animation

- definition: Animation presented from an isometric angle, showing objects without the convergence of normal perspective.
- when to use: Use for diagrams, maps, rooms and simplified technical processes.
- see also: [172. Isometric](#172-isometric)

### 356. ASCII

- definition: Images built from text characters and symbols, whose shapes or density represent the tones of the picture.
- when to use: Use for retro computer visuals and typographic effects.

### 357. Mixed Media / Collage

- definition: Combining different materials or visual techniques, such as photographs, paper, drawings and paint, in one composition.
- when to use: Use for layered, eclectic or editorial visuals.

### 358. Photoreal

- definition: A visual style intended to look like a photograph or live-action camera footage.
- when to use: Use when generated scenes should appear realistic.

## FX Animation

20 terms.

### 359. Smoke

- definition: A soft, rising and spreading cloud produced by burning or similar sources, changing shape as it disperses.
- when to use: Use for fire, steam-like trails, destruction or atmosphere.

### 360. Fire

- definition: Animated flames with flickering shapes, rising heat and changing light.
- when to use: Use for candles, campfires, torches and burning scenes.

### 361. Explosions

- definition: A sudden release of energy that expands outward, often with a flash, fire, smoke and fragments.
- when to use: Use for destruction and high-impact action.

### 362. Water Splash

- definition: Liquid thrown outward into drops and sheets when something hits or enters it.
- when to use: Use for footsteps in puddles, diving and pouring.

### 363. Electricity

- definition: Bright, branching or jagged lines that flicker quickly, suggesting electrical energy.
- when to use: Use for lightning, sparks between machines and charged powers.

### 364. Dust Puffs

- definition: Small bursts of dust released by contact or movement.
- when to use: Use for footsteps, landings and objects hitting the ground.

### 365. Debris

- definition: Fragments of material thrown or scattered by a break or impact.
- when to use: Use after explosions, crashes and destruction.

### 366. Sparks

- definition: Small, bright, short-lived particles given off by fire, metal impacts or electricity.
- when to use: Use for welding, sword clashes, fires and grinding metal.

### 367. Shockwave Ring

- definition: An expanding circular wave that shows force spreading outward from an impact or burst.
- when to use: Use for explosions, landings and powerful magical releases.

### 368. Energy Aura

- definition: A visible glow or animated field surrounding a character or object to suggest power.
- when to use: Use to show magic, charging or heightened emotion.

### 369. Magic Trails

- definition: Glowing or sparkling paths left behind a magical object or gesture.
- when to use: Use for spells, wands and enchanted movement.

### 370. Rain & Snow

- definition: Falling water droplets or snowflakes, with their speed, direction and density reflecting the weather.
- when to use: Use to establish weather and atmosphere.

### 371. Wind Streaks

- definition: Visible lines or curved strokes that suggest moving air.
- when to use: Use to show the direction and strength of wind.

### 372. Liquid Morphs

- definition: A substance flows and changes from one shape into another while behaving like a liquid.
- when to use: Use for fluid transformations and surreal transitions.

### 373. Shatter / Fracture

- definition: A solid object cracks and breaks into separate pieces.
- when to use: Use for glass, stone, ice and destroyed objects.

### 374. Dissolve to Particles

- definition: An object breaks apart into many small particles that drift away.
- when to use: Use for disappearances and magical or digital transformations.

### 375. Portal

- definition: A visible opening that connects one place to another, often surrounded by an animated effect.
- when to use: Use for travel between worlds or scenes.

### 376. Light Trails

- definition: Continuous streaks of light left by moving bright objects.
- when to use: Use for vehicles, fast products and energetic graphic motion.

### 377. Impact Flash

- definition: A brief burst of bright light at the point where objects collide.
- when to use: Use to emphasise the exact moment of contact.

### 378. Shape Language in FX

- definition: Designing effects with consistent shapes, such as sharp spikes for danger or round clouds for gentleness, to communicate their character.
- when to use: Use when creating a set of effects that should match a style or mood.

## 3D, Rigging & Simulation

22 terms.

### 379. Topology & Edge Flow

- definition: The arrangement of vertices, edges and faces that make up a 3D model. Good edge flow follows the form and bends cleanly around areas such as eyes and joints.
- when to use: Consider it when building or checking a model that needs to deform.

### 380. Rig

- definition: A system of digital bones and controls used to pose and animate a character or object.
- when to use: Use to move a model repeatedly without editing its shape by hand.

### 381. FK / IK

- definition: Forward kinematics poses a chain from its base, moving each joint in turn; inverse kinematics places the end of a chain, such as a hand or foot, and calculates the joints needed to reach it.
- when to use: Use FK for swinging arcs and IK for hands holding objects or feet planted on the ground.
- also known as: forward kinematics, inverse kinematics

### 382. Skin Weights

- definition: Values that determine how much each bone influences each part of a model's surface.
- when to use: Adjust them when a character bends unnaturally at joints.

### 383. Blend Shapes

- definition: Stored alternate versions of a model that can be mixed with the original, commonly used for facial expressions.
- when to use: Use for smiles, blinks, speech and other shape changes.
- also known as: morph targets, shape keys

### 384. Corrective Shapes

- definition: Extra shape adjustments that fix unwanted deformation when a model reaches a particular pose.
- when to use: Use for collapsing shoulders, elbows or other bent joints.

### 385. Facial Rig

- definition: A set of controls specifically made to animate the eyes, brows, jaw, mouth and other parts of a face.
- when to use: Use for dialogue and facial acting.

### 386. Motion Capture

- definition: Recording the movement of a real performer and converting it into digital animation data.
- when to use: Use for realistic human or animal movement.

### 387. Mocap Clean-Up

- definition: Fixing recorded motion data by removing jitter, errors and unwanted sliding.
- when to use: Use before applying captured movement to a final scene.

### 388. Retargeting

- definition: Transferring animation from one character or skeleton to another with different proportions or structure.
- when to use: Use to reuse captured or existing animation on a new character.

### 389. Constraints

- definition: Rules that limit or drive an object's movement, such as making a camera always point at a character or keeping a prop attached to a hand.
- when to use: Use to link objects and control their behaviour automatically.

### 390. Cloth Simulation

- definition: Calculating how fabric bends, folds and moves in response to forces, wind and collisions.
- when to use: Use for clothing, curtains and flags.
- see also: [Cloth simulation](game-dev.md#277-cloth-simulation) in the game-dev glossary

### 391. Hair & Fur Simulation

- definition: Calculating the movement of strands of hair or fur and their response to motion, gravity and wind.
- when to use: Use for characters and animals with flowing hair or fur.

### 392. Rigid Bodies

- definition: Simulated solid objects that move and collide without noticeably changing shape.
- when to use: Use for falling blocks, bouncing balls and breaking debris.

### 393. Soft Bodies

- definition: Simulated objects that squash, stretch and wobble when forces act on them.
- when to use: Use for jelly, cushions and rubbery objects.

### 394. Fluid Simulation

- definition: Calculating the movement of liquids or gases, such as water, smoke and fire.
- when to use: Use for pouring, waves and other flowing effects.

### 395. Ragdoll

- definition: A character whose body goes limp and is controlled by physics rather than planned animation.
- when to use: Use for falls, collapses and impacts in games and films.

### 396. Crowd Simulation

- definition: Generating and controlling the movement of many characters, often with automated behaviour.
- when to use: Use for stadiums, busy streets and armies.

### 397. Secondary Jiggle

- definition: A small delayed wobble in soft parts after the main body moves or stops.
- when to use: Use for cheeks, bellies, accessories and soft objects.

### 398. Procedural Animation

- definition: Animation generated by rules, code or mathematical patterns rather than entirely by hand-set poses.
- when to use: Use for repeating patterns, responsive motion and large numbers of objects.
- see also: [Procedural animation](game-dev.md#26-procedural-animation) in the game-dev glossary

### 399. Previs

- definition: A rough early version of a scene, often using simple 3D models, used to plan cameras, timing and action before full production.
- when to use: Use to test complicated shots before committing production resources.

### 400. Layout Pass

- definition: The stage in which characters, sets and cameras are placed to establish the composition and camera movement of each shot.
- when to use: Use before detailed animation and lighting.

## Motion Graphics & Type

17 terms.

### 401. Kinetic Typography

- definition: Animated text whose movement, size and timing help express the meaning or rhythm of the words.
- when to use: Use for titles, lyrics and short messages.

### 402. Text Reveal

- definition: An animation that brings hidden text into view.
- when to use: Use to introduce headlines, captions and names.

### 403. Type on a Path

- definition: Text arranged along a curve or line, which can also move along that path.
- when to use: Use for circular badges, flowing titles and decorative lettering.

### 404. Staggered Entrances

- definition: Bringing several elements into view one after another with a small delay between them.
- when to use: Use for lists, letters, cards and groups of objects.

### 405. Shape Layers

- definition: Editable graphic layers made from vector shapes such as circles, rectangles and custom paths.
- when to use: Use for icons, diagrams and flat animated graphics.

### 406. Mask Reveal

- definition: Showing part of an image or text through a mask whose shape or position changes.
- when to use: Use to uncover content with a controlled edge.

### 407. Trim Paths / Line Draw-On

- definition: Animating the visible portion of a line so it appears to draw itself or erase itself.
- when to use: Use for signatures, outlines, diagrams and logo marks.

### 408. Morphing Shapes

- definition: Changing one graphic shape smoothly into another.
- when to use: Use for transitions between icons, logos and abstract forms.
- see also: [274. Morph](#274-morph)

### 409. Logo Sting

- definition: A short animation that presents a logo, often at the beginning or end of a video.
- when to use: Use to identify a brand in a few seconds.

### 410. Lower Third

- definition: Text and graphics placed in the lower part of the screen, usually naming a speaker or adding information.
- when to use: Use in interviews, news and presentations.

### 411. Parenting & Null Objects

- definition: Parenting makes one layer follow another layer's movement. A null object is an invisible layer often used to control several layers together.
- when to use: Use to move a group of elements as one unit.

### 412. 2.5D Camera

- definition: A virtual camera that moves through flat layers placed at different depths, creating parallax.
- when to use: Use to add depth to illustrated scenes and graphic layouts.
- see also: [329. 2.5D](#329-25d)

### 413. Grid Systems

- definition: A set of alignment guides, columns and spacing rules used to arrange elements consistently.
- when to use: Use for layouts, title cards and interface compositions.

### 414. Seamless Loop

- definition: An animation whose end connects to its beginning without a visible jump.
- when to use: Use for backgrounds, loading animations and repeating social clips.
- see also: [75. Cycles & Loops](#75-cycles--loops)

### 415. Micro-Interactions

- definition: Small animations that respond to a user's action, such as a button changing when pressed.
- when to use: Use for frequent interface feedback; keep these subtle when people use them often.

### 416. Data in Motion

- definition: Animating charts, numbers or diagrams to explain data and how it changes.
- when to use: Use for reports, explainers and presentations.

### 417. Match-Move / Tracking

- definition: Analysing footage to follow the movement of a camera or object, then attaching new graphics or objects so they move with it.
- when to use: Use to place labels, screens or effects into existing video.

## Rendering, Compositing & Finish

21 terms.

### 418. Global Illumination

- definition: Calculating light that bounces from one surface onto others, not only light that comes directly from a source.
- when to use: Use for realistic lighting and colour reflected between nearby surfaces.

### 419. Ambient Occlusion

- definition: Soft darkening in corners, creases and places where objects are close together and receive less surrounding light.
- when to use: Use to add contact detail and depth.

### 420. Subsurface Scattering

- definition: Light entering a partly translucent material, scattering inside it and coming out again.
- when to use: Use for skin, wax, marble and leaves.

### 421. PBR Materials

- definition: Physically based rendering materials, which describe surfaces with properties such as base colour, roughness and metalness so they respond plausibly to light.
- when to use: Use for consistent, realistic 3D materials under different lighting.

### 422. Render Passes

- definition: Separate rendered images of parts of a scene, such as shadows, reflections or depth, saved for later adjustments.
- when to use: Use when the final image needs flexible control during compositing.

### 423. Alpha Channel

- definition: Additional image data that records how transparent or opaque each pixel is.
- when to use: Use for exporting logos, characters and effects to place over other backgrounds.

### 424. Green Screen / Keying

- definition: Filming or creating a subject against a solid colour, usually green or blue, and removing that colour to make the background transparent.
- when to use: Use to place a subject into a different scene.

### 425. Rotoscope Mattes

- definition: Masks drawn or tracked around a subject frame by frame to separate it from the rest of the image.
- when to use: Use to isolate a person or object when there is no green screen.
- see also: [124. Rotoscoping](#124-rotoscoping)

### 426. Depth Pass

- definition: An image that records how far each part of a scene is from the camera, usually as shades of grey.
- when to use: Use for adding fog, focus blur or depth-based effects after rendering.

### 427. Bloom / Glow

- definition: A soft spread of light around bright areas of an image.
- when to use: Use sparingly for bright lights, neon and magical effects.

### 428. Film Grain

- definition: Fine, randomly varying texture resembling the grain of photographic film.
- when to use: Use to give digital images an analogue texture.

### 429. Chromatic Aberration

- definition: Coloured fringes along edges, caused by a lens failing to focus all colours at exactly the same point.
- when to use: Use subtly for lens realism or strongly for a stylised distortion.
- see also: [Chromatic aberration](game-dev.md#253-chromatic-aberration) in the game-dev glossary

### 430. Vignette

- definition: Darkening or shading around the edges and corners of an image.
- when to use: Use subtly to keep attention toward the centre.

### 431. Halation

- definition: A soft, often reddish glow around bright areas, originally caused by light scattering within photographic film.
- when to use: Use for film-like highlights and warm retro looks.
- see also: [Halation](game-dev.md#257-halation) in the game-dev glossary

### 432. Light Wrap

- definition: A compositing effect that lets some background light spill over the edges of a foreground subject.
- when to use: Use to blend a cut-out subject into its new background.

### 433. Heat Distortion

- definition: A rippling distortion of the image caused by hot air, or an effect imitating it.
- when to use: Use above fire, engines and hot roads.

### 434. Denoising

- definition: Removing unwanted random speckles or noise from an image or video.
- when to use: Use on low-light footage and unfinished 3D renders, balancing noise removal against loss of detail.

### 435. Upscaling

- definition: Increasing an image or video's pixel dimensions, estimating additional detail where possible.
- when to use: Use to prepare lower-resolution material for a larger output.

### 436. Frame Interpolation

- definition: Creating new frames between existing ones to increase frame rate or produce smoother slow motion.
- when to use: Use when smoother motion is needed; check for warping around moving objects.

### 437. Deflicker

- definition: Reducing unwanted changes in brightness or colour between frames.
- when to use: Use for timelapses, artificial lighting and unstable generated footage.

### 438. Stabilisation

- definition: Reducing unwanted camera shake by adjusting the position, rotation or scale of frames.
- when to use: Use for shaky footage that should feel steadier.

## Sound

13 terms.

### 439. Scratch Track

- definition: A temporary recording of voice, music or sound used to guide timing before the final audio is ready.
- when to use: Use during storyboards and animatics.

### 440. Foley

- definition: Sound effects recorded to match actions on screen, such as footsteps, cloth movement and handling objects.
- when to use: Use to make physical actions feel present.

### 441. Whooshes

- definition: Rushing air sounds that accompany fast movement or transitions.
- when to use: Use for quick camera moves, swings and moving graphics.

### 442. Impacts

- definition: Short, forceful sounds that mark a collision, landing or visual hit.
- when to use: Use to give weight to contact and dramatic accents.

### 443. Risers

- definition: Sounds that build in pitch, volume or intensity toward a moment.
- when to use: Use before a reveal, transition or climax.

### 444. Ambience / Room Tone

- definition: The background sound of a place, such as wind outdoors or the quiet hum of an indoor room.
- when to use: Use to establish a location and keep audio continuous across cuts.

### 445. Silence Before the Hit

- definition: Briefly removing or reducing sound just before a loud or important moment.
- when to use: Use to make an impact or reveal feel stronger.

### 446. Mickey Mousing (Music Mirrors Action)

- definition: Scoring music so that it closely follows individual actions on screen, such as footsteps or jumps.
- when to use: Use for playful cartoons and comedy.

### 447. Sync Points

- definition: Specific moments where sound and picture are aligned, such as a drum hit and a landing.
- when to use: Mark them when editing animation to music or sound effects.

### 448. Leitmotif

- definition: A recurring musical theme associated with a particular character, place or idea.
- when to use: Use to help the audience recognise and connect story elements through sound.

### 449. Sidechain Ducking

- definition: Automatically lowering the volume of one audio track when another track is active, such as lowering music while someone speaks.
- when to use: Use to keep dialogue and narration clear over music.
- also known as: ducking
- see also: [ducking](../glossary.md#23-ducking) in the core film and design glossary

### 450. Voice Casting

- definition: Choosing the person or voice that will perform a character or narration.
- when to use: Use before recording dialogue, considering tone, personality and audience.

### 451. Sound Leads Picture

- definition: See [265. J-Cut](#265-j-cut).
- when to use: Use this sound-editing approach to prepare the viewer for the next shot before it appears.

## Story & Pre-Production

18 terms.

### 452. Logline

- definition: One or two sentences summarising the main character, their goal, the conflict and what is at stake.
- when to use: Use to test and communicate a story idea before developing it.

### 453. Hook in the First 3 Seconds

- definition: An opening image, action or question that quickly gives viewers a reason to keep watching.
- when to use: Use for short videos, ads and app intros.

### 454. Story Beats

- definition: The individual steps that change a story, such as a discovery, a decision or a reversal.
- when to use: Use to outline and check how the story progresses.

### 455. Want vs Need

- definition: A character's want is what they consciously pursue; their need is what would actually help them grow or resolve their problem.
- when to use: Use to create internal conflict and character change.

### 456. Setup & Payoff

- definition: Introducing an element early and bringing it back later to give it meaning or resolve it.
- when to use: Use for jokes, clues and satisfying endings.

### 457. Visual Gag

- definition: A joke communicated mainly through what the viewer sees.
- when to use: Use for comedy that works with little or no dialogue.

### 458. Rule of Three

- definition: Presenting an action or idea three times, often changing or exaggerating it on the third occurrence.
- when to use: Use for jokes, patterns and memorable sequences.

### 459. Script

- definition: A written document describing the story's actions, dialogue and sometimes narration.
- when to use: Use to agree on content before making visuals.

### 460. Moodboard

- definition: A collection of reference images, colours, textures and other material showing the desired feeling of a project.
- when to use: Use early to agree on a general visual direction.

### 461. Style Frames

- definition: Finished or near-finished still images that define how the final animation should look.
- when to use: Use to approve art direction before producing all shots.

### 462. Storyboard

- definition: A sequence of drawings or images showing each shot and how the action unfolds.
- when to use: Use to plan framing, action and continuity before animation.

### 463. Thumbnails

- definition: Small, quick sketches used to explore compositions and shot ideas.
- when to use: Use at the beginning of visual planning to compare many ideas cheaply.

### 464. Shot List

- definition: An ordered list of every planned shot, describing its framing, action, camera movement and other production details.
- when to use: Use to organise production and communicate each shot's requirements.

### 465. Character Bible

- definition: A document collecting a character's appearance, personality, history, behaviour and voice.
- when to use: Use to keep characters consistent across a project.

### 466. World Bible

- definition: A document describing a fictional world's places, rules, history and visual design.
- when to use: Use to keep a setting consistent across scenes and teams.

### 467. Colour Keys

- definition: Individual colour studies that establish the palette and lighting for important scenes.
- when to use: Use to decide the look of key moments; a colour script arranges such studies across the story.
- see also: [309. Colour Script](#309-colour-script)

### 468. Shape Language

- definition: Using basic shapes to communicate character or design, such as circles for friendliness and sharp angles for danger.
- when to use: Use when designing characters, objects and environments.

### 469. Show, Don't Tell

- definition: Communicating information and emotion through visible actions, images and sound instead of explaining everything in words.
- when to use: Use when a visual moment can carry the meaning more naturally than dialogue.

## AI Video Controls

29 terms.

### 470. Text-to-Video

- definition: Generating a video from a written description.
- when to use: Use when starting from an idea without an existing image.

### 471. Image-to-Video

- definition: Generating a moving video from a supplied still image, often using a written description as well.
- when to use: Use when the starting appearance needs to match a specific design.

### 472. Video-to-Video

- definition: Transforming an existing video into a new one while retaining some of its motion or structure.
- when to use: Use to change style or appearance while keeping the original action.

### 473. First Frame / Last Frame

- definition: Supplying the image where a generated clip should begin, the image where it should end, or both.
- when to use: Use to control the opening and ending of a shot or connect two shots.

### 474. Multi-Keyframe Control

- definition: Supplying several images or poses at chosen points to guide a generated video through multiple stages.
- when to use: Use for a shot with specific intermediate moments.

### 475. Reference Images

- definition: Images supplied to a model to guide the appearance, composition or content of a generated result.
- when to use: Use when words alone don't describe the desired visual precisely enough.

### 476. Character Reference

- definition: An image or set of images showing a character, used to keep that character recognisable.
- when to use: Use across shots featuring the same character.

### 477. Style Reference

- definition: An image supplied to guide visual treatment, such as colour, texture and drawing technique, rather than necessarily copying its subject.
- when to use: Use to match a particular artistic look.
- see also: [503. Style Lock](#503-style-lock)

### 478. Motion Reference

- definition: A video or animation supplied to show how a subject should move.
- when to use: Use for specific actions, dances or timing that are hard to describe.

### 479. Camera Control

- definition: Settings or instructions that specify camera position and movement in a generated shot.
- when to use: Use to request a deliberate move or keep the camera still.

### 480. Motion Brush

- definition: A tool that lets the user paint areas of an image and indicate where or how those areas should move.
- when to use: Use to animate selected parts while leaving other parts still.

### 481. Motion Strength

- definition: A setting that controls how much movement a model generates.
- when to use: Use lower values for subtle motion and higher values for more active scenes.

### 482. Pose Control

- definition: Using a body-pose guide, often a simple skeleton, to direct a generated character's posture and movement.
- when to use: Use when a character must match a specific stance or action.

### 483. Depth Control

- definition: Using depth information to guide where generated objects sit nearer to or farther from the camera.
- when to use: Use to preserve the spatial structure of a scene.

### 484. Edge / Line-Art Control

- definition: Using outlines or line drawings to guide the shapes and composition of generated images or video.
- when to use: Use to turn a sketch into a finished look while keeping its structure.

### 485. Performance Transfer

- definition: Copying the facial expressions, body movement or gestures of a performer onto another character.
- when to use: Use for acting and dance driven by a recorded performance.

### 486. Multi-Shot Prompting

- definition: Describing several shots in one prompt or generation request.
- when to use: Use for a short sequence when the tool supports multiple shots; separate generations can give more control.

### 487. Timestamped Prompts

- definition: A prompt that assigns actions or changes to specific times, such as 0-2 seconds and 2-5 seconds.
- when to use: Use to control when events happen within a clip.

### 488. One Action per Shot

- definition: Limiting each generated shot to a single main action.
- when to use: Use to reduce confusing or broken motion in generated video.

### 489. Shot-Type + Subject + Action + Camera + Light + Style

- definition: A prompt structure that names the framing, who or what is shown, what happens, the camera, the lighting and the visual style.
- when to use: Use to write a clear, complete description of a single shot.

### 490. Negative Prompts

- definition: Instructions listing things the generated result should avoid.
- when to use: Use to reduce unwanted elements, when the tool supports this option.

### 491. Seed Locking

- definition: Reusing the same initial random-number seed across generations to make results more repeatable.
- when to use: Use when testing small prompt changes; the same seed doesn't guarantee identical results across different settings or models.

### 492. Clip Extension

- definition: Generating additional footage before or after an existing clip to make it longer.
- when to use: Use when a good shot ends too early or needs a longer lead-in.

### 493. Inpainting / Outpainting

- definition: Inpainting replaces or repairs a selected area inside an image or video; outpainting extends the image beyond its original borders.
- when to use: Use inpainting to remove or fix objects and outpainting to change framing or aspect ratio.

### 494. Video Relighting

- definition: Changing the direction, colour or quality of lighting in existing video.
- when to use: Use to match shots or create a different time of day.

### 495. Native Audio

- definition: Sound generated together with the video by the same model, rather than added separately afterward.
- when to use: Use when a generated clip needs built-in speech, effects or ambience.

### 496. AI Lip Sync

- definition: Automatically matching a character's mouth movements to a speech or singing recording.
- when to use: Use for dialogue, dubbing or changing the spoken audio of a character.
- see also: [100. Lip Sync](#100-lip-sync)

### 497. LoRA / Style Training

- definition: A method of adapting a model with a relatively small amount of additional training, often to learn a specific character or visual style. LoRA stands for low-rank adaptation.
- when to use: Use when repeated references aren't enough to keep a character or style consistent.

### 498. Draft Low, Finish High

- definition: Testing ideas with faster, lower-resolution or lower-cost generations, then producing the approved version at higher quality.
- when to use: Use to save time and resources while exploring a shot.

## AI Consistency & Quality Checks

22 terms.

### 499. Character Consistency

- definition: Keeping a character's face, body, colours and identifying features the same throughout and across shots.
- when to use: Check by comparing frames from the beginning, middle and end with the character reference.

### 500. Wardrobe & Prop Lock

- definition: Keeping clothing and objects unchanged between shots unless the story requires a change.
- when to use: Check patterns, accessories and which hand holds each object.

### 501. Environment Consistency

- definition: Keeping a location's layout, objects and landmarks the same across shots.
- when to use: Check backgrounds and the positions of doors, windows and furniture.

### 502. Lighting Continuity

- definition: Keeping the direction, colour and quality of light consistent between shots that share the same time and place.
- when to use: Compare shadow directions and colour across adjacent shots.

### 503. Style Lock

- definition: Keeping the same visual technique, textures and rendering style throughout a piece.
- when to use: Compare line work, shading and materials between shots.
- see also: [477. Style Reference](#477-style-reference)

### 504. Temporal Coherence

- definition: Visual details remaining stable and changing logically from one frame to the next.
- when to use: Watch for details that pop, disappear or change without a reason.

### 505. Identity Drift

- definition: A gradual unwanted change in a character's face or identifying features over time.
- when to use: Check later frames against the first frame and the reference.

### 506. Flicker & Texture Crawl

- definition: Unwanted rapid changes in brightness, or textures that shimmer and slide across surfaces.
- when to use: Watch flat surfaces, fine patterns and backgrounds during playback.

### 507. Morphing Limbs

- definition: Arms, legs or other body parts unintentionally bending, merging or changing shape.
- when to use: Check fast action and moments when body parts overlap.

### 508. Extra Fingers

- definition: Hands generated with the wrong number of fingers, or fingers fused into unnatural shapes.
- when to use: Inspect hands closely, especially when they hold objects.

### 509. Foot Sliding

- definition: Feet moving across the ground while they should remain planted.
- when to use: Check walking, running and standing scenes for unwanted sliding.
- see also: [99. Foot Planting (No Sliding)](#99-foot-planting-no-sliding)

### 510. Floaty Motion (No Weight)

- definition: Movement that feels too light or lacks gravity, effort and contact with the ground.
- when to use: Look for weak landings, unsupported bodies and objects that move without resistance.

### 511. Unmotivated Camera Drift

- definition: Camera movement that happens without a clear storytelling or compositional reason.
- when to use: Check whether the camera moves when the shot calls for it to stay still.

### 512. Everything-Moves-at-Once

- definition: Too many characters, objects and background elements moving together, making the action hard to read.
- when to use: Check that the main action stands out and other movement supports it.

### 513. Accidental Slow Motion

- definition: Generated action that plays or appears slower than the intended natural speed.
- when to use: Check gestures, walking and impacts against the expected real-time pace.

### 514. Over-Smooth Interpolation

- definition: Added or generated frames making motion unnaturally smooth and removing the intended stepped or hand-drawn feel.
- when to use: Check stylised animation after increasing its frame rate or smoothing it.

### 515. Plastic Skin

- definition: Skin that looks overly smooth, waxy or artificial, without natural pores and texture.
- when to use: Check realistic faces and close-ups.

### 516. Garbled Text

- definition: Generated letters or words that are misspelled, distorted or change between frames.
- when to use: Check signs, labels, logos and screens; add exact typography in editing if needed.

### 517. Object Permanence

- definition: Objects continuing to exist and keeping their properties when hidden behind something or leaving the frame.
- when to use: Check that an object reappears correctly after being covered.

### 518. Physics Errors

- definition: Movement or interactions that break the physical rules of the scene, such as objects passing through each other or shadows pointing the wrong way.
- when to use: Check collisions, gravity, reflections and contact between objects.

### 519. Dead Eyes

- definition: Eyes that look blank or lifeless because they lack natural focus, highlights or small movements.
- when to use: Check close-up faces for a clear gaze and believable eye movement.

### 520. Cut Before It Breaks

- definition: Ending a generated shot and cutting to another before visible errors begin.
- when to use: Use when the early part of a clip is good and only the later part fails.

## Delivery

10 terms.

### 521. Resolution (1080p, 4K)

- definition: The number of pixels in each frame. Full HD 1080p is usually 1920 by 1080; consumer 4K UHD is usually 3840 by 2160.
- when to use: Choose the resolution for the screen and platform, swapping width and height for vertical video.

### 522. Codec (H.264, H.265, ProRes)

- definition: The method used to compress and decompress video. H.264 is widely compatible, H.265 usually gives smaller files at similar quality, and ProRes is a high-quality format often used for editing.
- when to use: Use H.264 or H.265 for delivery and ProRes for editing masters.

### 523. Bitrate

- definition: The amount of data used for each second of video or audio, usually measured in kilobits or megabits per second.
- when to use: Use a higher bitrate to preserve detail, with larger files as a result.

### 524. Colour Space (Rec.709, HDR)

- definition: A defined range and interpretation of colours and brightness. Rec.709 is standard for HD video; HDR, or high dynamic range, allows a wider range of brightness and often colour on compatible displays.
- when to use: Set and tag the colour space correctly so the video looks as intended.

### 525. Loudness (LUFS)

- definition: A measurement of perceived audio loudness over time. LUFS stands for loudness units relative to full scale.
- when to use: Use it to meet a platform's audio requirements and keep listening levels consistent.

### 526. Vertical Reframe

- definition: Adapting horizontal or other footage to a vertical frame by cropping, repositioning or extending the image.
- when to use: Use when turning existing footage into a phone-first 9:16 video.

### 527. Burnt-In Captions

- definition: Caption text permanently rendered into the video image, so viewers can't turn it off.
- when to use: Use when captions must always appear, including when a video plays without sound.

### 528. Cover Frame / Thumbnail

- definition: The still image chosen or created to represent a video before it plays.
- when to use: Use a clear frame that shows the subject and remains readable at small sizes.

### 529. Loop Point

- definition: The exact place where a repeating video ends and returns to its beginning.
- when to use: Check that picture and sound transition smoothly at this point.

### 530. Cutdowns (6s, 15s, 30s)

- definition: Shorter versions edited from a longer video, such as 6, 15 or 30 seconds.
- when to use: Use to adapt one piece for ads or platforms with different time limits.
