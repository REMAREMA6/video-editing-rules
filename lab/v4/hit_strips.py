"""For each clip: frames every 0.2 s around Gemini's key moment, plus the motion peak, on one sheet.

Rows = clips. Each frame is labelled with its source time, so the hit frame can be read off by eye.
Writes hits_motion.json (motion peak per clip) and hit_sheet_N.jpg.
"""
import json, subprocess, io, numpy as np, cv2
from PIL import Image, ImageDraw
M = "/workspaces/video-editing-rules/lab/media/v4"
S = {"F42": f"{M}/src_F42fW1CfHxk.mp4", "MBF": f"{M}/src_mbfxxhPYHAE.mp4", "P5U": f"{M}/src_p5Uf4k44E3w.mp4"}
CLIPS = [  # name, src, clip start, clip end, Gemini key
    ("goal_juve", "F42", 27.8, 33.8, 32.0), ("jump", "F42", 16.6, 22.8, 19.8), ("point", "F42", 34.8, 38.7, 36.5),
    ("juve_celeb", "MBF", 32.0, 35.6, 33.0), ("utd_celeb", "MBF", 35.6, 37.5, 36.4), ("shirtless_rm", "MBF", 24.5, 32.0, 27.5),
    ("arms_spread", "F42", 44.5, 48.8, 45.5), ("juve_scream", "MBF", 43.4, 48.5, 46.2), ("flex_post", "F42", 48.8, 52.8, 50.0),
    ("portugal_shirtless", "MBF", 176.5, 189.5, 180.0), ("header", "F42", 52.8, 55.8, 54.0), ("bicycle", "F42", 60.5, 62.8, 61.5),
    ("zidane", "P5U", 10.4, 15.0, 12.0), ("buffon", "P5U", 15.0, 18.4, 16.5), ("wide_celeb", "MBF", 55.6, 69.5, 60.5),
    ("chest", "F42", 65.8, 67.8, 66.5),
]
STEP, HALF, TW, TH = 0.2, 1.2, 128, 72

def frames(path, t0, t1, fps=10, w=160, h=90):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.2f}", "-i", path, "-t", f"{t1 - t0:.2f}", "-vf",
                          f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)

out, rows = {}, []
for name, s, a, b, key in CLIPS:
    t0, t1 = max(a + 0.05, key - HALF), min(b - 0.05, key + HALF)
    fr = frames(S[s], t0, t1)
    d = np.abs(np.diff(fr, axis=0)).mean((1, 2)) if len(fr) > 2 else np.zeros(1)
    pk = t0 + (int(np.argmax(d)) + 1) / 10
    out[name] = {"src": s, "gemini_key": key, "window": [round(t0, 2), round(t1, 2)], "motion_peak": round(float(pk), 2),
                 "motion_by_tenth": [round(float(x), 1) for x in d]}
    row = Image.new("RGB", (TW * 13, TH), (0, 0, 0)); dr = ImageDraw.Draw(row)
    dr.text((4, 4), name[:16], fill=(255, 255, 0)); dr.text((4, 20), f"G {key}", fill=(255, 255, 255)); dr.text((4, 36), f"M {pk:.1f}", fill=(0, 255, 255))
    ts = [round(t0 + i * STEP, 2) for i in range(int((t1 - t0) / STEP) + 1)][:12]
    for j, t in enumerate(ts):
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", S[s], "-frames:v", "1", "-vf", f"scale={TW}:{TH}",
                              "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not png: continue
        im = Image.open(io.BytesIO(png)).convert("RGB"); d2 = ImageDraw.Draw(im)
        d2.rectangle([0, 0, 36, 11], fill=(0, 0, 0)); d2.text((2, 0), f"{t:.1f}", fill=(255, 255, 0))
        row.paste(im, (TW * (j + 1), 0))
    rows.append(row)
for k in range(0, len(rows), 8):
    part = rows[k:k + 8]; S2 = Image.new("RGB", (TW * 13, TH * len(part)))
    for i, r in enumerate(part): S2.paste(r, (0, TH * i))
    S2.save(f"{M}/hit_sheet_{k // 8}.jpg", quality=85)
json.dump(out, open(f"{M}/hits_motion.json", "w"), indent=1)
print({k: (v["gemini_key"], v["motion_peak"]) for k, v in out.items()})
