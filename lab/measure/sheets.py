"""Frame sheets for checking edits by eye (run on GitHub Actions).

For each video: an overview sheet (one frame every 0.5 s) and a transition sheet
(every frame of the first zoom/spin transitions, from the measured *_video.json).
Video URLs are read from the measure job files, so this matches what was measured.
"""
import json, os, subprocess, sys
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "sheets"); os.makedirs(OUT, exist_ok=True)
WORK = os.path.join(HERE, "_work"); os.makedirs(WORK, exist_ok=True)
urls = {}
for root, _, files in os.walk(os.path.join(HERE, "jobs")):
    for f in files:
        if f.endswith(".json"):
            for v in json.load(open(os.path.join(root, f)))["videos"]:
                urls[v["name"]] = v["url"]

def frames(path):
    cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS); out = []
    while True:
        ok, f = cap.read()
        if not ok: break
        out.append(cv2.resize(f, (320, 180), interpolation=cv2.INTER_AREA))  # small copies only, to save memory
    return fps, out

def label(img, text):
    cv2.rectangle(img, (0, 0), (8 * len(text) + 6, 16), (0, 0, 0), -1)
    cv2.putText(img, text, (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1, cv2.LINE_AA)
    return img

def grid(tiles, cols):
    h, w = tiles[0].shape[:2]; rows = (len(tiles) + cols - 1) // cols
    g = np.zeros((rows * h, cols * w, 3), np.uint8)
    for i, t in enumerate(tiles): g[(i // cols) * h:(i // cols + 1) * h, (i % cols) * w:(i % cols + 1) * w] = t
    return g

for name in sys.argv[1:]:
    path = os.path.join(WORK, name + ".mp4")
    subprocess.run(["curl", "-sfL", "-o", path, urls[name]], check=True)
    fps, fr = frames(path)
    n = len(fr); print(name, n, "frames", fps, "fps", flush=True)
    tiles = []
    for k in range(int(n / fps / 0.5) + 1):
        i = min(int(round(k * 0.5 * fps)), n - 1)
        tiles.append(label(fr[i].copy(), f"{k*0.5:.1f}s"))
    cv2.imwrite(os.path.join(OUT, f"{name}_overview.jpg"), grid(tiles, 6), [cv2.IMWRITE_JPEG_QUALITY, 82])
    tr = json.load(open(os.path.join(HERE, "results", name + "_video.json")))["transitions"]
    pick = [t for t in tr if t["kind"] in ("zoom_blur", "zoom_move", "spin_blur") and t["frames"] >= 4][:6]
    rows = []
    for t in pick:
        a = max(int(round(t["start"] * fps)) - 2, 0); b = min(int(round(t["end"] * fps)) + 2, n - 1)
        idx = list(range(a, b + 1))[:16]
        row = [label(cv2.resize(fr[i], (200, 112)), f"{i/fps:.2f}") for i in idx]
        row += [np.zeros_like(row[0])] * (16 - len(row))
        row[0] = label(row[0].copy(), f"{t['kind']} {t['start']:.1f}s rot{t['peak_rot']:.1f}")
        rows.append(np.hstack(row))
    if rows:
        cv2.imwrite(os.path.join(OUT, f"{name}_transitions.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82])
    print(name, "transitions shown", len(rows), flush=True)
