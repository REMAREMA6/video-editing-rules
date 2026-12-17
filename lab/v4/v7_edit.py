"""v7 of our "Montagem Tomada" Ronaldo edit (reference: YouTube P1Gh6u0MUzo).

Changes from v5, from the measured comparison (lab/measure/results/COMPARE_ref_vs_v6.md) and the
frame sheets (lab/measure/results/sheets/):
  - song slowed to 0.76x (pitch drops with it), like the reference (~98 BPM instead of 129)
  - dark cold-blue grade with crushed blacks, strong vignette, black bars during the drop
  - heavy glow with horizontal light streaks
  - longer transitions: 7 frames each side of a cut (~0.47 s), zoom or spin blur with rotation,
    some through a white flash or a black dip; the kinds repeat as a block, as in the reference
  - real overlay footage (embers, fire bursts, lens flare) blended in with "screen"
  - real commentator call: "Ronaldo!" on the bicycle-kick contact beat
Kept from v5: every change on a beat, the picture leads the beat by LEAD, hit points pinned to beats.

usage: python3 v7_edit.py [--stills t1,t2,...] [--hitstills]
Media: EDIT_ROOT (default: this repo's lab/) must hold media/v4, media/ov, media/fonts and sfx/.
"""
import os, sys, json, math, subprocess, pathlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(os.environ.get("EDIT_ROOT", HERE.parent))
M, OV = ROOT / "media" / "v4", ROOT / "media" / "ov"
STILLS = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")] if "--stills" in sys.argv else None
W, H, FPS, LEAD = 1280, 720, 30, 0.10
SLOW = 0.76                                     # song speed (the reference uses the song slowed to ~0.76x)
FONT = str(ROOT / "media" / "fonts" / "BebasNeue-Regular.ttf")
SONG = M / "song_EYaP4h6njtI.wav"
CALL = ROOT / "sfx" / "ronaldo_juve_bicycle_call.mp3"
CALL_WORD = 1.96                                # "Ronaldo!" starts here in the call clip (Whisper)
song = json.load(open(M / "song.json"))
B0, HIT = np.array(song["beats"]), np.array(song["hit"])
cand = [i for i, b in enumerate(B0) if 43.5 <= b <= 45.5]
DROP = cand[int(np.argmax([HIT[i] for i in cand]))] if cand else int(np.argmin(abs(B0 - 44.4)))
B = B0 / SLOW                                   # beat times in the slowed song
K0, NB = DROP - 16, 64
bt = B[K0:K0 + NB + 1] - B[K0]
AUDIO_START = B[K0] - LEAD
TOTAL = float(bt[-1])

S = {k: str(M / f"src_{k}.mp4") for k in ["F42fW1CfHxk", "mbfxxhPYHAE", "p5Uf4k44E3w", "AEKqqaRb1CI"]}
F42, MBF, P5U, QUO = S["F42fW1CfHxk"], S["mbfxxhPYHAE"], S["p5Uf4k44E3w"], S["AEKqqaRb1CI"]
# (source, clip start, clip end, hit points in source s, beats, hit beats in the shot, role, look)
PLAN = [
    (F42, 0.3, 3.8, [2.0], 3, None, "intro", "cold"),
    (F42, 11.8, 16.6, [14.0], 2, None, "intro", "cold"),
    (F42, 8.8, 11.8, [10.0], 2, None, "intro", "cold"),
    (QUO, 10.95, 13.75, None, 5, None, "quote", "plain"),   # "maybe some ones, they don't like me, but"
    (QUO, 14.55, 16.9, None, 3, None, "quote", "plain"),    # "maybe I'm too good"
    (F42, 27.8, 33.8, [31.4, 32.4], 4, [1, 3], "goal", "cold"),   # fire comes from the real fire burst overlay
    (F42, 16.6, 22.8, [19.9], 2, [1], "big", "cold"),
    (F42, 34.8, 38.7, [35.5], 2, [1], "big", "cold"),
    (MBF, 24.5, 32.0, [27.1], 2, [1], "big", "fire"),
    (MBF, 35.6, 37.5, [36.0], 2, [1], "mid", "cold"),
    (F42, 44.8, 48.8, [45.5], 2, [1], "big", "cold"),
    (MBF, 43.4, 48.5, [46.2], 2, [1], "big", "fire"),
    (F42, 49.25, 52.8, [49.6], 2, [1], "big", "cold"),
    (MBF, 176.5, 189.5, [180.9], 2, [1], "big", "fire"),
    (MBF, 32.0, 35.6, [33.0], 3, [1], "mid", "cold"),
    (F42, 60.75, 62.75, [62.07], 6, [2], "peak", "cold"),   # bicycle kick: contact ON beat 40
    (P5U, 10.4, 12.95, [11.0], 2, [1], "react", "cold"),
    (P5U, 15.0, 17.45, [15.5], 2, [1], "react", "cold"),
    (MBF, 55.6, 69.5, [60.5], 4, [2], "big", "fire"),
    (F42, 65.8, 67.5, [66.0], 4, [1], "big", "cold"),
    (F42, 11.8, 16.6, [14.0], 8, None, "outro", "cold"),
]
assert sum(p[4] for p in PLAN) == NB, sum(p[4] for p in PLAN)
QUOTE_BEAT = 7
Q2 = float(bt[QUOTE_BEAT + 5] - bt[QUOTE_BEAT])
SUBS = [(0.05, 1.15, "MAYBE SOME ONES"), (1.45, Q2, "THEY DON'T LIKE ME, BUT"), (Q2 + 0.05, Q2 + 1.6, "MAYBE I'M TOO GOOD")]
SPEED = {"goal": (1.3, 0.6), "big": (1.5, 0.5), "mid": (1.4, 0.6), "peak": (1.2, 0.35), "react": (1.0, 0.6)}

def src_times(p, seg_t, seg_beat, n):
    src, a, b, hits, beats, hb, role, look = p
    ts = [seg_t + i / FPS for i in range(n)]
    if role == "quote": return [a + (t - seg_t) for t in ts]
    if hb is None:
        sp = 0.6 if role == "intro" else 0.4
        mid = seg_t + (n / FPS) / 2
        return [min(max(hits[0] + (t - mid) * sp, a + 0.02), b - 0.05) for t in ts]
    anchors = [(float(bt[seg_beat + h] + LEAD), hits[i]) for i, h in enumerate(hb)]
    s_pre, s_post = SPEED[role]
    t_h0, h0 = anchors[0]; pre = t_h0 - seg_t
    if pre > 0 and h0 - s_pre * pre < a + 0.03: s_pre = (h0 - a - 0.03) / pre
    t_hn, hn = anchors[-1]; post = seg_t + n / FPS - t_hn
    if post > 0 and hn + s_post * post > b - 0.05: s_post = (b - 0.05 - hn) / post
    out = []
    for t in ts:
        if t <= t_h0:
            x = (t_h0 - t) / max(pre, 1e-6)
            out.append(h0 - s_pre * pre * (x ** 1.25))
        elif t >= t_hn:
            out.append(hn + s_post * (t - t_hn))
        else:
            for (ta, sa), (tb2, sb2) in zip(anchors, anchors[1:]):
                if ta <= t <= tb2: out.append(sa + (sb2 - sa) * (t - ta) / (tb2 - ta)); break
    return [min(max(x, a + 0.02), b - 0.05) for x in out]

class Reader:
    """Reads a source forward only; returns the frame for any increasing time, blended for slow motion."""
    def __init__(self, path, t0, t1, w=W, h=H):
        info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                               "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split("/")
        self.fps = float(info[0]) / float(info[1] if len(info) > 1 else 1)
        self.t0, self.w, self.h = max(0.0, t0 - 0.05), w, h
        self.p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{self.t0:.3f}", "-i", path, "-t", f"{t1 - self.t0 + 0.2:.3f}",
                                   "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        self.idx, self.prev, self.cur = -1, None, None
        self.next_frame()
    def next_frame(self):
        n = self.w * self.h * 3
        buf = self.p.stdout.read(n)
        if len(buf) < n: return False
        self.prev, self.cur = self.cur, np.frombuffer(buf, np.uint8).reshape(self.h, self.w, 3)
        self.idx += 1
        return True
    def at(self, t):
        fi = (t - self.t0) * self.fps
        while self.idx < int(fi) + 1 and self.next_frame(): pass
        if self.prev is None or self.idx > int(fi) + 1: return self.cur
        w = fi - int(fi)
        return self.prev if w < 0.08 else cv2.addWeighted(self.prev, 1 - w, self.cur, w, 0)
    def close(self): self.p.kill()

def load_overlay(name, w=480, h=270):
    """overlay clip held in memory at low size (it is blurry light, so the size does not show)"""
    path = str(OV / f"ov_{name}.mp4")
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, h, w, 3)

# --- looks -------------------------------------------------------------------------------------
x = np.arange(256) / 255
curve = np.clip((x - 0.5) * 1.3 + 0.5, 0, 1) ** 1.2            # contrast, then darker mids (crushed blacks)
LUT = (curve * 255).astype(np.uint8)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r2 = ((xx / W - .5) ** 2) * 1.7 + ((yy / H - .5) ** 2) * 2.4
VIG = (1 - 0.72 * r2).clip(0.36, 1)[..., None]                    # strong vignette (ref corner/centre ~0.38)
BAR = int(H * 0.115)                                              # black bars in the drop (2.35:1-ish)
GLOWC = {"cold": np.array([1.35, 1.1, 0.85], np.float32), "fire": np.array([0.6, 0.9, 1.4], np.float32),
         "plain": np.array([1.1, 1.0, 0.95], np.float32)}

MONO = {"cold": np.array([1.1, 0.85, 0.62], np.float32),   # BGR colour of the monotone each look is built on
        "fire": np.array([0.5, 0.75, 1.12], np.float32),
        "plain": np.array([0.72, 0.62, 0.58], np.float32)}

def grade(img, look, sat):
    """contrast curve, then a monotone made from each pixel's brightness (cold blue / fire orange),
    with some of the original colour mixed back in so shirts and skin keep theirs"""
    g = cv2.LUT(img, LUT).astype(np.float32)
    Y = (g[..., 0] * 0.11 + g[..., 1] * 0.59 + g[..., 2] * 0.3)[..., None]
    # hold green down to the other two channels: grass loses its green (the reference has no green)
    g[..., 1] = np.minimum(g[..., 1], np.maximum(g[..., 0], g[..., 2]) * 1.02)
    return g * sat + Y * MONO[look] * (1 - sat)

def glow(f, look, amount):
    """bloom plus horizontal light streaks, made at quarter size"""
    q = cv2.resize(np.clip(f, 0, 255).astype(np.uint8), (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    lum = q.mean(axis=2, keepdims=True)
    bright = q * np.clip((lum - 140) / 70, 0, 1)   # only the brightest parts glow
    bloom = cv2.GaussianBlur(bright, (0, 0), 7) + 0.6 * cv2.GaussianBlur(bright, (0, 0), 22)
    streak = cv2.blur(bright, (91, 1)) * 1.6
    add = (bloom * amount + streak * amount * 0.7) * GLOWC[look]
    return f + cv2.resize(add, (W, H), interpolation=cv2.INTER_LINEAR)

def warp(img, zoom, ang):
    Mz = cv2.getRotationMatrix2D((img.shape[1] / 2, img.shape[0] / 2), ang, zoom)
    return cv2.warpAffine(img, Mz, (img.shape[1], img.shape[0]), borderMode=cv2.BORDER_REFLECT)

def motion_blur(f, kind, amount):
    """zoom blur (copies scaled outward) or spin blur (copies rotated), at half size"""
    h2, w2 = H // 2, W // 2
    s = cv2.resize(np.clip(f, 0, 255).astype(np.uint8), (w2, h2), interpolation=cv2.INTER_AREA).astype(np.float32)
    acc, n = s.copy(), 7
    for i in range(1, n):
        if kind == "spin": acc += warp(s, 1.0, (i - n / 2) * 2.2 * amount)
        else: acc += warp(s, 1 + 0.05 * amount * i, 0)
    return cv2.resize(acc / n, (W, H), interpolation=cv2.INTER_LINEAR)

def chroma(f, px):
    if px < 1: return f
    out = f.copy(); px = int(px)
    out[..., 2] = np.roll(f[..., 2], px, axis=1); out[..., 0] = np.roll(f[..., 0], -px, axis=1)
    return out

def screen(f, ov, amount):
    o = cv2.resize(ov, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) * amount
    return 255 - (255 - np.clip(f, 0, 255)) * (255 - o) / 255

FONT_CACHE = {}
def text_layer(txt, size, yfrac):
    key = (txt, size, yfrac)
    if key not in FONT_CACHE:
        im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
        fnt = ImageFont.truetype(FONT, int(size))
        tw = d.textlength(txt, font=fnt); d.text(((W - tw) / 2, H * yfrac - size / 2), txt, font=fnt, fill=255)
        a = np.asarray(im, np.float32) / 255
        FONT_CACHE[key] = (a[..., None], cv2.GaussianBlur(a, (0, 0), 4)[..., None])
    return FONT_CACHE[key]

# --- plan on the timeline ----------------------------------------------------------------------
segments, k = [], 0
for p in PLAN:
    segments.append({"src": pathlib.Path(p[0]).stem, "clip": [p[1], p[2]], "hits_src": p[3], "beat": k, "beats": p[4],
                     "hit_beats": [k + h for h in p[5]] if p[5] else [], "role": p[6], "look": p[7],
                     "t": round(float(bt[k]), 3), "dur": round(float(bt[k + p[4]] - bt[k]), 3)})
    k += p[4]
HITS_T = []
for sg in segments:
    for hbeat in sg["hit_beats"]:
        HITS_T.append((float(bt[hbeat] + LEAD), 1.0 if sg["role"] in ("goal", "big", "peak") else 0.55, sg["role"]))
if "--hitstills" in sys.argv: STILLS = [h[0] for h in HITS_T]

# transitions: one per cut after the first shot, 7 frames each side; kinds repeat as a block of 6
TR_HALF = 7
TR_BLOCK = ["zoom", "spin", "zoom_white", "zoom", "spin_black", "zoom"]
CUTS = []
for si in range(1, len(segments)):
    kind = TR_BLOCK[(si - 1) % len(TR_BLOCK)]
    if si == 5: kind = "zoom_white"           # into the drop
    CUTS.append((int(round(segments[si]["t"] * FPS)), kind, 1 if si % 2 else -1))
CUT_FR = np.array([c[0] for c in CUTS])

drop_t, out_t, n_total = float(bt[16]), float(bt[56]), int(round(TOTAL * FPS))
call_t = float(bt[40] + LEAD) - CALL_WORD     # where the call clip starts on the timeline

out_path = HERE / "v7_edit.mp4"
if STILLS is None:
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(HERE / "v7_video.mp4")],
                           stdin=subprocess.PIPE)
    log = open(HERE / "v7_edit.resolved.jsonl", "w")
OVL = {n: load_overlay(n) for n in ("embers", "firetrans", "flare")}
FIRE_AT = [drop_t - 0.4, segments[18]["t"] - 0.4]    # fire bursts: into the drop and into the Siu
FIRE_FROM = [4.3, 10.2]                               # ov_firetrans bursts peak at 4.7 s and 10.6 s, so the peak lands on the cut

fno = 0
for si, (p, seg) in enumerate(zip(PLAN, segments)):
    end_f = int(round((seg["t"] + seg["dur"]) * FPS)) if si < len(PLAN) - 1 else n_total
    nf = end_f - fno
    st = src_times(p, seg["t"], seg["beat"], nf)
    want = None
    if STILLS is not None:
        want = [i for i in range(nf) if any(abs((fno + i) / FPS - s) < 0.5 / FPS for s in STILLS)]
        if not want: fno = end_f; continue
    rd = Reader(p[0], min(st), max(st))
    role, look = p[6], p[7]
    for i in range(nf):
        fr = fno + i; t = fr / FPS
        src = rd.at(st[i])
        if want is not None and i not in want: continue
        u = i / max(nf - 1, 1)
        in_drop = drop_t - 1e-6 <= t < out_t
        z = 1.05 + 0.05 * u if role in ("intro", "quote", "outro") else 1.04 + 0.02 * u
        hit_since, hit_w = 9.0, 0.0
        for th, w, _r in HITS_T:
            if 0 <= t - th < hit_since: hit_since, hit_w = t - th, w
        if hit_since < 0.35: z += 0.08 * hit_w * (1 - hit_since / 0.35)
        # transition around the nearest cut
        ci = int(np.argmin(abs(CUT_FR - fr))); d = fr - CUT_FR[ci]
        tw, tkind, tdir = 0.0, CUTS[ci][1], CUTS[ci][2]
        if -TR_HALF <= d < TR_HALF: tw = min(1.0, 1.7 * (1 - (abs(d + 0.5) - 0.5) / TR_HALF))   # strong over the whole window
        ang = 0.0
        if tw > 0:
            z += 0.22 * tw * (1 if d < 0 else 0.6)          # punch in to the cut, settle after it
            ang = tdir * 16 * tw * (1 if tkind.startswith("spin") else 0.7)
        sx = sy = 0.0
        if in_drop:
            kb = int(np.searchsorted(bt, t + LEAD, side="right") - 1)
            since = t + LEAD - bt[kb]
            amp = 20 * hit_w * max(0.0, 1 - hit_since / 0.25) if hit_since < 0.25 else 4 * max(0.0, 1 - since / 0.15)
            a2 = kb * 2.39
            sx, sy = amp * math.cos(a2 + since * 40) * W / 1920, amp * math.sin(a2 + since * 33) * W / 1920
        Mx = cv2.getRotationMatrix2D((W / 2, H / 2), ang, z); Mx[0, 2] += sx; Mx[1, 2] += sy
        img = cv2.warpAffine(src, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        sat = 0.45 if role == "quote" else (0.68 if look == "fire" else (0.42 if role in ("intro", "outro") else 0.5))
        f = grade(img, look, sat)
        f = glow(f, look, 0.5 if role == "quote" else (1.9 if role in ("big", "goal", "peak") else 1.3))
        if tw > 0:
            f = f * (1 - tw) + motion_blur(f, "spin" if tkind.startswith("spin") else "zoom", 2.2 * tw) * tw
            f = chroma(f, 3 * tw)
        # real overlays, screen blend
        if in_drop:
            e = OVL["embers"]; f = screen(f, e[fr % len(e)], 0.9)
        for ft, ff in zip(FIRE_AT, FIRE_FROM):
            if 0 <= t - ft < 1.2:
                fire = OVL["firetrans"]; j = min(int((ff + (t - ft)) * FPS), len(fire) - 1)
                f = screen(f, fire[j], 0.9)
        for th, w, r in HITS_T:
            if w >= 1.0 and 0 <= t - th < 0.6:   # lens flare from 2.2 s into ov_flare (after its white wash)
                fl = OVL["flare"]; f = screen(f, fl[min(int((2.2 + t - th) * FPS), len(fl) - 1)], 1.0 * (1 - (t - th) / 0.6))
        f = f * VIG
        # flashes: hit points, plus white / black transition kinds at the cut
        flash = 0.0
        for th, w, r in HITS_T:
            dt_ = t - th
            if 0 <= dt_ < 0.1 and w >= 1.0: flash = max(flash, 0.8 * (1 - dt_ / 0.1))
            if 0 <= dt_ < 0.07 and w < 1.0: flash = max(flash, 0.4 * (1 - dt_ / 0.07))
            if r == "peak":
                for dd in (0.16, 0.32):
                    if 0 <= dt_ - dd < 2 / FPS: flash = max(flash, 0.85)
        if tw > 0 and tkind.endswith("white") and abs(d + 0.5) < 2: flash = max(flash, 0.9 * (1 - abs(d + 0.5) / 2))
        elif tw > 0 and not tkind.endswith("black") and abs(d + 0.5) < 1: flash = max(flash, 0.55)   # a short flash on every cut
        if "--noflash" in sys.argv: flash = 0.0
        if flash > 0: f = f * (1 - flash) + 255 * flash
        if tw > 0 and tkind.endswith("black") and abs(d + 0.5) < 2.5: f = f * (0.08 + 0.92 * abs(d + 0.5) / 2.5)
        if role == "quote":
            q_t = t - float(bt[QUOTE_BEAT])
            for a0, a1, txt in SUBS:
                if a0 <= q_t < a1:
                    a, sh = text_layer(txt, 58, 0.83)
                    f = f * (1 - sh * 0.7); f = f * (1 - a) + 255 * a
        if role == "outro":
            fade = min(1, max(0, (t - (seg["t"] + 1.5)) / 1.6))
            f = f * (1 - 0.88 * fade)
            ca = min(1, max(0, (t - (seg["t"] + 2.0)) / 0.9)) * min(1, max(0, (TOTAL - 0.25 - t) / 0.7))
            if ca > 0:
                a, sh = text_layer("CR7", 200, 0.5)
                f = f * (1 - sh * 0.6 * ca); f = f * (1 - a * ca) + 255 * a * ca
        if drop_t - 1e-6 <= t < float(bt[48]):    # black bars for the first part of the drop (~half the frames, like the ref)
            f[:BAR] = 0; f[H - BAR:] = 0
        if t < 0.4: f = f * (t / 0.4)
        out = np.clip(f, 0, 255).astype(np.uint8)
        if STILLS is not None:
            cv2.imwrite(str(HERE / f"v7still_{t:05.2f}.jpg"), cv2.resize(out, (640, 360)))
        else:
            enc.stdin.write(out.tobytes())
            log.write(json.dumps({"frame": fr, "t": round(t, 3), "seg": si, "src": seg["src"], "src_t": round(float(st[i]), 3),
                                  "hit": hit_since < 0.5 / FPS, "zoom": round(z, 3), "rot": round(ang, 2), "transition": tkind if tw > 0 else None,
                                  "flash": round(flash, 2)}) + "\n")
    rd.close()
    fno = end_f
    print("segment", si, seg["src"], role, nf, "frames", flush=True)

if STILLS is not None: sys.exit(0)
enc.stdin.close(); enc.wait()
# audio: slowed song; quote pieces and the commentator call on top, the song turned down under them
qa = float(bt[QUOTE_BEAT]); qb = qa + Q2
c_in, c_end = CALL_WORD - 1.2, 9.7                    # the call from 1.2 s before "Ronaldo!"
ca0 = call_t + c_in; ca1 = ca0 + (c_end - c_in)
fc = (f"[0:a]asetrate=48000*{SLOW},aresample=48000,atrim=start={AUDIO_START:.3f}:duration={TOTAL:.3f},asetpts=PTS-STARTPTS,"
      f"volume='if(between(t,{qa - 0.1:.2f},{qb + 1.5:.2f}),0.4,if(between(t,{ca0:.2f},{ca1:.2f}),0.3,1))':eval=frame[m];"
      f"[1:a]aresample=48000,atrim=start=10.95:end=13.75,asetpts=PTS-STARTPTS,volume=1.6,adelay={int(qa * 1000)}:all=1[q1];"
      f"[1:a]aresample=48000,atrim=start=14.55:end=15.95,asetpts=PTS-STARTPTS,volume=1.6,adelay={int(qb * 1000)}:all=1[q2];"
      f"[2:a]aresample=48000,atrim=start={c_in:.3f}:end={c_end},asetpts=PTS-STARTPTS,afade=t=in:d=0.15,"
      f"afade=t=out:st={c_end - c_in - 0.5:.2f}:d=0.5,volume=2.2,adelay={int(ca0 * 1000)}:all=1[c];"
      f"[m][q1][q2][c]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.95,afade=t=out:st={TOTAL - 0.7:.2f}:d=0.7[a]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(SONG), "-i", QUO, "-i", str(CALL), "-filter_complex", fc, "-map", "[a]",
                "-c:a", "pcm_s16le", str(HERE / "v7_audio.wav")], check=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(HERE / "v7_video.mp4"), "-i", str(HERE / "v7_audio.wav"),
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_path)], check=True)
json.dump({"format": "lab-v7-edit/0.1", "song_speed": SLOW, "hits_on_timeline_s": [round(h[0], 3) for h in HITS_T],
           "call_word_on_timeline_s": round(call_t + CALL_WORD, 3), "reference": "YouTube P1Gh6u0MUzo", "drop_beat_index": DROP,
           "first_beat_index": K0, "audio_start_s": round(float(AUDIO_START), 3), "lead_s": LEAD, "fps": FPS, "size": [W, H],
           "transition_frames_each_side": TR_HALF, "transition_block": TR_BLOCK, "segments": segments, "subtitles": SUBS},
          open(HERE / "v7_plan.json", "w"), indent=1)
print("done", out_path, round(TOTAL, 2), "s")
