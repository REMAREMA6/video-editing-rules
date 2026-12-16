"""Split each source clip pack into clips (picture-change detection) and make a labelled sheet."""
import sys, json, subprocess, numpy as np, glob, os
from PIL import Image, ImageDraw
M = "/workspaces/video-editing-rules/lab/media/v4"
out = {}
for f in sorted(glob.glob(f"{M}/src_*.mp4")):
    sid = os.path.basename(f)[4:-4]
    W, H = 96, 54
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps=10,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
    d = np.abs(np.diff(fr, axis=0)).mean((1, 2)); med = float(np.median(d))
    cuts = [0.0] + [round((i + 1) / 10, 1) for i in range(1, len(d) - 1) if d[i] > max(4 * med, 10) and d[i] >= d[i - 1] and d[i] >= d[i + 1]]
    dur = len(fr) / 10
    cl = [(a, b) for a, b in zip(cuts, cuts[1:] + [dur]) if b - a >= 0.5]
    out[sid] = [{"i": k, "start": a, "end": round(b, 1)} for k, (a, b) in enumerate(cl)]
    thumbs = []
    for k, (a, b) in enumerate(cl):
        t = (a + b) / 2
        p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=192:108", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not p: continue
        im = Image.open(__import__("io").BytesIO(p)).convert("RGB"); dr = ImageDraw.Draw(im)
        dr.rectangle([0, 0, 120, 14], fill=(0, 0, 0)); dr.text((2, 1), f"#{k} {a:.1f}-{b:.1f}", fill=(255, 255, 0))
        thumbs.append(im)
    n = 6; r = (len(thumbs) + n - 1) // n
    S = Image.new("RGB", (192 * n, 108 * max(r, 1)))
    for k, im in enumerate(thumbs): S.paste(im, ((k % n) * 192, (k // n) * 108))
    S.save(f"{M}/sheet_{sid}.jpg", quality=80)
    print(sid, len(cl), "clips")
json.dump(out, open(f"{M}/clips.json", "w"), indent=1)
