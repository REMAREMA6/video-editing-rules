# Measures the finished edit: finds cuts from the pixels, finds beats from the edit's own audio,
# and reports how far each beat lands after its cut (target about +100 ms).
import sys, subprocess, json, numpy as np, librosa
V = sys.argv[1]
W, H = 108, 192
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(np.diff(fr, axis=0)).mean((1, 2))
med = np.median(d)
cuts = [(i + 1) / 30 for i in range(1, len(d) - 1) if d[i] > max(4 * med, 12) and d[i] >= d[i - 1] and d[i] >= d[i + 1]]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", V, "-ac", "1", "-ar", "22050", "/tmp/m.wav"])
y, sr = librosa.load("/tmp/m.wav", sr=22050)
oenv = librosa.onset.onset_strength(y=y, sr=sr)
_, bt = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, units="frames")
beats = librosa.frames_to_time(bt, sr=sr); strength = oenv[bt]
plan = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
gaps, wts = [], []
for c in cuts:
    j = np.argmin(np.abs(beats - c)); g = beats[j] - c
    if abs(g) < 0.25: gaps.append(g); wts.append(strength[j])
gaps = np.array(gaps); wts = np.array(wts)
half = len(gaps) // 2
print(json.dumps({"cuts_found": len(cuts), "planned_cuts": len(plan["segments"]) - 1 if plan else None,
                  "beats_found": len(beats), "tempo_bpm": round(60 / np.median(np.diff(beats)), 1),
                  "lead_ms_weighted": round(float((gaps * wts).sum() / wts.sum()) * 1000, 1),
                  "lead_ms_first_half": round(float(np.median(gaps[:half])) * 1000, 1),
                  "lead_ms_second_half": round(float(np.median(gaps[half:])) * 1000, 1),
                  "flash_peak_jump": round(float(d.max()), 1), "typical_frame_change": round(float(med), 2)}, indent=1))
