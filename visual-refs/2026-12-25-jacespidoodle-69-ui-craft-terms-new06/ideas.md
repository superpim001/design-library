# Ideas: @JaceSpidoodle UI/UX craft terms (bookmark new #6)

General, reusable takeaways for UI critique and build briefs across any app or subject. Reference only; nothing here changes rules.md.

1. **Name the craft, don't say "make it smooth".** Replace vague feel words with the exact term: "add touch slop", "make the menu interruptible", "optically center the play icon". This matches motion-words.md, which already maps Jose's feel words to checks.
2. **Use 2-3 terms per brief, not the whole list.** A comment on the post says picking the 2-3 most painful terms works best; dumping dozens makes the model lose focus. Pair each term with the screen, the moment, and a pass/fail check.
3. **Critique checklist by layer.** When reviewing any screen, walk the layers: touch and input (slop, hysteresis, pointer capture/cancel), speed (perceived latency, optimistic update, progressive rendering), continuity (scroll anchoring, restoration, focus management), attention (change blindness, salience, figure-ground), type craft (optical alignment and centering, baseline, overshoot, tabular figures), ergonomics (Fitts, steering law), accessibility (Dynamic Type, situational impairment).
4. **Type craft is the visible win on stills.** Optical alignment, optical centering, baseline alignment, overshoot and tabular figures show up in a before/after still, so they are easy to prove in a mock.
5. **Continuity terms catch bugs stills miss.** Scroll anchoring, scroll restoration, focus management and state restoration only show in flows; check them in a click-through, not a screenshot.
6. **Attention terms explain "I didn't notice".** Change blindness and inattentional blindness say why a silent update or a corner notice fails; fix by animating or placing the change where the eye already is.
7. **AI features get their own three words.** Mixed-initiative, adjustable autonomy and trust calibration fit any assistant or agent UI: who leads, how much it does alone, and whether it shows how sure it is.
8. **Don't reinvent platform behavior.** A comment notes touch behavior often belongs to the component library; ask for the platform default first, and name a term only where the default falls short.
