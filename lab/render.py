"""Render lab/work/project.json to an mp4.

Also writes lab/work/resolved.jsonl: the value of every property at every output
frame, after keyframes and easing are resolved. This is the 'runtime' view of
the edit, the equivalent of computed CSS.
"""
import json, math, subprocess
from pathlib import Path
import numpy as np
import cv2

LAB = Path(__file__).resolve().parent
WORK = LAB / "work"; MEDIA = LAB / "media"
P = json.loads((WORK / "project.json").read_text())
W, H, FPS = P["canvas"]["width"], P["canvas"]["height"], P["canvas"]["fps"]
# picture area of each source (width, height, x, y): crops away letterbox bars
CONTENT = {"tears_of_steel_720p.mov": (1280, 534, 0, 0), "sintel_trailer-720p.mp4": (1280, 544, 0, 88)}
DEFAULTS = {"scale": 1.0, "crop_x": 0.5, "speed": 1.0, "shake": 0.0, "flash": 0.0, "rgb_split": 0.0, "fade": 0.0}

def ease(kind, u):
    if kind == "linear": return u
    if kind == "in": return u * u * u
    if kind == "out": return 1 - (1 - u) ** 3
    if kind == "inout": return 3 * u * u - 2 * u * u * u
    return 0.0  # hold

def value(kfs, t):
    if not kfs: return None
    if t <= kfs[0][0]: return kfs[0][1]
    for (ta, va, e), (tb, vb, _) in zip(kfs, kfs[1:]):
        if ta <= t < tb:
            return va + (vb - va) * ease(e, (t - ta) / (tb - ta))
    return kfs[-1][1]

def prop(seg, name, t):
    v = value(seg["keyframes"].get(name), t)
    return DEFAULTS[name] if v is None else v

def source_times(seg, nframes):
    """Integrate speed over the segment to get the source time at each output frame."""
    sub = 8; dt = 1 / FPS / sub; st = seg["source_in"]; out = []
    for i in range(nframes):
        out.append(st)
        for k in range(sub):
            st += prop(seg, "speed", (i + k / sub) / FPS) * dt
    return out

def load_range(src, t_a, t_b):
    cw_, ch_, cx_, cy_ = CONTENT[src]
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t_a:.3f}", "-i", str(MEDIA / src), "-t", f"{t_b - t_a + 0.1:.3f}",
           "-vf", f"crop={cw_}:{ch_}:{cx_}:{cy_}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, ch_, cw_, 3)
    fps = cv2.VideoCapture(str(MEDIA / src)).get(cv2.CAP_PROP_FPS)
    return fr, fps

total = int(round(P["audio"]["duration"] * FPS))
out_path = WORK / "edit.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-ss", str(P["audio"]["song_in"]), "-t", str(P["audio"]["duration"]), "-i", str(MEDIA / P["audio"]["file"]),
                        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_path)], stdin=subprocess.PIPE)
log = open(WORK / "resolved.jsonl", "w")
white = np.full((H, W, 3), 255, np.uint8)
frame_no = 0
segs = P["tracks"][0]["segments"]
for si, seg in enumerate(segs):
    f_a = int(round(seg["start"] * FPS))
    f_b = int(round((seg["start"] + seg["duration"]) * FPS)) if si + 1 < len(segs) else total
    nf = f_b - f_a
    if nf <= 0: continue
    sts = source_times(seg, nf)
    frames, sfps = load_range(seg["source"], min(sts), max(sts))
    for i in range(nf):
        lt = i / FPS
        r = {k: prop(seg, k, lt) for k in DEFAULTS}
        idx = min(len(frames) - 1, max(0, int(round((sts[i] - min(sts)) * sfps))))
        src = frames[idx]
        SRC_H, SRC_W = src.shape[:2]
        # 9:16 window inside the 16:9 source, shrunk by the zoom factor
        ch = SRC_H / r["scale"]; cw = ch * W / H
        cx = r["crop_x"] * SRC_W; cx = min(max(cx, cw / 2), SRC_W - cw / 2)
        k = H / ch
        sx = r["shake"] * math.sin(2 * math.pi * 13 * lt + si)
        sy = r["shake"] * math.sin(2 * math.pi * 17 * lt + 2 * si)
        M = np.float32([[k, 0, -(cx - cw / 2) * k + sx], [0, k, -(SRC_H / 2 - ch / 2) * k + sy]])
        img = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        d = int(round(r["rgb_split"]))
        if d:
            img[:, :, 2] = np.roll(img[:, :, 2], d, axis=1)
            img[:, :, 0] = np.roll(img[:, :, 0], -d, axis=1)
        if r["flash"] > 0.004:
            img = cv2.addWeighted(img, 1 - r["flash"], white, r["flash"], 0)
        if r["fade"] > 0.004:
            img = cv2.convertScaleAbs(img, alpha=1 - r["fade"])
        enc.stdin.write(img.tobytes())
        log.write(json.dumps({"frame": frame_no, "t": round(frame_no / FPS, 4), "segment": seg["id"], "source": seg["source"],
                              "source_t": round(sts[i], 4), **{k: round(v, 4) for k, v in r.items()}}) + "\n")
        frame_no += 1
enc.stdin.close(); enc.wait(); log.close()
print("rendered", frame_no, "frames ->", out_path)
