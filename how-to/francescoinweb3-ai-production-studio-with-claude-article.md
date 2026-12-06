# Build Your Own AI Production Studio With Claude
Author: Francesco (@francescoinweb3)
Post: https://x.com/francescoinweb3/status/2108882188624121896
Posted: 2026-10-10T11:27:49.000Z (UTC)
Source: X API post lookup saved at /workspace/agent-tools/0efc786a-e047-43af-8ffb-fa52549cdb35.txt (fetched 2026-10-27 11:01 AM ET). Field article.plain_text, copied verbatim and complete (15184 chars).
Post text: most people use Claude to write

a smaller group figured out how to turn it into an AI production studio.

dashboards, motion graphics, open-source skills, and a full workflow to create exportable videos. one Claude stack. all in here https://t.co/j4U2cJMJqo
Links in article: https://github.com/remotion-dev/remotion, https://github.com/remotion-dev/skills, https://github.com/heygen-com/hyperframes, https://github.com/nateherkai/hyperframes-student-kit, https://github.com/motiondivision/motion, https://github.com/airbnb/lottie-web, https://github.com/greensock/GSAP, https://github.com/LottieFiles/motion-design-skill, https://github.com/Barty-Bart/motion-graphics, https://github.com/howseen-ai/claude-motion-design, https://github.com/Mort1d/motion-graphics-skills, https://abs.twimg.com/emoji/v2/svg/1f5bc.svg
Media in article (images/videos not transcribed; plain_text only): 8 items

---

Most people use Claude to write. A smaller group figured out something more valuable: it can run an entire production studio - the data desk, the motion-graphics bay, and the edit room - and turn a plain-language request into a finished, exportable video without a single video model ever touching the frame.
This isn't a prompt trick. It's a way of working. Once you see Claude as a studio made of rooms instead of a chatbot that happens to code, you stop asking "which app do I open" and start asking "which room am I in." That shift is the whole article.
Below is the full setup: the rooms the studio is built from, the open-source skills that make Claude genuinely good at motion, a real end-to-end workflow, and the honest limits. Take it slow - this is meant to be the reference you keep open while you build, not a thing you skim once.
 
Part 1 - The mental model: Claude is the studio, not the tool
A real production studio isn't one machine. It's a set of specialized rooms, each with its own job, connected by a workflow.
A data room, where raw numbers become honest charts.
A motion room, where charts and ideas become movement.
An edit room, where clips, decks, and documents get assembled and shipped to a human.
Claude now has a working version of each of those rooms, plus an open ecosystem of skills that upgrade them. The reason this matters: when the studio lives in one assistant, there are no handoffs between apps, no exported files that go stale, no "I changed the number in the spreadsheet but forgot to update the chart." Everything downstream knows when something upstream changed.
Three rooms ship today. Here's what each one actually is, not the marketing line.
 
Part 2 - The data room: Claude Dashboards
Every good video that contains a number lives or dies on whether that number is true. The data room is where you make it true before you make it pretty.
What it does. You connect a data platform or a CRM, then ask a question in plain language. Claude writes the query, runs it, and builds a dashboard. As the underlying data changes, the dashboard updates. Crucially, every chart carries the query that produced it — so a reviewer, or future-you, can see exactly how a number was derived. No mystery figures, no "where did 71% come from."
Why it belongs in a studio and not just a BI tool. Because the dashboard is the source of truth the motion room reads from. When you animate a chart later, you're not re-typing numbers into an animation - you're pointing the animation at a figure that's already been checked. The video inherits the honesty of the data room.
How to actually use it well:
Ask the real question, not the chart you think you want. "Which of our stations run empty before 9am on weekdays" beats "make me a bar chart." Let Claude pick the visualization that answers the question.
Make it name its assumptions. Ask it to state the date range, the filters, and what it excluded. A dashboard that hides its assumptions is one that lies politely.
Find the one number the video is about before you animate anything. Most good data videos are built around a single surprising figure. Find it here first.
Ask the real question, not the chart you think you want. "Which of our stations run empty before 9am on weekdays" beats "make me a bar 
Part 3 - The motion room: Claude Motion
This is the room people came for, and the one most misunderstood.
What it does. Point Claude at a report, a chart, or a product walkthrough, and it produces a short animation: animated titles, a chart that draws on, a camera move, cuts timed to a beat. Then it exports an MP4 you can drop straight into a Short, a Reel, or a deck.
The part that changes everything: it writes the animation as code. There is no video model in the loop. The titles, the timings, the colors, the chart draw-on - all of it is text Claude writes and you can read. That one architectural choice is the difference between a studio and a slot machine, and it deserves its own section.
Availability: Motion is in beta on Team and Enterprise plans.
Why "animation as code" is the whole game
Most people's model of "AI video" is a generator: you write a prompt, you get a finished clip, and if the clip is wrong you re-prompt and hope. You're negotiating with a black box.
Claude Motion inverts that. Because the animation is code, you get four properties a generator can never give you:
Every value is editable. The number on screen is a variable, not baked pixels. Change it once, it's correct everywhere.
Revisions are instant and precise. "Draw the chart half a second slower" is a one-line change, not a new render roll. You direct it like an editor, not like a gambler.
It's deterministic. The same input produces the same output. No lottery, no "it was perfect last time."
It composes. The same values can feed a chart, a title card, and a lower-third, all staying in sync, because they read from one place.
You're not generating video. You're compiling it. That's why the output looks designed instead of dreamed - and why you can ship a correction in minutes instead of re-rolling for an hour.
 
Part 4 - The edit room: Docs, Slides, Design
The quietest upgrade, and the one you can use today on any plan.
What it is. Docs, Slides, and Design are out of beta and available on every plan, including Free. You and Claude edit the same document, deck, or design together, in real time - not "Claude generates and you clean up," but genuine shared editing.
Why it's the edit room. This is where the clips from the motion room and the numbers from the data room get assembled into something a human receives: an article with the video embedded, a deck that walks a client through the data, a design that packages the whole thing. The studio isn't finished when the MP4 exports; it's finished when the piece is in a form someone can read, present, or publish.
How to use it in the pipeline: build the narrative here first, leave holes where the video and the charts go, then fill them from the other two rooms. Writing the story before you animate keeps you from making beautiful clips that don't serve a point.
Part 5 - The skills layer: open-source repos that teach Claude motion
Here's the part that turns "Claude can animate" into "Claude animates well."
Motion design with AI is having a real moment, and the reason it works now is skills - packaged instruction sets that teach Claude the craft (easing, timing, the order elements appear) and how to drive a real animation library end to end. The native rooms above are Anthropics layer; this is the open layer, and most of it is free and usable today regardless of plan.
You do not need all ten. You need the two or three that match the video you're making. Grouped by the job they do, with an honest note on when each earns its place.
Group A - Rendering full videos in code
1. Remotion - build entire videos in React: animated titles, charts, transitions, synced audio. The workhorse when the final output is a video file rather than a web page. This is the engine; the others in this group sit around it.

https://github.com/remotion-dev/remotion
2. Remotion Agent Skills - ready-made instructions that take Claude from an empty Remotion project to a finished render. Pair it with Remotion so the model knows the pipeline, not just the syntax. Remotion without this is a library; Remotion with this is an operator.

https://github.com/remotion-dev/skills
3. HyperFrames - turns AI-generated scenes into a finished piece: a promo, an explainer, an animation cut to music. Reach for it when you have the parts and need them assembled into something that feels produced.

https://github.com/heygen-com/hyperframes
4. HyperFrames Student Kit - the edit-room skill for your own footage. It cleans up recordings: kills dead pauses, cuts stumbles, assembles a Reel, drops in subtitles. If you talk to camera, this is the one that saves the most hours.

https://github.com/nateherkai/hyperframes-student-kit
Group B - Moving the web and the interface
5. Motion (motiondivision) - brings a site to life: blocks that fade in, hover reactions, scroll-triggered effects. For product pages and web demos, not video files.

https://github.com/motiondivision/motion
6. Lottie Web (Airbnb) - embeds lightweight animated icons, logos, illustrations, and loaders into a page. Tiny, crisp, and everywhere in modern product UI.

https://github.com/airbnb/lottie-web
7. GSAP (GreenSock) - the serious one. Complex, synchronized sequences where text, images, and other elements move together on a shared timeline. When "make it feel orchestrated" is the goal, this is the tool.

https://github.com/greensock/GSAP
Group C - Teaching Claude taste, not just syntax
8. Motion Design Skill (LottieFiles) - teaches the model the craft decisions: how fast things should move, how they accelerate, what order elements enter in. This is the difference between "animated" and "animated well," and it's the most underrated repo on the list.

https://github.com/LottieFiles/motion-design-skill
9. Motion Graphics (Barty-Bart) - builds animated cards, diagrams, and charts that appear on cue, under the specific words a speaker says. The skill that makes explainer videos feel directed.

https://github.com/Barty-Bart/motion-graphics
10. Claude Motion Design (howseen-ai) - a full promo pipeline for Claude: transitions, camera moves, music-synced cuts, sound effects. The "make me a trailer" end of the shelf.

https://github.com/howseen-ai/claude-motion-design
Start here: Mort1d/motion-graphics-skills on GitHub is a running index of the motion-design skills that teach Claude animation. It's the right first stop before you commit to a stack - browse it, then pick two.
https://github.com/Mort1d/motion-graphics-skills
The honest read: most people should start with #8 (taste) plus one pipeline skill (#2 or #10). A taste skill plus a pipeline skill gets you 80% of the result. The rendering libraries in Group A matter once you're shipping volume; the web tools in Group B matter only if your output is a site, not a clip.
 

Part 6 - The workflow: from reference to finished clip
Here's how a video actually gets made in this studio. The move almost nobody uses: Claude is also your reference desk. You don't describe the style you want - you show it, and let Claude reverse-engineer what makes it work.
Step 1 - Feed it the reference, not a description. Drop in the video you're matching, a screenshot, or a link, and ask Claude to break down why it works: the pacing, where the first motion lands, how the text enters, when the payoff hits. You get a spec, not a vibe. This single habit raises the quality of everything downstream, because now the model is matching a real example instead of guessing at your taste.
Step 2 - Build the data room first. If the video has numbers in it, start in Dashboards. Get the real figures and the real chart before you animate anything. Animating a wrong number is just a faster way to be wrong - and because the dashboard carries its query, the number arrives already checked.
Step 3 - Write the story in the edit room. Open a Doc or Slides and lay out the narrative with holes where the video and charts go. Deciding what the piece is about before you make it move keeps you from producing beautiful clips that serve no point.
Step 4 - Hand the spec and the chart to the motion room. Now the animation has something true to move, and a reference to match. Claude writes it as code, matching the reference's timing and entrances. Add the skill that fits the job (a taste skill always; a pipeline skill if it's a full promo).
Step 5 - Direct it in words. "The title's a beat late." "Draw the line slower." "Hold the final frame one more second." Each is a one-line edit, not a re-render. This is where "animation as code" pays you back - you direct an editor, you don't re-roll a generator.
Step 6 - Assemble and ship. Pull the clip into Slides for a deck, into the Doc for an article, or export the MP4 straight to a Short. Same studio, one handoff, nothing stale.
 
 
Part 7 - Common mistakes (the honest part)
The studio is powerful, but there are predictable ways to waste a day. Here's what actually goes wrong.
Animating before the number is checked. The most common one. If the figure is wrong, a gorgeous animation just makes the error more convincing. Data room first, always.
Describing a style instead of showing one. "Make it clean and modern" produces generic output. A reference link produces a match. Show, don't tell.
Reaching for a rendering library when a taste skill was the real gap. People install Remotion and get stiff, ugly motion because they skipped the skill that teaches timing and easing. The taste skill (#8) is usually the missing piece, not more engine.
Skipping the story. A reel of impressive transitions that doesn't make a point gets watched once and forgotten. Write what it's about before you make it move.
Treating a generated clip as final. The whole advantage is that it's editable. Use it. Direct a second pass. The first export is a draft, not a delivery.
🖼 [ATTACH: photo] — a "bad vs good" frame pair illustrates the timing/easing mistake better than text, if you have one.
Part 8 - Your first week
If you want a concrete on-ramp instead of a philosophy:
Day 1 - Edit room. Open Docs/Slides/Design (free, every plan). Build one piece with Claude as a shared editor. Get the feel of co-editing.
Day 2 - Reference desk. Take a video you admire, feed it to Claude, and have it write you a spec of why it works. Keep the spec.
Day 3 - Taste skill. Install Motion Design Skill (#8) and one pipeline skill. Make one short animation from the spec you saved.
Day 4 - Data room. If you have access, connect a data source in Dashboards and build one chart from a plain-language question. If not, mock the numbers and animate those.
Day 5 - Full pass. Run the whole workflow once, reference to export, on something real and small. Ship it.
One real video beats ten tutorials. The point of the week is to have shipped, not to have read.
 
Availability, in one place
Dashboards - beta, paid plans.
Motion - beta, Team and Enterprise plans.
Docs, Slides, Design - live on every plan, Free included. Start here today.
The skills - open-source and free. You can run most of the motion stack (Remotion, GSAP, Lottie) with Claude right now, whatever your plan. The skills are what teach it to use them well.
So the "studio" is really two layers: the native rooms Anthropic is rolling out, and the open skills shelf that's already here. You don't need the first to start building with the second.
The one line to remember
You're not generating video anymore. You're compiling it - from real data, against a real reference, in code you can change. That's what turns an assistant into a studio.
Start in the edit room today. Add the motion skills this week. Bookmark this before your next video - you'll want the room map and the repo list in front of you when you build it.

If you enjoyed the article, please give it a like and leave a comment
If you found the article useful, please bookmark it
If you’d like to receive more information about AI, please subscribe to my Telegram channel
 

