# beats.py   usage: python beats.py audio/track.wav > beats.json
import sys, json
import numpy as np, librosa

y, sr = librosa.load(sys.argv[1], sr=None, mono=True)
tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
beats = librosa.frames_to_time(beat_frames, sr=sr)
onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")

json.dump({
    "bpm": round(float(np.atleast_1d(tempo)[0]), 2),
    "beats": [round(float(b), 3) for b in beats],           # cuts and state changes
    "downbeats": [round(float(b), 3) for b in beats[::4]],  # big moments (assumes beat 0 is a downbeat)
    "onsets": [round(float(o), 3) for o in onsets],          # exact hits for sound effects
}, sys.stdout, indent=1)
