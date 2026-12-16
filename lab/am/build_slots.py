"""Fill every media slot of an Alight Motion project with footage we have, and fit a song.

Each video slot needs (outTime - inTime) ms of source, or its on-screen duration x speed.
Picture slots get video too. Plasma / light-leak / PNG assets are generated or left out.
The song is time-stretched to the edit's tempo, and shifted so beats land LEAD seconds
after the cuts (picture first, then the beat).

usage: build_slots.py project.xml shots.json media_dir song.mp3 song_bpm out.json
"""
import sys, json, random
import xml.etree.ElementTree as ET
import numpy as np

xml_path, shots_path, media_dir, song, song_bpm, out = sys.argv[1:7]
song_bpm = float(song_bpm)
EDIT_BPM, GRID_OFFSET_MS, LEAD = 139.75, 240.0, 0.10
random.seed(3)

root = ET.parse(xml_path).getroot()
shots = [s for s in json.load(open(shots_path)) if s["luma"] > 35 and s["end"] - s["start"] >= 0.6]
CREDITS = {"tears_of_steel_720p.mov": 595.0, "sintel_trailer-720p.mp4": 44.0}
shots = [s for s in shots if s["end"] <= CREDITS.get(s["source"], 1e9)]
busy = sorted(shots, key=lambda s: -s["motion"])

# what each media uri needs
need, labels = {}, {}
for e in root.iter():
    u = e.get("fillVideo") or e.get("fillImage")
    if not u: continue
    labels[u] = e.get("label", "")
    d = float(e.get("endTime", 0)) - float(e.get("startTime", 0))
    sp = float(e.get("speed", 1))
    src = (float(e.get("outTime")) - float(e.get("inTime", 0))) if e.get("outTime") else d * sp
    need[u] = max(need.get(u, 0), src / 1000 + 0.2)

media, gen, used = {}, {}, set()
for u, lab in labels.items():
    l = lab.lower()
    if "plasma" in l: gen[u] = "plasma"; continue
    if "overlay" in l: gen[u] = "lightleak"; continue
    if l.endswith(".png") or u.endswith("1000030996"): gen[u] = "none"; continue   # cut-out PNG / hidden reference video
    pool = [s for s in busy if s["end"] - s["start"] >= need[u] and id(s) not in used] or busy
    s = random.choice(pool[:15])
    used.add(id(s))
    media[u] = {"file": f"{media_dir}/{s['source']}", "in": round(s["start"] + 0.05, 3), "label": lab,
                "needs_s": round(need[u], 2), "shot": [s["start"], s["end"]]}

# song: stretch to the edit tempo, then shift so a beat lands LEAD s after the grid cuts
import librosa
y, sr = librosa.load(song, sr=22050, mono=True)
tempo = EDIT_BPM / song_bpm
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
rms = librosa.feature.rms(y=y)[0]; rt = librosa.frames_to_time(np.arange(len(rms)), sr=sr)
# pick a beat where energy jumps (a drop) and put it at the start of the main section (6.266 s)
e_beat = np.array([rms[(rt >= b) & (rt < b + 2)].mean() if ((rt >= b) & (rt < b + 2)).any() else 0 for b in beats])
e_prev = np.array([rms[(rt >= b - 4) & (rt < b)].mean() if ((rt >= b - 4) & (rt < b)).any() else 0 for b in beats])
cand = [i for i, b in enumerate(beats) if b > 12 and b < len(y) / sr - 20]
i = max(cand, key=lambda i: e_beat[i] - e_prev[i])
drop_song = beats[i]                       # seconds in the original song
edit_time = 6.266 + LEAD                   # where that beat should sound in the edit
offset = drop_song - edit_time * tempo     # ffmpeg reads the original from here, then atempo
cfg = {"media": media, "generated": gen, "text_replace": {"ROBO": "CR7"},
       "fonts": {"default": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "ARIALBI": "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf"},
       "audio": {"file": song, "offset": round(float(offset), 3), "tempo": round(tempo, 5),
                 "note": f"song {song_bpm} bpm stretched x{tempo:.4f} to {EDIT_BPM}; beat at {drop_song:.2f}s placed {LEAD}s after the 6.266s cut"}}
json.dump(cfg, open(out, "w"), indent=1)
print(len(media), "video slots,", len(gen), "generated;", cfg["audio"]["note"], "offset", cfg["audio"]["offset"])
