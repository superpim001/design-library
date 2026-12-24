# sample: pure-code 3D explainer, Stream Deck exploded view (bookmark #60, idea 2, fixed version)

saved 2026-12-22 on jose's yes, 12:16 PM ET via MOMO: "put the fixed #60 samples in Athena's design library and save them as her skills"

sources:
- post https://x.com/exploraX_/status/2116101264807235628
- article https://x.com/i/article/2109578596520017920 (m0h, "How to Build a 3D Animated Website with Opus 5.5")
- embedded engine post https://x.com/exploraX_/status/2112130961714385214 (the engine bench: sheet layout, state list, leader labels)
- review: /workspace/reviews/bm60/REPORT.md (section 8, idea 2)

what it is: an 11 s three.js explainer of the Stream Deck modeled in the Sand3D test, styled as a drawing sheet. assembled hold, the 15 keys and the rear stand lift off the body, exploded hold with labels "REAR STAND", "KEYS x 15", "BODY", reassemble, assembled hold. local three.js in vendor/, renderAt(t) page in index.html.

files:
- index.html, streamdeck.glb, streamdeck.glb.js, vendor/
- streamdeck-explainer.mp4 (11 s, 1280x720), contact-sheet.png, phone-430.jpg, stills/
- making-of.mp4 (14 s, 720x1280), making-of.html, making-of-contact.png, phone-430-making-of.jpg; stills/*-keyed.png are the background-keyed stills
- item4/5/6 comparisons, glb-inspection.txt
- fixes report: ../FIXES-REPORT.md

fixes in this version: the faint rectangle edge in the making-of is gone (stills keyed onto the sheet paper). the "FAIL not-a-blend" was a sampling mistake: run on each transition window, the state words crossfade (see FIXES-REPORT item 5).

known limits: no cutaway and no separating top plate. the body is one closed solid with no interior, seam or separate plate (glb-inspection.txt), so either would be faked. a real cutaway needs the model rebuilt as separate parts. the making-of shows the sheet being drawn, not the 3D model being built. no audio.
