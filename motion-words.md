# jose's words to the check

jose describes motion in plain feel words. this table turns a feel word into the check to run first. a guide, not a rule: confirm on the real screen before answering. none of these rows has been checked against our own apps yet.

(jose yes 2026-12-02 via MOMO, bookmark #55, item 5; pointer in rules.md critique)

| what jose says | what it usually means | check first | source |
|---|---|---|---|
| "feels dead when I let go" | no release physics | does the release velocity carry the thing forward | docs prompt list |
| "jumps when I let go halfway" | drag can't be interrupted, or a wrong release | grab it mid-move and release at different speeds | docs prompt list |
| "the others jump into place" | a list reorder with no choreography | do the other items move, or snap | docs prompt list |
| "flashes gray when I tap" | the browser tap highlight | tap highlight off, own pressed state | docs prompt list |
| "trails the keys" | motion on a keyboard action | keyboard actions get no animation (frequency tiers) | docs prompt list |
| "jumps around when it loads" | layout shift | layout shift report (piano-coach-ui.md) | docs prompt list |
| "sluggish" | too long a duration, or a delay on something used all day | tier and duration of that element | docs prompt list |
| "page zooms in on the input" | input text under 16 px | input font size | docs prompt list; repo mobile-native |
| "the button feels dead when I press it" | no press feedback | a pressed state on pointer-down (the repo suggests about 100 to 160 ms, ease-out, a slight scale-down) | repo mobile-native |
| "it lags when I tap" | delayed tap response | feedback on pointer-down, `touch-action: manipulation` | repo mobile-native |
| "the hover stays stuck after I tap" | hover styles on a touch screen | hover gated by `(hover: hover) and (pointer: fine)` | repo mobile-native |
| "the whole page bounces or reloads when I scroll" | overscroll or pull to refresh on the root | `overscroll-behavior` on the root and inner scrollers | repo mobile-native |

source: emil kowalski skills pack, https://github.com/emilkowalski/skills commit f2a50de (MIT), and its docs at https://aiforui.dev/skills (catalog dated 2026-12-01), written in our own words.
