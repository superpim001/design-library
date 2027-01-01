# glossaries

Index of every glossary in this folder. Any bot building something can start here and open the glossary for its domain. Each glossary defines every term in plain English; a bare list of words is not a glossary.

| glossary | file | what it covers | terms | check |
|---|---|---|---|---|
| core film and design glossary | [glossary.md](glossary.md) | Jose's approved 30 words for shots, camera, lens, light, editing, sound, type, layout and color. Each has a picture, a brief phrase and a json entry in entries/. Phone page: [page/glossary.html](page/glossary.html) | 30 | `python3 glossary-lint.py check` (G1 to G6) |
| UI/UX craft glossary | [ui-ux-craft.md](ui-ux-craft.md) | Touch feel, speed and motion, state and continuity, reliability, cognition, navigation, attention, ergonomics, type craft, accessibility and AI interaction. From @JaceSpidoodle's post (bookmark new #6, 2026-12-25) | 70 | `python3 glossary-lint.py check` (M1 to M6) |
| game-dev glossary | [domains/game-dev.md](domains/game-dev.md) | 308 game-development terms in 19 categories: game feel, motivation, responsiveness, interface, multiplayer, systems, testing, performance, light, shadows, materials, reflections, sky and water, camera, anti-aliasing, geometry, nature, audio, production. From @ziwenxu_ and z-stack (bookmark new #8, 2026-12-25). Plus the atlas extra card Sys Correctness. | 308 | `python3 glossary-lint.py check` (M1 to M6) |
| animation and motion glossary | [domains/animation-motion.md](domains/animation-motion.md) | Animation, motion graphics, filmmaking and AI video in 26 categories: timing, principles, acting, camera, lens, transitions, lighting, colour, styles, effects, sound, AI controls, quality checks and delivery. Nolan can use it for filmmaking shot lists, camera, lighting and editing. From @pratishhhhh (2027-01-01) | 530 | `python3 glossary-lint.py check` (M1 to M6) |

Domain glossaries for other fields (for example video games) go in `domains/` when they are added, with one row added to this table.

## how to use

- Cite a term by its name, and keep its meaning as written here.
- In a brief or critique, use the 2 or 3 terms that matter most, each tied to the screen it applies to and a check.
- After editing a glossary, run `python3 glossary-lint.py check` from this folder and expect `RESULT: 0 checks failed`.

## rules

- Every term has a definition, when to use, what it looks like, and a good / bad check.
- No duplicate terms inside one glossary.
- Jose approved the core 30 as is (2026-12-09). They stay unchanged; new UI/UX terms live in ui-ux-craft.md.
