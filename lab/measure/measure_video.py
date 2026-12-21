"""Tool-agnostic visual measurement of a finished edit.

Reads only the decoded frames. Nothing here knows which editor made the video.

usage: python3 measure_video.py VIDEO OUT.json [--fps 30]

Layer 1, per frame (sampled at --fps, analysed at 480x270):
  sharp      Laplacian variance relative to the median of the video (1 = normal, 0.2 = very blurred)
  radial     blur direction around the best centre: +1 = zoom (radial) blur, -1 = spin blur, 0 = none
  cx, cy     that centre, as a fraction of width / height
  zoom       picture scale change per frame from optical flow (+ = zooming in)
  rot        rotation per frame in degrees (+ = anticlockwise)
  pan        sideways movement per frame, as a fraction of the width
  jitter     high-frequency part of the pan (camera shake), fraction of the width
  bright     mean brightness 0..255;  white = share of near-white pixels
  sat, hue   mean saturation 0..1 and mean hue in degrees (colour look)
  chroma     red/blue channel misalignment in pixels at 1920 width (colour split)
  vignette   corner brightness / centre brightness
  bars       share of the height covered by black bars (letterbox)
  change     frame-to-frame histogram distance (0..1), for shot changes

Layer 2, events:
  shots        hard changes of picture
  transitions  windows where the picture is blurred, warped, flashed or split; for each one:
               start, end, frames, kind (zoom_blur / zoom_move / spin_blur / directional_blur / flash / glitch / soft),
               centre, strength, peak zoom and rotation, colour split, brightness change
  flashes      single white-ish frames
  shake        windows of strong jitter
"""
import sys, json, subprocess, math, numpy as np, cv2

V, OUT = sys.argv[1], sys.argv[2]
FPS = float(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 30.0
W, H = 480, 270
w2, h2 = 240, 135

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo",
                      "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
N = len(frames)

# candidate centres for the blur-direction test (5x5 grid over the middle 60%)
yy, xx = np.mgrid[0:h2, 0:w2].astype(np.float32)
CENTRES = [(cx, cy) for cy in np.linspace(0.2, 0.8, 5) for cx in np.linspace(0.2, 0.8, 5)]
ANG = []
for cx, cy in CENTRES:
    dx, dy = xx - cx * w2, yy - cy * h2
    r = np.hypot(dx, dy) + 1e-3
    m = (r > 6).astype(np.float32)          # ignore the centre itself
    ANG.append((dx / r, dy / r, m))

def blur_direction(gray_small):
    gx = cv2.Sobel(gray_small, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray_small, cv2.CV_32F, 0, 1, ksize=3)
    best = (0.0, 0.5, 0.5)
    for (c, s, m), (cx, cy) in zip(ANG, CENTRES):
        gr = gx * c + gy * s
        gt = -gx * s + gy * c
        er, et = float((gr * gr * m).sum()), float((gt * gt * m).sum())
        a = (et - er) / (et + er + 1e-6)     # zoom blur wipes radial gradients -> a > 0
        if abs(a) > abs(best[0]): best = (a, cx, cy)
    return best

def chroma_split(img):
    b = img[..., 0].astype(np.float32); r = img[..., 2].astype(np.float32)
    if b.std() < 8 or r.std() < 8: return 0.0          # flat / dark frame: no reliable answer
    (sx, sy), resp = cv2.phaseCorrelate(b, r)
    d = math.hypot(sx, sy)
    if resp < 0.08 or d > 30: return 0.0                 # weak or impossible match
    return d * (1920 / W)

def flow_params(a, b):
    f = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 3, 13, 3, 5, 1.1, 0)
    u, v = f[..., 0], f[..., 1]
    X = xx - w2 / 2; Y = yy - h2 / 2
    # least-squares similarity motion: u = s*X - r*Y + tx, v = r*X + s*Y + ty
    n = X.size; sxx = float((X * X + Y * Y).sum())
    tx, ty = float(u.mean()), float(v.mean())
    s = float(((u - tx) * X + (v - ty) * Y).sum()) / sxx
    r = float(((v - ty) * X - (u - tx) * Y).sum()) / sxx
    return s, math.degrees(r), tx / w2, ty / w2

rows = []
prev_small, prev_hist = None, None
lap_all = []
for i in range(N):
    img = frames[i]
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    small = cv2.resize(gray, (w2, h2), interpolation=cv2.INTER_AREA)
    lap = float(cv2.Laplacian(gray, cv2.CV_32F).var()); lap_all.append(lap)
    a, cx, cy = blur_direction(small.astype(np.float32))
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    S = hsv[..., 1].astype(np.float32) / 255; Hh = hsv[..., 0].astype(np.float32) * 2
    msk = S > 0.2
    hue = float(math.degrees(math.atan2(np.sin(np.radians(Hh[msk])).mean(), np.cos(np.radians(Hh[msk])).mean())) % 360) if msk.sum() > 100 else None
    rowmean = gray.mean(1)
    top = int(np.argmax(rowmean > 14)) if (rowmean > 14).any() else H
    bot = int(np.argmax(rowmean[::-1] > 14)) if (rowmean > 14).any() else H
    cen = gray[H // 4:3 * H // 4, W // 4:3 * W // 4].mean() + 1e-3
    corners = np.concatenate([gray[:H // 6, :W // 6].ravel(), gray[:H // 6, -W // 6:].ravel(),
                              gray[-H // 6:, :W // 6].ravel(), gray[-H // 6:, -W // 6:].ravel()]).mean()
    hist = cv2.calcHist([hsv], [0, 1], None, [16, 8], [0, 180, 0, 256]); cv2.normalize(hist, hist)
    change = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA)) if prev_hist is not None else 0.0
    zoom = rot = px = py = 0.0
    if prev_small is not None:
        zoom, rot, px, py = flow_params(prev_small, small)
    rows.append({"t": round(i / FPS, 3), "lap": lap, "radial": round(a, 3), "cx": cx, "cy": cy,
                 "zoom": round(zoom, 4), "rot": round(rot, 3), "pan": round(math.hypot(px, py), 4), "panx": px, "pany": py,
                 "bright": round(float(gray.mean()), 1), "white": round(float((gray > 235).mean()), 3),
                 "sat": round(float(S.mean()), 3), "hue": round(hue, 1) if hue is not None else None,
                 "chroma": round(chroma_split(img), 1), "vignette": round(float(corners / cen), 3),
                 "bars": round((top + bot) / H, 3), "change": round(change, 3)})
    prev_small, prev_hist = small, hist

med_lap = float(np.median(lap_all)) or 1.0
for r in rows: r["sharp"] = round(r.pop("lap") / med_lap, 3)
# jitter = pan minus its smoothed version
px = np.array([r["panx"] for r in rows]); py = np.array([r["pany"] for r in rows])
k = 7; sm = lambda x: np.convolve(x, np.ones(k) / k, mode="same")
jit = np.hypot(px - sm(px), py - sm(py))
for r, j in zip(rows, jit): r["jitter"] = round(float(j), 4); r.pop("panx"); r.pop("pany")

def arr(key): return np.array([r[key] if r[key] is not None else np.nan for r in rows], dtype=float)
sharp, radial, chroma, white, bright, change, zoomv, rotv = map(arr, ["sharp", "radial", "chroma", "white", "bright", "change", "zoom", "rot"])
base_radial = float(np.nanmedian(radial)); base_chroma = float(np.nanmedian(chroma))

# shots: big histogram jumps
ch_th = max(0.35, float(np.nanmedian(change)) * 4)
shots = [rows[i]["t"] for i in range(1, N - 1) if change[i] > ch_th and change[i] >= change[i - 1] and change[i] >= change[i + 1]]
# flashes: a frame much brighter than its neighbours or mostly white
flashes = [rows[i]["t"] for i in range(2, N - 2) if (white[i] > 0.35 or bright[i] - min(bright[i - 2], bright[i + 2]) > 45)]

# transitions: frames that are blurred, warped, flashed or split
flag = (sharp < 0.45) | (np.abs(radial - base_radial) > 0.18) | (chroma > base_chroma + 6) | (white > 0.35) | (np.abs(zoomv) > 0.03) | (np.abs(rotv) > 1.5)
trans, i = [], 0
while i < N:
    if not flag[i]: i += 1; continue
    j = i
    while j + 1 < N and (flag[j + 1] or (j + 2 < N and flag[j + 2])): j += 1
    seg = slice(i, j + 1)
    ra = float(np.nanmean(radial[seg]) - base_radial)
    pz = float(zoomv[seg][np.nanargmax(np.abs(zoomv[seg]))]); pr = float(rotv[seg][np.nanargmax(np.abs(rotv[seg]))])
    wmax = float(np.nanmax(white[seg])); smin = float(np.nanmin(sharp[seg]))
    pan_mean = float(np.nanmean([rows[k]["pan"] for k in range(i, j + 1)]))
    if wmax > 0.35: kind = "flash"
    elif ra > 0.15: kind = "zoom_blur"
    elif abs(pz) > 0.05: kind = "zoom_move"
    elif ra < -0.15 or abs(pr) > 3: kind = "spin_blur"
    elif pan_mean > 0.03 and smin < 0.6: kind = "directional_blur"
    elif float(np.nanmax(chroma[seg])) > base_chroma + 10: kind = "glitch"
    else: kind = "soft"
    kk = i + int(np.nanargmin(sharp[seg]))
    trans.append({"start": rows[i]["t"], "end": rows[j]["t"], "frames": j - i + 1, "kind": kind,
                  "centre": [rows[kk]["cx"], rows[kk]["cy"]], "strength": round(1 - min(smin, 1), 3),
                  "radial_bias": round(ra, 3), "peak_zoom": round(pz, 4), "peak_rot": round(pr, 2),
                  "chroma_px": round(float(np.nanmax(chroma[seg])), 1),
                  "bright_change": round(float(np.nanmax(bright[seg]) - bright[max(i - 1, 0)]), 1),
                  "crosses_shot": any(rows[i]["t"] - 0.05 <= s <= rows[j]["t"] + 0.05 for s in shots)})
    i = j + 1

shake_th = max(0.004, float(np.median(jit)) * 3)
shake, cur = [], None
for i2, v in enumerate(jit):
    if v > shake_th and cur is None: cur = i2
    if v <= shake_th and cur is not None:
        if i2 - cur >= 3: shake.append([rows[cur]["t"], rows[i2]["t"]])
        cur = None

summary = {
    "duration_s": round(N / FPS, 2), "shots": len(shots), "transitions": len(trans), "flashes": len(flashes),
    "transition_kinds": {k: sum(1 for t in trans if t["kind"] == k) for k in sorted({t["kind"] for t in trans})},
    "mean_transition_frames": round(float(np.mean([t["frames"] for t in trans])), 1) if trans else 0,
    "zoom_blur_strength_mean": round(float(np.mean([t["strength"] for t in trans if t["kind"] == "zoom_blur"])), 3) if any(t["kind"] == "zoom_blur" for t in trans) else None,
    "colour": {"sat_median": round(float(np.nanmedian(arr("sat"))), 3), "hue_median": round(float(np.nanmedian(arr("hue"))), 1),
               "vignette_median": round(float(np.nanmedian(arr("vignette"))), 3), "bright_median": round(float(np.nanmedian(bright)), 1),
               "letterbox_share": round(float(np.mean(arr("bars") > 0.08)), 3)},
    "shake_windows": len(shake),
}
json.dump({"video": V, "fps": FPS, "summary": summary, "shots": shots, "flashes": flashes, "transitions": trans,
           "shake": shake, "frames": rows}, open(OUT, "w"))
print(json.dumps(summary, indent=1))
