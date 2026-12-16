"""Build an edit project file (the 'source code' of the edit) from the analysis.

Style: TikTok-style beat edit. Calm bars get slow push-ins, mid bars cut on
every beat with zoom punches, high-energy bars cut on beats and half-beats
with velocity ramps, shake, flashes and RGB split on the downbeats.

Writes lab/work/project.json.
"""
import json, random
from pathlib import Path
import numpy as np

LAB = Path(__file__).resolve().parent
WORK = LAB / "work"
random.seed(7)

LENGTH_S = 28.0
FPS = 30
W, H = 720, 1280

song = json.loads((WORK / "song.json").read_text())
shots = json.loads((WORK / "shots.json").read_text())
beats = np.array(song["beats"]); energy = np.array(song["beat_energy"]); hit = np.array(song["beat_hit"])
beat_len = float(np.median(np.diff(beats)))
n = int(round(LENGTH_S / beat_len)); n -= n % 4

# pick a window that builds up: quieter start, loud second half, starting on a bar
best, start_i = -9, 0
for i in range(0, len(beats) - n - 1, 4):
    score = energy[i + n // 2:i + n].mean() - 0.6 * energy[i:i + n // 4].mean()
    if score > best:
        best, start_i = score, i
win = list(range(start_i, start_i + n + 1))
t0 = float(beats[start_i])

# usable shots: not too dark, not credits
# credits: Tears of Steel from ~600 s, Sintel trailer title cards from ~44 s
CREDITS = {"tears_of_steel_720p.mov": 595.0, "sintel_trailer-720p.mp4": 44.0}
pool = [s for s in shots if s["luma"] > 35 and s["end"] - s["start"] >= 1.0 and s["end"] <= CREDITS[s["source"]]]
calm = sorted(pool, key=lambda s: s["motion"])[: len(pool) // 2]
busy = sorted(pool, key=lambda s: -s["motion"])[: len(pool) // 2]
used = set()

def take(group, need):
    cands = [s for s in group if id(s) not in used and s["end"] - s["start"] >= need + 0.1]
    if not cands:
        cands = [s for s in pool if s["end"] - s["start"] >= need + 0.1]
    s = random.choice(cands[:12] if len(cands) > 12 else cands)
    used.add(id(s))
    src_in = round(random.uniform(s["start"] + 0.05, s["end"] - need - 0.05), 3)
    return s, src_in

def level(bar_start):
    e = energy[bar_start:bar_start + 4].mean()
    return "low" if e < 0.45 else ("mid" if e < 0.72 else "high")

# cut points (in song time) per bar
cuts = []  # (time, beat_index_in_window, level, is_downbeat, hit)
for b in range(start_i, start_i + n, 4):
    lv = level(b)
    for k in range(4):
        bi = b + k
        if lv == "low" and k % 2:
            continue
        cuts.append((float(beats[bi]), bi, lv, k == 0, float(hit[bi])))
        if lv == "high" and k % 2 == 1:
            cuts.append((float(beats[bi] + beat_len / 2), bi, lv, False, float(hit[bi]) * 0.7))
end_t = float(beats[start_i + n])

segments = []
for j, (t, bi, lv, down, h) in enumerate(cuts):
    t_next = cuts[j + 1][0] if j + 1 < len(cuts) else end_t
    dur = round(t_next - t, 4)
    kf = {}
    if lv == "low":
        kf["scale"] = [[0, 1.0, "linear"], [dur, 1.08, "hold"]]
        a = random.choice([0.35, 0.65]); kf["crop_x"] = [[0, a, "inout"], [dur, 1 - a, "hold"]]
        kf["speed"] = [[0, 1.0, "hold"]]
        need = dur
    elif lv == "mid":
        kf["scale"] = [[0, 1.14, "out"], [min(0.22, dur), 1.0, "hold"]]
        kf["crop_x"] = [[0, 0.5, "hold"]]
        kf["speed"] = [[0, 1.0, "hold"]]
        need = dur
    else:
        kf["scale"] = [[0, 1.24, "out"], [min(0.16, dur), 1.04, "linear"], [dur, 1.10, "hold"]]
        kf["crop_x"] = [[0, 0.5, "hold"]]
        if dur >= beat_len * 0.9:   # velocity ramp: fast, then slow-mo
            kf["speed"] = [[0, 2.4, "hold"], [dur * 0.35, 2.4, "inout"], [dur * 0.6, 0.35, "hold"]]
            need = 2.4 * dur * 0.35 + (2.4 + 0.35) / 2 * dur * 0.25 + 0.35 * dur * 0.4
        else:
            kf["speed"] = [[0, 1.0, "hold"]]
            need = dur
        if h > 0.5:
            kf["shake"] = [[0, 16.0, "out"], [min(0.28, dur), 0.0, "hold"]]
    if down and lv != "low":
        kf["flash"] = [[0, 0.85, "out"], [min(0.13, dur), 0.0, "hold"]]
    if down and lv == "high":
        kf["rgb_split"] = [[0, 10.0, "out"], [min(0.18, dur), 0.0, "hold"]]
    shot, src_in = take(calm if lv == "low" else busy, need)
    segments.append({
        "id": f"s{j:02d}", "start": round(t - t0, 4), "duration": dur,
        "section": lv, "on_beat": int(bi - start_i), "downbeat": down,
        "source": shot["source"], "source_in": src_in, "keyframes": kf,
    })

# fade out over the last 10 frames
segments[-1]["keyframes"]["fade"] = [[0, 0.0, "hold"], [max(0, segments[-1]["duration"] - 10 / FPS), 0.0, "linear"], [segments[-1]["duration"], 1.0, "hold"]]

project = {
    "format": "lab-edit-project/0.1",
    "note": "Source file of a test edit. Keyframes are [time_in_segment_s, value, ease_to_next]; ease is linear|in|out|inout|hold.",
    "canvas": {"width": W, "height": H, "fps": FPS},
    "audio": {"file": song["file"], "song_in": round(t0, 4), "duration": round(end_t - t0, 4), "tempo_bpm": round(song["tempo_bpm"], 2)},
    "properties": {
        "scale": "zoom factor of the source inside the 9:16 frame (1 = source height fills frame)",
        "crop_x": "horizontal centre of the 9:16 window across the 16:9 source, 0..1",
        "speed": "playback rate of the source (1 = normal)",
        "shake": "shake amplitude in output pixels",
        "flash": "white overlay opacity 0..1",
        "rgb_split": "red/blue channel offset in output pixels",
        "fade": "black overlay opacity 0..1",
    },
    "tracks": [{"type": "video", "segments": segments}],
}
(WORK / "project.json").write_text(json.dumps(project, indent=1))
from collections import Counter
print("window", round(t0, 2), "->", round(end_t, 2), "s; segments", len(segments), Counter(s["section"] for s in segments))
