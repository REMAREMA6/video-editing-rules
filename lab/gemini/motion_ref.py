"""Motion measurements of a finished edit: camera shake and apparent speed changes.

usage: python3 motion_ref.py VIDEO OUT.json
- motion speed: median optical-flow length per frame (how fast the picture moves)
- shake: fast back-and-forth jumps of the whole frame (phase correlation), measured as the jitter
  left after removing smooth movement
Speed ramps can't be proven from the finished video alone (we don't know the original speed), so
this reports where the motion speed rises or falls sharply inside one shot, which is what a ramp
looks like.
"""
import sys, json, subprocess, numpy as np, cv2

V, OUT = sys.argv[1], sys.argv[2]
FPS, W, H = 30, 320, 180
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", f"fps={FPS},scale={W}:{H},format=gray",
                      "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
speed, dx, dy, change = [0.0], [0.0], [0.0], [0.0]
win = cv2.createHanningWindow((W, H), cv2.CV_32F)
for i in range(1, len(fr)):
    a, b = fr[i - 1], fr[i]
    flow = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 3, 15, 3, 5, 1.2, 0)
    speed.append(float(np.median(np.hypot(flow[..., 0], flow[..., 1]))))
    (sx, sy), _ = cv2.phaseCorrelate(a.astype(np.float32), b.astype(np.float32), win)
    dx.append(sx); dy.append(sy)
    change.append(float(np.abs(b.astype(np.int16) - a).mean()))
speed, dx, dy, change = map(np.array, (speed, dx, dy, change))

# shake: jitter = global shift minus its smoothed version, looked at over 0.3 s windows
k = 7
smooth = lambda x: np.convolve(x, np.ones(k) / k, mode="same")
jit = np.hypot(dx - smooth(dx), dy - smooth(dy))
jw = np.convolve(jit, np.ones(9) / 9, mode="same")
shake_th = max(3 * float(np.median(jw)), 1.5)
shake_spans, cur = [], None
for i, v in enumerate(jw):
    if v > shake_th and cur is None: cur = i
    if v <= shake_th and cur is not None:
        if i - cur >= 4: shake_spans.append([round(cur / FPS, 2), round(i / FPS, 2)])
        cur = None

# shots: split where the picture changes a lot, then look for big speed swings inside each shot
cut_th = max(5 * float(np.median(change)), 14)
bounds = [0] + [i for i in range(1, len(change) - 1) if change[i] > cut_th and change[i] >= change[i - 1]
                and change[i] >= change[i + 1]] + [len(change)]
ramps = []
for a, b in zip(bounds, bounds[1:]):
    if b - a < 12: continue
    s = np.convolve(speed[a + 1:b], np.ones(5) / 5, mode="valid")
    if len(s) < 6 or s.max() < 1.0: continue
    lo, hi = int(np.argmin(s)), int(np.argmax(s))
    ratio = float(s.max() / max(s.min(), 0.2))
    if ratio >= 3:
        ramps.append({"shot": [round(a / FPS, 2), round(b / FPS, 2)], "slowest_at": round((a + 1 + lo + 2) / FPS, 2),
                      "fastest_at": round((a + 1 + hi + 2) / FPS, 2), "speed_ratio": round(ratio, 1),
                      "shape": "speeds up" if hi > lo else "slows down"})
res = {"video": V, "shake_threshold_px": round(shake_th, 2), "shake_spans_s": shake_spans,
       "speed_swings_inside_shots": ramps,
       "motion_speed_by_quarter_second": [round(float(speed[i:i + 8].mean()), 2) for i in range(0, len(speed), 8)]}
json.dump(res, open(OUT, "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "motion_speed_by_quarter_second"}, indent=1))
