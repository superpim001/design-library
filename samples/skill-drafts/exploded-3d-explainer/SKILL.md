---
name: exploded-3d-explainer
description: Use this when a "how it works" page or tutorial needs a pure-code 3D explainer of a model: assembled, parts separating into an exploded view with labels, then back together, in a drawing-sheet style.
---
# Exploded 3D explainer (pure code, three.js)

DRAFT, not saved as a skill yet. Saving Athena's own skills needs Jose to ask in Athena's own chat.

A 3D model shown on a technical drawing sheet: assembled, exploded with leader labels, reassembled. Free and local: three.js already in use, headless Chrome, ffmpeg.

Sample (fixed version): `/home/box/shared/design-library/samples/2026-12-22-bm60-streamdeck-explainer/` (README there). Reference copied: the engine bench in https://x.com/exploraX_/status/2112130961714385214 (sheet layout, state list, leader labels), from bookmark #60. Sources: https://x.com/exploraX_/status/2116101264807235628 and https://x.com/i/article/2109578596520017920.

## Steps
1. Check the model first. List its top-level parts. An exploded view needs parts that are separate meshes. A cutaway needs a hollow shell or an interior. If the body is one closed solid, say so on screen and do not fake a cutaway or invent a seam.
2. Plan the beats and get a yes before building past a quick test. Sample beats: assembled hold, parts lift apart, exploded hold with labels, reassemble, assembled hold.
3. Build a `renderAt(t)` page (also exposed as `seek`) with local three.js and a GLTF loader, so every frame is a pure function of time.
4. Lay out the drawing sheet: header line, title block, a short description, a state list (for example `01 ASSEMBLED`, `02 EXPLODED`) whose active row is filled, and a footer with model and view names.
5. Labels: one chip per part with a leader to that part. Leaders must not cross a key, a part or another leader. Fade labels in only during the exploded hold.
6. Crossfade the state words between states over several frames instead of cutting.
7. Render to mp4 with headless Chrome and ffmpeg. Make a contact sheet and phone-size stills of assembled, exploded and reassembled.
8. Making-of replay (8-20 s, vertical): draw the sheet, title and labels stroke by stroke and wipe in the 3D renders. Key the stills' background out first (render a plate with the model hidden, make matching pixels transparent) so no faint rectangle edge shows on the sheet.
9. If a state-swap check says the state words are "not a blend", check how it was run. A clip that starts and ends on the same state fails a first-vs-last comparison; run it on each transition window instead.
10. Check frames yourself: labels readable at phone size, leaders clear, motion goes assembled, separating, exploded, reassembled, assembled.
11. Show the playable clip, phone-size proof and contact sheet. List known issues instead of fixing unasked ones.

## Known limits of the sample
- No cutaway: the Stream Deck body is one closed solid with no interior, seam or separate top plate. A real cutaway needs the model rebuilt as separate parts.
- The making-of shows the sheet being drawn, not the 3D model being built.
- No audio.
