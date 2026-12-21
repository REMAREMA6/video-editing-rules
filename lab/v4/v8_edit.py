"""v8 of our Ronaldo edit. Built from OUR clips and OUR story through the mental model (issue #3), not from the reference's timings.

Structure: 15 slots = 10 edit combinations, each with one job (see lab/v8/COMBINATIONS.md):
  A open, B introduce, C build, D story, then the highlight block E F G H I played twice, then J close.
Every slot stacks picture effects (and, in the mix step, sound). Cuts between slots are transitions (they join slots);
shots inside a slot are joined by hard cuts. Highlight edits mark the moment; the grade/vignette run through the whole video.

usage: python3 v8_edit.py [--stills t1,t2,...]
Media: EDIT_ROOT (default: this repo's lab/) must hold media/v4, media/ov, media/fonts, sfx/ and sfx_files/.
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
K0, NB = DROP - 16, 54
bt = B[K0:K0 + NB + 1] - B[K0]
AUDIO_START = B[K0] - LEAD
TOTAL = float(bt[-1])

S = {k: str(M / f"src_{k}.mp4") for k in ["F42fW1CfHxk", "mbfxxhPYHAE", "p5Uf4k44E3w", "AEKqqaRb1CI"]}
F42, MBF, P5U, QUO = S["F42fW1CfHxk"], S["mbfxxhPYHAE"], S["p5Uf4k44E3w"], S["AEKqqaRb1CI"]
# (source, clip start, clip end, hit points in source s, beats, hit beats in the shot, role, look, slot)
# 15 slots = A B C D | E F G H I | E F G H I | J ; the moments come from our own footage (lab/v8/COMBINATIONS.md)
PLAN = [
    (F42, 22.8, 27.8, [25.0], 2, None, "intro", "cold", "A"),            # 5 close-up lock-in: set the mood
    (F42, 0.3, 3.8, [2.0], 3, None, "intro", "cold", "B"),               # 2 pre-match focus: introduce
    (F42, 8.8, 11.8, [10.0], 3, None, "intro", "cold", "C"),             # 3 purple #7 shirt: build
    (QUO, 10.95, 13.75, None, 5, None, "quote", "plain", "D"),           # 1 the claim: "maybe some ones, they don't like me, but"
    (QUO, 14.55, 16.9, None, 3, None, "quote", "plain", "D"),            # "maybe I'm too good"
    (F42, 27.8, 33.8, [31.4, 32.4], 4, [1, 3], "goal", "cold", "E"),     # 6 goal
    (F42, 60.75, 62.75, [62.07], 4, [2], "peak", "cold", "F"),           # 9 bicycle kick: contact on beat 22
    (F42, 55.8, 60.5, [57.0], 3, [1], "big", "cold", "G"),               # 8 blue-kit goal run
    (F42, 16.6, 22.8, [19.9], 3, [1], "big", "cold", "H"),               # 4 Champions League celebration
    (F42, 62.8, 65.8, [64.0], 3, [1], "react", "gold", "I"),             # 10 Zidane
    (MBF, 24.5, 32.0, [27.1], 4, [1], "big", "fire", "E"),               # 11 jersey-off scream
    (MBF, 35.6, 37.5, [36.0], 1, None, "mid", "cold", "F"),              # 11 fast celebration montage
    (MBF, 43.4, 48.5, [46.2], 1, None, "mid", "fire", "F"),
    (MBF, 32.0, 35.6, [33.0], 1, None, "mid", "cold", "F"),
    (F42, 34.8, 38.7, [35.5], 3, [1], "big", "cold", "G"),               # 6 crowd-facing swagger after the goal
    (F42, 49.25, 52.8, [49.6], 3, [1], "big", "cold", "H"),              # 7 shirtless roar
    (F42, 67.8, 71.0, [69.0], 3, [1], "react", "gold", "I"),             # 10 Buffon beaten
    (MBF, 176.5, 189.5, [180.9], 5, None, "outro", "cold", "J"),         # 12 final roar: close
]
assert sum(p[4] for p in PLAN) == NB, sum(p[4] for p in PLAN)
QUOTE_BEAT = 8
Q2 = float(bt[QUOTE_BEAT + 5] - bt[QUOTE_BEAT])
SUBS = [(0.05, 1.15, "MAYBE SOME ONES"), (1.45, Q2, "THEY DON'T LIKE ME, BUT"), (Q2 + 0.05, Q2 + 1.6, "MAYBE I'M TOO GOOD")]
SPEED = {"goal": (1.3, 0.6), "big": (1.5, 0.5), "mid": (1.4, 0.6), "peak": (1.2, 0.35), "react": (1.0, 0.6)}

def src_times(p, seg_t, seg_beat, n):
    src, a, b, hits, beats, hb, role, look = p[:8]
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
         "plain": np.array([1.1, 1.0, 0.95], np.float32), "gold": np.array([0.45, 0.85, 1.5], np.float32)}

MONO = {"cold": np.array([1.1, 0.85, 0.62], np.float32),   # BGR colour of the monotone each look is built on
        "fire": np.array([0.5, 0.75, 1.12], np.float32),
        "plain": np.array([0.72, 0.62, 0.58], np.float32),
        "gold": np.array([0.42, 0.75, 1.15], np.float32)}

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


# --- slot effects (each one is a part of a combination's picture stack) ---------------------------
RNG = np.random.default_rng(8)
_cy, _cx = (yy - H / 2), (xx - W / 2)
_R = np.sqrt(_cx ** 2 + _cy ** 2); _TH = np.arctan2(_cy, _cx)
RN = _R / _R.max()

def neon(f, src, amount):
    """F: electric outline. Edges of the picture, thickened, blurred, tinted cyan and added on top."""
    g = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.6), 60, 140)
    e = cv2.dilate(e, np.ones((3, 3), np.uint8)).astype(np.float32) / 255
    halo = cv2.GaussianBlur(e, (0, 0), 6) * 1.6 + e
    return f + halo[..., None] * np.array([255, 215, 70], np.float32) * amount

def tunnel(img, tw, phase):
    """G: radial ripple (a ring travels outward) with a zoom pull: the tunnel warp"""
    amp = 0.085 * tw
    rr = RN * (1 + amp * np.sin(RN * 16 - phase * 9))
    sc = (1 - 0.18 * tw)
    mx = (W / 2 + np.cos(_TH) * rr * _R.max() * sc).astype(np.float32)
    my = (H / 2 + np.sin(_TH) * rr * _R.max() * sc).astype(np.float32)
    return cv2.remap(img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def whip(f, tw, dirn):
    """F: whip pan. Strong horizontal blur and a sideways slide, at half size"""
    s = cv2.resize(np.clip(f, 0, 255).astype(np.uint8), (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    k = max(1, int(60 * tw)) | 1
    s = cv2.blur(s, (k, 1))
    return cv2.resize(np.roll(s, int(dirn * 70 * tw), axis=1), (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)

_FOG = cv2.GaussianBlur(RNG.random((72, 128)).astype(np.float32), (0, 0), 5)
_FOG2 = cv2.GaussianBlur(RNG.random((72, 128)).astype(np.float32), (0, 0), 2.5)
def fog(f, t, amount):
    """H: smoke. Drifting noise (a stand-in: there is no real smoke overlay yet), lit blue on the left, orange on the right"""
    a = np.roll(_FOG, int(t * 9), axis=1) * 0.7 + np.roll(_FOG2, int(-t * 14), axis=1) * 0.5
    a = np.clip((a - 0.35) * 2.2, 0, 1)
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    side = (xx / W)[..., None]
    tint = np.array([255, 150, 40], np.float32) * (1 - side) + np.array([40, 140, 255], np.float32) * side
    return 255 - (255 - np.clip(f, 0, 255)) * (255 - a * tint * amount) / 255

AURA_SIDE = (xx / W)[..., None]
AURA_RING = np.clip((RN - 0.25) / 0.75, 0, 1)[..., None] ** 1.5
def aura(f, amount):
    """H: blue and orange aura around the edges of the frame"""
    tint = np.array([255, 110, 20], np.float32) * (1 - AURA_SIDE) + np.array([30, 120, 255], np.float32) * AURA_SIDE
    return f + AURA_RING * tint * amount

def speed_lines(f, t, amount):
    """C: glowing horizontal speed lines"""
    ov = np.zeros((H // 2, W // 2, 3), np.float32)
    rg = np.random.default_rng(int(t * 30))
    for _ in range(14):
        y = int(rg.integers(0, H // 2)); x0 = int(rg.integers(0, W // 2)); L = int(rg.integers(80, 300))
        ov[y:y + 1, x0:x0 + L] = (255, 230, 170)
    ov = cv2.blur(ov, (41, 3)) * 2.2
    return f + cv2.resize(ov, (W, H), interpolation=cv2.INTER_LINEAR) * amount

def grain(f, amount):
    return f + RNG.normal(0, amount, (H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1)

def iris(f, frac):
    """J: circle closes on the middle of the frame"""
    r = frac * _R.max()
    m = np.clip((r - _R) / 6 + 0.5, 0, 1)[..., None]
    return f * m

# --- plan on the timeline ----------------------------------------------------------------------
segments, k = [], 0
for p in PLAN:
    segments.append({"src": pathlib.Path(p[0]).stem, "clip": [p[1], p[2]], "hits_src": p[3], "beat": k, "beats": p[4],
                     "hit_beats": [k + h for h in p[5]] if p[5] else [], "role": p[6], "look": p[7],
                     "t": round(float(bt[k]), 3), "dur": round(float(bt[k + p[4]] - bt[k]), 3), "slot": p[8]})
    k += p[4]
HITS_T = []
for sg in segments:
    for hbeat in sg["hit_beats"]:
        HITS_T.append((float(bt[hbeat] + LEAD), 1.0 if sg["role"] in ("goal", "big", "peak") else 0.55, sg["role"]))
if "--hitstills" in sys.argv: STILLS = [h[0] for h in HITS_T]

# transitions join slots (one kind per combination); shots inside a slot are joined by a hard cut with a tiny flash
TR_HALF = 7
SLOT_TR = {"B": "zoom_white", "C": "chroma", "D": "dip", "E": "impact", "F": "whip", "G": "tunnel", "H": "flashzoom", "I": "flashblur", "J": "dip"}
CUTS = []
for si in range(1, len(segments)):
    if segments[si]["slot"] == segments[si - 1]["slot"]: kind = "hard"
    else: kind = SLOT_TR[segments[si]["slot"]]
    CUTS.append((int(round(segments[si]["t"] * FPS)), kind, 1 if si % 2 else -1))
CUT_FR = np.array([c[0] for c in CUTS])

CALL_BEAT = 22                                  # bicycle-kick contact beat (slot F of the first block)
drop_t, out_t, n_total = float(bt[16]), float(bt[49]), int(round(TOTAL * FPS))
call_t = float(bt[CALL_BEAT] + LEAD) - CALL_WORD     # where the call clip starts on the timeline

out_path = HERE / "v8_edit.mp4"
if STILLS is None:
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(HERE / "v8_video.mp4")],
                           stdin=subprocess.PIPE)
    log = open(HERE / "v8_edit.resolved.jsonl", "w")
OVL = {n: load_overlay(n) for n in ("embers", "firetrans", "flare")}
FIRE_AT = [sg["t"] - 0.4 for sg in segments if sg["slot"] == "E"]    # fire burst at the start of each E slot (the drop marker)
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
        if tkind != "hard" and -TR_HALF <= d < TR_HALF: tw = min(1.0, 1.7 * (1 - (abs(d + 0.5) - 0.5) / TR_HALF))   # strong over the whole window
        ang = 0.0
        if tw > 0:
            z += (0.34 if tkind == "impact" else 0.22) * tw * (1 if d < 0 else 0.6)          # punch in to the cut, settle after it
            ang = tdir * 16 * tw * (1 if tkind == "flashblur" else (0.0 if tkind in ("whip", "tunnel") else 0.5))
        if seg["slot"] == "C": z += 0.12 * u * u          # C: the build leans in faster and faster
        sx = sy = 0.0
        if in_drop:
            kb = int(np.searchsorted(bt, t + LEAD, side="right") - 1)
            since = t + LEAD - bt[kb]
            amp = 20 * hit_w * max(0.0, 1 - hit_since / 0.25) if hit_since < 0.25 else 4 * max(0.0, 1 - since / 0.15)
            a2 = kb * 2.39
            sx, sy = amp * math.cos(a2 + since * 40) * W / 1920, amp * math.sin(a2 + since * 33) * W / 1920
        Mx = cv2.getRotationMatrix2D((W / 2, H / 2), ang, z); Mx[0, 2] += sx; Mx[1, 2] += sy
        img = cv2.warpAffine(src, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        slot = seg["slot"]
        sat = 0.45 if role == "quote" else (0.3 if look == "gold" else (0.68 if look == "fire" else (0.42 if role in ("intro", "outro") else 0.5)))
        f = grade(img, look, sat)
        f = glow(f, look, 0.5 if role == "quote" else (1.9 if role in ("big", "goal", "peak") else 1.3))
        if slot == "A": f = grain(f, 9)                      # A open: grain and glow in the dark
        if slot == "D": f = grain(f, 5)
        if slot == "C": f = chroma(f, 2 + 6 * u); f = speed_lines(f, t, 0.35 + 0.65 * u)         # C build: chromatic shift, speed lines
        if slot == "F": f = neon(f, img, 0.5 + 0.5 * max(0.0, 1 - hit_since / 0.4))             # F: electric outline
        if slot == "H": f = fog(aura(f, 0.38), t, 0.6)                                          # H: blue/orange aura and smoke
        if slot == "I": f = f * (1 - 0.3 * u)                                                  # I: the energy tapers
        if tw > 0:
            if tkind == "whip": f = whip(f, tw, tdir)
            elif tkind == "tunnel":
                f = motion_blur(tunnel(np.clip(f, 0, 255).astype(np.float32), tw, t), "zoom", 1.2 * tw)
                f = f + tw * np.array([70, 30, 0], np.float32)       # blue glow
            else: f = f * (1 - tw) + motion_blur(f, "spin" if tkind == "flashblur" else "zoom", 2.2 * tw) * tw
            f = chroma(f, (8 if tkind == "chroma" else 3) * tw)
        if slot == "B":                                       # B introduce: the title
            ca = min(1.0, u * 4) * min(1.0, (1 - u) * 4)
            a, sh = text_layer("CR7", 150, 0.52)
            f = f * (1 - sh * 0.5 * ca); f = f * (1 - a * ca * 0.9) + 255 * a * ca * 0.9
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
        FL = {"zoom_white": 0.9, "impact": 1.0, "flashzoom": 0.9, "flashblur": 0.8, "tunnel": 0.6, "chroma": 0.35, "whip": 0.3}
        if tw > 0 and tkind in FL and abs(d + 0.5) < 2: flash = max(flash, FL[tkind] * (1 - abs(d + 0.5) / 2))
        if tkind == "hard" and abs(d + 0.5) < 1: flash = max(flash, 0.3)     # a tiny flash on a cut inside a slot
        if "--noflash" in sys.argv: flash = 0.0
        if flash > 0: f = f * (1 - flash) + 255 * flash
        if tw > 0 and tkind == "dip" and abs(d + 0.5) < 2.5: f = f * (0.08 + 0.92 * abs(d + 0.5) / 2.5)
        if role == "quote":
            q_t = t - float(bt[QUOTE_BEAT])
            for a0, a1, txt in SUBS:
                if a0 <= q_t < a1:
                    a, sh = text_layer(txt, 58, 0.83)
                    f = f * (1 - sh * 0.7); f = f * (1 - a) + 255 * a
        if role == "outro":                                   # J close: iris closes, closing title, fade to black
            ir = min(1.0, max(0.0, (t - (seg["t"] + 0.8)) / 1.2))
            if ir > 0: f = iris(f, 1.3 * (1 - ir))
            ca = min(1, max(0, (t - (seg["t"] + 2.0)) / 0.5)) * min(1, max(0, (TOTAL - 0.25 - t) / 0.5))
            if ca > 0:
                a, sh = text_layer("CR7", 200, 0.5)
                f = f * (1 - sh * 0.6 * ca); f = f * (1 - a * ca) + 255 * a * ca
        if drop_t - 1e-6 <= t < float(bt[42]):    # black bars for most of the drop
            f[:BAR] = 0; f[H - BAR:] = 0
        if t < 0.4: f = f * (t / 0.4)
        out = np.clip(f, 0, 255).astype(np.uint8)
        if STILLS is not None:
            cv2.imwrite(str(HERE / f"v8still_{t:05.2f}.jpg"), cv2.resize(out, (640, 360)))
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
# real sound effects (Mixkit, free licence), one set per slot; each was checked on Actions (length, loudness, Whisper) before use
SFXD = ROOT / "sfx_files"
SFX_GAIN = 0.55                                       # the effects sit under the song; the mix is then limited and normalised so it cannot clip
RUNS = []                                             # (slot, start t, end t) for each run of shots in the same slot
for sg in segments:
    if RUNS and RUNS[-1][0] == sg["slot"]: RUNS[-1][2] = sg["t"] + sg["dur"]
    else: RUNS.append([sg["slot"], sg["t"], sg["t"] + sg["dur"]])
EV = []                                               # (file, place the sound at t, from, length, volume)
def ev(name, t, ln, vol, frm=0.0, end_at=False, center=False):
    if end_at: t = t - ln
    if center: t = t - ln / 2
    if t < 0: frm, ln, t = frm - t, ln + t, 0.0
    EV.append((name, t, frm, ln, vol))
ev("amb_wind", 0.0, max(0.5, drop_t), 0.30)                     # A: low air under the dark opening
nE = 0
for slot, t0, t1 in RUNS:
    if slot == "B":
        ev("riser_B", t0, 2.4, 0.55, end_at=True); ev("whoosh_B", t0, 1.3, 0.8, center=True)
    elif slot == "C":
        ev("whoosh_B", t0, 1.3, 0.5, center=True)
    elif slot == "D":
        ev("riser_C", t0, min(3.0, t0), 0.5, frm=9.3 - min(3.0, t0), end_at=True)
    elif slot == "E":
        nE += 1
        ev("impact_E" if nE == 1 else "shock_E", t0 - 0.05, 3.2, 0.95 if nE == 1 else 0.8)
        ev("bass_trans", t0, 2.0, 0.55)
    elif slot == "F":
        ev("fastwhoosh_F", t0, 1.7, 0.85, center=True); ev("electric_F", t0, 1.4, 0.35)
    elif slot == "G":
        ev("tunnel_G", t0, 2.4, 0.7, center=True); ev("bass_G", t0, 1.1, 0.85)
    elif slot == "H":
        ev("crowd_win_H" if t0 < drop_t + 10 else "chant_H", t0 - 0.2, 3.6, 0.8)
    elif slot == "I":
        ev("rumble_I", t0, min(3.0, t1 - t0 + 0.5), 0.45)
    elif slot == "J":
        ev("bell_J", t0 + 0.8, 5.0, 0.7)
SFX_USED = [e for e in EV if (SFXD / (e[0] + ".mp3")).exists()]
for e in EV:
    if e not in SFX_USED: print("missing sfx", e[0], flush=True)
SFX_FILES = sorted({e[0] for e in SFX_USED})
parts = []
for n_, (name, t, frm, ln, vol) in enumerate(SFX_USED):
    ii = 3 + SFX_FILES.index(name)
    parts.append(f"[{ii}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={frm:.3f}:end={frm + ln:.3f},asetpts=PTS-STARTPTS,"
                 f"afade=t=in:d=0.02,afade=t=out:st={max(0.0, ln - 0.35):.3f}:d=0.35,volume={vol * SFX_GAIN:.3f},adelay={int(t * 1000)}:all=1[x{n_}]")
labels = "".join(f"[x{n_}]" for n_ in range(len(SFX_USED)))
fc = (f"[0:a]asetrate=48000*{SLOW},aresample=48000,atrim=start={AUDIO_START:.3f}:duration={TOTAL:.3f},asetpts=PTS-STARTPTS,"
      f"volume='if(between(t,{qa - 0.1:.2f},{qb + 1.5:.2f}),0.4,if(between(t,{ca0:.2f},{ca1:.2f}),0.3,1))':eval=frame[m];"
      f"[1:a]aresample=48000,atrim=start=10.95:end=13.75,asetpts=PTS-STARTPTS,volume=1.6,adelay={int(qa * 1000)}:all=1[q1];"
      f"[1:a]aresample=48000,atrim=start=14.55:end=15.95,asetpts=PTS-STARTPTS,volume=1.6,adelay={int(qb * 1000)}:all=1[q2];"
      f"[2:a]aresample=48000,atrim=start={c_in:.3f}:end={c_end},asetpts=PTS-STARTPTS,afade=t=in:d=0.15,"
      f"afade=t=out:st={c_end - c_in - 0.5:.2f}:d=0.5,volume=2.2,adelay={int(ca0 * 1000)}:all=1[c];"
      + ";".join(parts) + (";" if parts else "") +
      f"[m][q1][q2][c]{labels}amix=inputs={4 + len(SFX_USED)}:normalize=0:duration=first,alimiter=limit=0.9:level=disabled,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=t=out:st={TOTAL - 0.7:.2f}:d=0.7[a]")
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(SONG), "-i", QUO, "-i", str(CALL)]
for n in SFX_FILES: cmd += ["-i", str(SFXD / (n + ".mp3"))]
subprocess.run(cmd + ["-filter_complex", fc, "-map", "[a]", "-c:a", "pcm_s16le", str(HERE / "v8_audio.wav")], check=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(HERE / "v8_video.mp4"), "-i", str(HERE / "v8_audio.wav"),
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_path)], check=True)
json.dump({"format": "lab-v8-edit/0.2", "song_speed": SLOW, "hits_on_timeline_s": [round(h[0], 3) for h in HITS_T],
           "call_word_on_timeline_s": round(call_t + CALL_WORD, 3), "reference": "YouTube P1Gh6u0MUzo", "drop_beat_index": DROP,
           "first_beat_index": K0, "slots": [sg["slot"] for sg in segments], "audio_start_s": round(float(AUDIO_START), 3), "lead_s": LEAD, "fps": FPS, "size": [W, H],
           "transition_frames_each_side": TR_HALF, "slot_transitions": SLOT_TR, "sfx": [list(e) for e in SFX_USED], "segments": segments, "subtitles": SUBS},
          open(HERE / "v8_plan.json", "w"), indent=1)
print("done", out_path, round(TOTAL, 2), "s")
