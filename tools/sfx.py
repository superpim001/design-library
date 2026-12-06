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
