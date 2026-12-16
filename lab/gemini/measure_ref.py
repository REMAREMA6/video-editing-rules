"""Direct measurements of a finished edit, to check Gemini's answers against.

usage: python3 measure_ref.py VIDEO OUT.json
Measures: cut times (picture change), flashes (sudden bright frames), beats and tempo (audio),
the loudest moment, and how far each cut sits from the nearest beat.
"""
import sys, json, subprocess, numpy as np, librosa

V, OUT = sys.argv[1], sys.argv[2]
FPS = 30
W, H = 160, 90
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", f"fps={FPS},scale={W}:{H},format=gray",
                      "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
bright = fr.mean((1, 2))
d = np.abs(np.diff(fr, axis=0)).mean((1, 2))
med = float(np.median(d))
# a flash: a frame much brighter than the frames around it
flashes = [round(i / FPS, 2) for i in range(2, len(bright) - 2)
           if bright[i] - min(bright[i - 2], bright[i + 2]) > 40 and bright[i] > 150]
cuts = []
for i in range(1, len(d) - 1):
    if d[i] > max(5 * med, 14) and d[i] >= d[i - 1] and d[i] >= d[i + 1]:
        t = round((i + 1) / FPS, 2)
        if not any(abs(t - f) < 0.07 for f in flashes) and (not cuts or t - cuts[-1] > 0.12):
            cuts.append(t)

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V, "-ac", "1", "-ar", "22050", "/tmp/ref.wav"])
y, sr = librosa.load("/tmp/ref.wav", sr=22050)
oenv = librosa.onset.onset_strength(y=y, sr=sr)
tempo, bt = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, units="frames")
beats = librosa.frames_to_time(bt, sr=sr)
rms = librosa.feature.rms(y=y)[0]
rt = librosa.frames_to_time(np.arange(len(rms)), sr=sr)
win = int(1.0 * sr / 512)
loud = np.convolve(rms, np.ones(win) / win, mode="same")

def near_beat(t):
    j = int(np.argmin(np.abs(beats - t))); return round(float(beats[j] - t), 3)

gaps = [near_beat(c) for c in cuts]
on_beat = [g for g in gaps if abs(g) < 0.15]
shots = [round(b - a, 2) for a, b in zip([0.0] + cuts, cuts + [round(len(fr) / FPS, 2)])]
res = {
    "video": V, "duration_s": round(len(fr) / FPS, 2), "tempo_bpm": round(float(np.atleast_1d(tempo)[0]), 1),
    "beats": [round(float(b), 2) for b in beats],
    "cuts": cuts, "cut_count": len(cuts), "shot_lengths_s": shots,
    "median_shot_s": round(float(np.median(shots)), 2),
    "cuts_within_150ms_of_beat": f"{len(on_beat)}/{len(cuts)}",
    "median_beat_minus_cut_ms": round(float(np.median(on_beat)) * 1000, 1) if on_beat else None,
    "flashes": flashes,
    "loudest_1s_at": round(float(rt[int(np.argmax(loud))]), 2),
    "loudness_by_second": [round(float(loud[(rt >= s) & (rt < s + 1)].mean()), 3) for s in range(int(rt[-1]))],
}
json.dump(res, open(OUT, "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ("beats", "loudness_by_second", "shot_lengths_s")}, indent=1))
