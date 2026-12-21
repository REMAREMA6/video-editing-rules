"""Aura / velocity edit: one player, one song, beat-first.

1. The song's beats decide WHEN things change (beat list from song.json).
2. The plan decides WHAT happens on each beat (shot, speed, zoom, flash, shake, text),
   counted in beats, not seconds.
3. Every cut lands LEAD seconds before its beat so the picture registers with the sound.

Writes edit.mp4, plan.json (the 'project file') and edit.resolved.jsonl (per-frame values).
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
MEDIA = HERE.parent / "media" / "v3"
VIDEO = MEDIA / "ronaldo_chile.mp4"
SONG = MEDIA / "passo_bem_solto_slowed.wav"
FONT = str(HERE.parent / "media" / "fonts" / "BebasNeue-Regular.ttf")
W, H, FPS = 1080, 1920, 30
LEAD = 0.10
SCALE = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0     # 0.5 = half-res preview

song = json.load(open(MEDIA / "song.json"))
shots = {s["i"]: s for s in json.load(open(MEDIA / "shots.json"))}
BEATS = np.array(song["beats"]); HIT = np.array(song["hit"])
FIRST, LAST = 16, 58           # beat 16 .. beat 58; drop at beat 32
DROP = 32

# ------------------------------------------------------------------ the plan (in beats)
# kind: face = 9:16 crop on the player; wide = full frame over a blurred fill
BUILD = [(95, 2, "face"), (14, 2, "face"), (11, 2, "face"), (90, 2, "face"),
         (81, 2, "face"), (63, 2, "face"), (12, 2, "face"), (89, 2, "face")]
DROPS = [(31, 1, "wide"), (85, 1, "face"), (68, 1, "wide"), (87, 1, "face"),
         (71, 1, "wide"), (76, 1, "face"), (24, 1, "wide"), (84, 1, "face"),
         (72, 2, "wide"), (29, 1, "face"), (66, 1, "wide"),
         (91, 2, "face"), (70, 1, "wide"), (86, 1, "face"),
         (69, 2, "wide"), (82, 1, "face"), (78, 1, "wide"),
         (96, 2, "face"), (95, 2, "face")]
TEXT = [  # (from beat, to beat, text, size px, y as fraction of height)
    (16, 20, "CRISTIANO RONALDO", 150, 0.72),
    (54, 56, "CR7", 420, 0.70),
]

MANUAL_X = {95: .5, 14: .30, 11: .55, 90: .62, 81: .45, 63: .42, 12: .42, 89: .4, 85: .45, 87: .38,
            76: .6, 84: .35, 29: .6, 91: .55, 86: .45, 82: .45, 96: .42}

def face_crop_x(img):
    if not hasattr(cv2, "CascadeClassifier"): return None
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    best = None
    for name in ("haarcascade_frontalface_default.xml", "haarcascade_profileface.xml"):
        det = cv2.CascadeClassifier(cv2.data.haarcascades + name)
        for (x, y, w, h) in det.detectMultiScale(g, 1.15, 5, minSize=(80, 80)):
            if best is None or w * h > best[2] * best[3]: best = (x, y, w, h)
    return None if best is None else (best[0] + best[2] / 2) / img.shape[1]

def decode(t0, t1):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(t0,0):.3f}", "-i", str(VIDEO), "-t", f"{t1 - t0 + 0.2:.3f}",
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1080, 1920, 3)

# build segments with beat-based timing
segments, b, plan = [], FIRST, BUILD + DROPS
for idx, (shot, nb, kind) in enumerate(plan):
    sb, eb = b, b + nb
    t_start = BEATS[sb] - LEAD - (BEATS[FIRST] - LEAD)          # edit time
    t_end = (BEATS[eb] - LEAD - (BEATS[FIRST] - LEAD)) if eb < len(BEATS) else t_start + nb * 0.511
    in_drop = sb >= DROP
    down = (sb - DROP) % 4 == 0 if in_drop else (sb - FIRST) % 4 == 0
    dur = t_end - t_start
    if not in_drop:
        speed = [(0, 0.85), (1, 0.85)]                       # aura: slightly slowed
        zoom = [(0, 1.0), (1, 1.10)]                         # slow push-in
        if idx == len(BUILD) - 1: zoom = [(0, 1.0), (0.6, 1.05), (1, 1.35)]   # rush into the drop
    elif kind == "wide":
        speed = [(0, 1.8), (0.35, 1.8), (0.6, 0.55), (1, 0.55)] if nb >= 1 else [(0, 1), (1, 1)]  # velocity
        zoom = [(0, 1.18), (0.25, 1.0), (1, 1.04)]
    else:
        speed = [(0, 0.7), (1, 0.7)]
        zoom = [(0, 1.16), (0.3, 1.02), (1, 1.06)]
    s = shots[shot]
    segments.append({"n": idx, "shot": shot, "kind": kind, "beat": sb, "beats": nb, "downbeat": bool(down),
                     "drop": bool(in_drop), "t": round(float(t_start), 3), "dur": round(float(dur), 3),
                     "src": [s["start"], s["end"]], "speed": speed, "zoom": zoom,
                     "flash": bool(in_drop and (down or sb == DROP)), "shake": bool(in_drop and HIT[sb] > 0.45),
                     "hit": round(float(HIT[sb]), 2)})
    b = eb
total = segments[-1]["t"] + segments[-1]["dur"]

def curve(pts, u):
    for (a, va), (bb, vb) in zip(pts, pts[1:]):
        if u <= bb:
            f = (u - a) / (bb - a) if bb > a else 1
            f = f * f * (3 - 2 * f)
            return va + (vb - va) * f
    return pts[-1][1]

def grade(img):
    f = img.astype(np.float32) / 255
    l = f.mean(2, keepdims=True)
    f = l + (f - l) * 0.72                                    # desaturate
    f = (f - 0.5) * 1.18 + 0.5                                # contrast
    f[..., 0] *= 1.06; f[..., 2] *= 0.95                      # cold (BGR)
    return np.clip(f * 255, 0, 255).astype(np.uint8)

yy, xx = np.mgrid[0:int(H * SCALE), 0:int(W * SCALE)].astype(np.float32)
vig = (1 - 0.45 * (((xx / (W * SCALE) - .5) ** 2 + (yy / (H * SCALE) - .5) ** 2) * 2.2)).clip(0.4, 1)[..., None]

def text_layer(txt, size, yfrac, alpha):
    Ws, Hs = int(W * SCALE), int(H * SCALE)
    im = Image.new("L", (Ws, Hs), 0); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, int(size * SCALE))
    tw = d.textlength(txt, font=f); x = (Ws - tw) / 2; y = Hs * yfrac - size * SCALE / 2
    d.text((x, y), txt, font=f, fill=255)
    a = np.asarray(im, np.float32) / 255 * alpha
    sh = cv2.GaussianBlur(a, (0, 0), 6 * SCALE)
    return a, sh

Ws, Hs = int(W * SCALE), int(H * SCALE)
out = HERE / ("edit.mp4" if SCALE == 1 else "edit_preview.mp4")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{Ws}x{Hs}", "-r", str(FPS),
                        "-i", "-", "-ss", f"{BEATS[FIRST] - LEAD:.3f}", "-i", str(SONG), "-map", "0:v", "-map", "1:a",
                        "-af", f"afade=t=out:st={total - 0.4:.2f}:d=0.4", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)], stdin=subprocess.PIPE)
log = open(str(out).replace(".mp4", ".resolved.jsonl"), "w")
fno = 0
for si, seg in enumerate(segments):
    nf = int(round((seg["t"] + seg["dur"]) * FPS)) - fno
    # source times: integrate speed
    src_t, st = [], seg["src"][0] + 0.15
    for i in range(nf):
        src_t.append(st); st += curve(seg["speed"], i / max(nf - 1, 1)) / FPS
    if src_t[-1] > seg["src"][1] - 0.05:                     # keep inside the shot
        shift = src_t[-1] - (seg["src"][1] - 0.05); src_t = [max(seg["src"][0], t - shift) for t in src_t]
    frames = decode(min(src_t), max(src_t))
    cx = face_crop_x(frames[len(frames) // 2]) if seg["kind"] == "face" else 0.5
    if seg["kind"] == "face" and cx is None: cx = MANUAL_X.get(seg["shot"], 0.5); seg["crop_src"] = "manual"
    seg["crop_x"] = round(cx, 3) if cx else 0.5
    cx = seg["crop_x"]
    for i in range(nf):
        u = i / max(nf - 1, 1); lt = i / FPS
        fi = (src_t[i] - min(src_t)) * 30
        i0 = min(int(fi), len(frames) - 1); i1 = min(i0 + 1, len(frames) - 1); w1 = fi - int(fi)
        src = frames[i0] if w1 < 0.05 else cv2.addWeighted(frames[i0], 1 - w1, frames[i1], w1, 0)   # blend for slow-mo
        z = curve(seg["zoom"], u)
        sx = sy = 0.0
        if seg["shake"]:
            a = 22 * max(0, 1 - lt / 0.3)
            sx, sy = a * math.sin(lt * 70 + si), a * math.cos(lt * 53 + si)
        if seg["kind"] == "face":
            ch = 1080 / z; cw = ch * 9 / 16
            x0 = min(max(cx * 1920 - cw / 2, 0), 1920 - cw); y0 = (1080 - ch) / 2
            k = Hs / ch
            M = np.float32([[k, 0, -x0 * k + sx * SCALE], [0, k, -y0 * k + sy * SCALE]])
            img = cv2.warpAffine(src, M, (Ws, Hs), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        else:
            small = cv2.resize(src, (Ws // 6, int(Ws // 6 * 1080 / 1920)))
            bg = cv2.resize(small[:, int(small.shape[1] * .22):int(small.shape[1] * .78)], (Ws, Hs))
            bg = cv2.GaussianBlur(bg, (0, 0), 8); bg = (bg * 0.45).astype(np.uint8)
            fw = Ws * z * 1.7; fh = fw * 1080 / 1920
            k = fw / 1920
            M = np.float32([[k, 0, (Ws - fw) / 2 + sx * SCALE], [0, k, (Hs - fh) / 2 + sy * SCALE]])
            img = cv2.warpAffine(src, M, (Ws, Hs), dst=bg.copy(), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_TRANSPARENT)
        img = grade(img)
        flash = 0.0
        if seg["flash"]:
            flash = 0.75 * max(0, 1 - lt / 0.13)
        f = img.astype(np.float32) * vig
        if flash > 0: f = f * (1 - flash) + 255 * flash
        tb = seg["beat"] + u * seg["beats"]
        for (b0, b1, txt, size, yf) in TEXT:
            if b0 <= tb < b1:
                fade = min(1, (tb - b0) / 0.5, (b1 - tb) / 0.5)
                a, sh = text_layer(txt, size, yf, fade)
                f = f * (1 - sh[..., None] * 0.6)
                f = f * (1 - a[..., None]) + 255 * a[..., None]
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
        log.write(json.dumps({"frame": fno, "t": round(fno / FPS, 3), "seg": si, "shot": seg["shot"], "kind": seg["kind"],
                              "src_t": round(src_t[i], 3), "speed": round(curve(seg["speed"], u), 3), "zoom": round(z, 3),
                              "crop_x": cx, "flash": round(flash, 3), "shake": round(math.hypot(sx, sy), 1)}) + "\n")
        fno += 1
    print("segment", si, "shot", seg["shot"], seg["kind"], "frames", nf, flush=True)
enc.stdin.close(); enc.wait(); log.close()
json.dump({"format": "lab-aura-edit/0.1", "song": SONG.name, "song_beats_used": [FIRST, LAST], "drop_beat": DROP,
           "lead_s": LEAD, "fps": FPS, "size": [W, H], "segments": segments, "text": TEXT}, open(HERE / "plan.json", "w"), indent=1)
print("done", out, fno, "frames", round(fno / FPS, 2), "s")
