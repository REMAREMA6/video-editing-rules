"""Our version of the "Montagem Tomada" Ronaldo edit (reference: YouTube P1Gh6u0MUzo).

Rules copied from the reference (Gemini capture + our measurements, see lab/gemini/):
  - intro over a quiet part of the song with a spoken quote and subtitles; the drop hits as it ends
  - every change happens on a beat; the picture leads the beat by LEAD seconds (Victor's rule)
  - shots are joined by radial zoom-blur bursts with colour split, plus white flashes
  - shake on every beat during the drop (measured in the reference: about one beat apart)
  - glow on the players, warm "fire" on triumph shots and cold blue on the others
  - big moments are slowed down; goals use a fast-to-slow speed curve
  - a strong shot from the intro comes back at the end (callback), then a short outro
The plan is in BEATS, so it fits whatever tempo the song has.

usage: python3 v4_edit.py [scale] [--stills t1,t2,...]
"""
import sys, json, math, subprocess, pathlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).parent
M = pathlib.Path("/workspaces/video-editing-rules/lab/media/v4")
SCALE = float(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else 1.0
STILLS = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")] if "--stills" in sys.argv else None
W, H, FPS, LEAD = int(1920 * SCALE) // 2 * 2, int(1080 * SCALE) // 2 * 2, 30, 0.10
FONT = "/workspaces/video-editing-rules/lab/media/fonts/BebasNeue-Regular.ttf"
SONG = M / "song_EYaP4h6njtI.wav"
song = json.load(open(M / "song.json"))
B, HIT = np.array(song["beats"]), np.array(song["hit"])

# drop = the beat where the bass comes back after the quiet break (about 44 s into this song)
cand = [i for i, b in enumerate(B) if 43.5 <= b <= 45.5]
DROP = cand[int(np.argmax([HIT[i] for i in cand]))] if cand else int(np.argmin(abs(B - 44.4)))
K0 = DROP - 16                       # first beat of the edit
NB = 64                              # beats in the edit: 16 intro, 40 drop, 8 outro
bt = B[K0:K0 + NB + 1] - B[K0]       # beat times on our timeline (beat k = shot boundary k)
AUDIO_START = B[K0] - LEAD           # so each beat sounds LEAD s after its shot boundary
TOTAL = bt[-1]

S = {k: str(M / f"src_{k}.mp4") for k in ["F42fW1CfHxk", "mbfxxhPYHAE", "p5Uf4k44E3w", "AEKqqaRb1CI"]}
F42, MBF, P5U, QUO = S["F42fW1CfHxk"], S["mbfxxhPYHAE"], S["p5Uf4k44E3w"], S["AEKqqaRb1CI"]
# (source, clip start, clip end, key moment, beats, role, look)
# key moments: Gemini's footage log (lab/gemini/out/*_footage.txt), checked on frames
PLAN = [
    (F42, 0.3, 3.8, 2.0, 2, "intro", "cold"),     # profile, blue training top
    (F42, 11.8, 16.6, 14.0, 2, "intro", "cold"),  # purple kit stare
    (F42, 8.8, 11.8, 10.0, 2, "intro", "cold"),   # the number 7 shirt in the final kit bag
    (QUO, 10.95, 13.75, None, 6, "quote", "plain"),   # "maybe some ones, they don't like me, but"
    (QUO, 14.55, 16.9, None, 4, "quote", "plain"),    # "maybe I'm too good"
    (F42, 27.8, 33.8, 32.0, 4, "goal", "fire"),   # DROP: low strike vs Juventus
    (F42, 16.6, 22.8, 19.8, 2, "big", "fire"),    # jumping celebration
    (F42, 34.8, 38.7, 36.5, 2, "big", "fire"),    # pointing, shouting
    (MBF, 32.0, 35.6, 33.0, 2, "big", "cold"),    # Juventus celebration
    (MBF, 35.6, 37.5, 36.4, 2, "mid", "fire"),    # Man United celebration
    (MBF, 24.5, 32.0, 27.5, 2, "big", "fire"),    # shirtless with the shirt in hand
    (F42, 44.5, 48.8, 45.5, 2, "big", "cold"),    # arms spread
    (MBF, 43.4, 48.5, 46.2, 2, "big", "fire"),    # Juventus scream
    (F42, 48.8, 52.8, 50.0, 2, "big", "fire"),    # shirtless flex by the post
    (MBF, 176.5, 189.5, 180.0, 2, "big", "fire"), # Portugal, shirtless
    (F42, 52.8, 55.8, 54.0, 2, "mid", "cold"),    # header in the box: build-up to the kick
    (F42, 60.5, 62.8, 61.5, 6, "peak", "cold"),   # THE bicycle kick, slow motion
    (P5U, 10.4, 15.0, 12.0, 2, "react", "cold"),  # Zidane reacts
    (P5U, 15.0, 18.4, 16.5, 2, "react", "cold"),  # Buffon, beaten
    (MBF, 55.6, 69.5, 60.5, 2, "big", "fire"),    # wide celebration
    (F42, 65.8, 67.8, 66.5, 4, "big", "cold"),    # hand on chest
    (F42, 11.8, 16.6, 14.0, 8, "outro", "cold"),  # callback: the stare from the intro, then CR7
]
assert sum(p[4] for p in PLAN) == NB, sum(p[4] for p in PLAN)
QUOTE_BEAT = 6
Q2 = float(bt[QUOTE_BEAT + 6] - bt[QUOTE_BEAT])   # second quote piece starts with its shot
SUBS = [(0.05, 1.15, "MAYBE SOME ONES"), (1.45, Q2, "THEY DON'T LIKE ME, BUT"), (Q2 + 0.05, Q2 + 1.6, "MAYBE I'M TOO GOOD")]

def speed_curve(role):
    """returns (speed at start, at key, at end, where the key sits in the shot 0..1)"""
    return {"intro": (0.75, 0.75, 0.75, 0.5), "quote": (1, 1, 1, 0), "goal": (2.2, 0.45, 0.9, 0.45),
            "big": (1.8, 0.55, 0.8, 0.4), "mid": (1.6, 0.6, 1.0, 0.4), "peak": (1.4, 0.3, 0.5, 0.35),
            "react": (1.0, 0.6, 0.6, 0.4), "outro": (0.6, 0.45, 0.4, 0.3)}[role]

def src_times(p, n):
    src, a, b, key, beats, role, look = p
    if role == "quote": return [a + i / FPS for i in range(n)]
    s0, sk, s1, uk = speed_curve(role)
    sp = [(s0 + (sk - s0) * (u / uk) ** 0.6) if u < uk else (sk + (s1 - sk) * ((u - uk) / (1 - uk))) for u in np.linspace(0, 1, n)]
    t = np.concatenate([[0], np.cumsum(sp[:-1]) / FPS])
    t = t - t[int(uk * (n - 1))] + key            # the key moment lands at uk
    t = np.clip(t, a + 0.02, b - 0.05)
    return list(t)

class Reader:
    """Reads a source forward only; returns the frame for any (increasing) time, blended for slow motion."""
    def __init__(self, path, t0, t1):
        info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                               "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split("/")
        self.fps = float(info[0]) / float(info[1] if len(info) > 1 else 1)
        self.t0 = max(0.0, t0 - 0.05)
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{self.t0:.3f}", "-i", path, "-t", f"{t1 - self.t0 + 0.2:.3f}",
                                   "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        self.idx, self.prev, self.cur = -1, None, None
        self.next_frame()
    def next_frame(self):
        buf = self.p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: return False
        self.prev, self.cur = self.cur, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        self.idx += 1
        return True
    def at(self, t):
        fi = (t - self.t0) * self.fps
        while self.idx < int(fi) + 1 and self.next_frame(): pass
        if self.prev is None or self.idx > int(fi) + 1: return self.cur
        w = fi - int(fi)
        return self.prev if w < 0.08 else cv2.addWeighted(self.prev, 1 - w, self.cur, w, 0)
    def close(self): self.p.kill()

# --- looks -------------------------------------------------------------------------------------
lut_c = np.clip((np.arange(256) / 255 - 0.5) * 1.18 + 0.5, 0, 1) * 255
LUT = lut_c.astype(np.uint8)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.5 * (((xx / W - .5) ** 2) * 1.6 + ((yy / H - .5) ** 2) * 2.2)).clip(0.45, 1)[..., None]
TINT = {"fire": np.array([0.35, 0.75, 1.25], np.float32), "cold": np.array([1.25, 0.95, 0.55], np.float32), "plain": np.array([1, 1, 1], np.float32)}

def grade(img, look, sat):
    g = cv2.LUT(img, LUT)
    if sat != 1:
        grey = cv2.cvtColor(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        g = cv2.addWeighted(g, sat, grey, 1 - sat, 0)
    if look == "cold": g = cv2.addWeighted(g, 0.9, np.full_like(g, (60, 30, 10)), 0.1, 0)
    if look == "fire": g = cv2.addWeighted(g, 0.92, np.full_like(g, (10, 40, 90)), 0.08, 0)
    return g

def glow(img, look, amount):
    q = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(q, cv2.COLOR_BGR2GRAY)
    mask = np.clip((gray.astype(np.float32) - 130) / 70, 0, 1)[..., None]
    br = cv2.GaussianBlur(q.astype(np.float32) * mask * TINT[look], (0, 0), 6)
    br = cv2.resize(br, (W, H), interpolation=cv2.INTER_LINEAR)
    return np.clip(img.astype(np.float32) + br * amount, 0, 255)

def radial_blur(img, amount):
    """zoom-blur burst: average of zoomed copies, made at half size"""
    h2, w2 = H // 2, W // 2
    s = cv2.resize(img, (w2, h2), interpolation=cv2.INTER_AREA).astype(np.float32)
    acc = s.copy()
    n = 6
    for i in range(1, n):
        z = 1 + 0.06 * amount * i
        Mz = cv2.getRotationMatrix2D((w2 / 2, h2 / 2), 0, z)
        acc += cv2.warpAffine(s, Mz, (w2, h2), borderMode=cv2.BORDER_REFLECT)
    acc = cv2.resize(acc / n, (W, H), interpolation=cv2.INTER_LINEAR)
    return acc

def chroma(f, px):
    if px < 1: return f
    out = f.copy(); px = int(px)
    out[..., 2] = np.roll(f[..., 2], px, axis=1); out[..., 0] = np.roll(f[..., 0], -px, axis=1)
    return out

FONT_CACHE = {}
def text_layer(txt, size, yfrac):
    key = (txt, size, yfrac)
    if key not in FONT_CACHE:
        im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
        f = ImageFont.truetype(FONT, int(size * SCALE))
        tw = d.textlength(txt, font=f); d.text(((W - tw) / 2, H * yfrac - size * SCALE / 2), txt, font=f, fill=255)
        a = np.asarray(im, np.float32) / 255
        FONT_CACHE[key] = (a[..., None], cv2.GaussianBlur(a, (0, 0), 5 * SCALE)[..., None])
    return FONT_CACHE[key]

# --- render ------------------------------------------------------------------------------------
rng = np.random.default_rng(7)
segments, k = [], 0
for p in PLAN:
    segments.append({"src": pathlib.Path(p[0]).stem, "clip": [p[1], p[2]], "key": p[3], "beat": k, "beats": p[4],
                     "role": p[5], "look": p[6], "t": round(float(bt[k]), 3), "dur": round(float(bt[k + p[4]] - bt[k]), 3)})
    k += p[4]

out_path = HERE / ("v4_edit.mp4" if SCALE == 1 else "v4_preview.mp4")
if STILLS is None:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(HERE / "v4_video.mp4")],
                           stdin=subprocess.PIPE)
log = open(HERE / "v4_edit.resolved.jsonl", "w")
drop_t, n_total = float(bt[16]), int(round(TOTAL * FPS))
fno = 0
for si, (p, seg) in enumerate(zip(PLAN, segments)):
    end_f = int(round((seg["t"] + seg["dur"]) * FPS)) if si < len(PLAN) - 1 else n_total
    nf = end_f - fno
    st = src_times(p, nf)
    want = None
    if STILLS is not None:
        want = [i for i in range(nf) if any(abs((fno + i) / FPS - s) < 0.5 / FPS for s in STILLS)]
        if not want: fno = end_f; continue
    rd = Reader(p[0], min(st), max(st))
    role, look = p[5], p[6]
    for i in range(nf):
        t = (fno + i) / FPS
        src = rd.at(st[i])
        if want is not None and i not in want: continue
        u = i / max(nf - 1, 1)
        in_drop = drop_t - 1e-6 <= t < float(bt[56])
        # zoom push, and a punch on the first frames of drop shots
        z = 1.04 + 0.05 * u if role in ("intro", "quote", "outro") else 1.08 + 0.04 * u
        if in_drop and i < 4: z += 0.08 * (1 - i / 4)
        # shake on every beat of the drop
        sx = sy = 0.0
        if in_drop:
            kb = int(np.searchsorted(bt, t + LEAD, side="right") - 1)
            since = t + LEAD - bt[kb]
            amp = 16 * SCALE * max(0.0, 1 - since / 0.22) * (0.6 + 0.6 * HIT[min(K0 + kb, len(HIT) - 1)])
            ang = rng.uniform(0, 2 * math.pi) if since < 1.5 / FPS else (kb * 2.39)
            sx, sy = amp * math.cos(ang + since * 40), amp * math.sin(ang + since * 33)
        Mx = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); Mx[0, 2] += sx; Mx[1, 2] += sy
        img = cv2.warpAffine(src, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        sat = 0.7 if role in ("intro", "outro") else (0.85 if role == "quote" else 0.95)
        img = grade(img, look, sat)
        f = glow(img, look, 0.25 if role in ("intro", "quote") else (1.7 if role in ("big", "goal", "peak") else 1.0))
        # burst transition: last 3 and first 3 frames around every cut after the intro shots
        edge_in, edge_out = i, nf - 1 - i
        burst = 0.0
        if si >= 2 and edge_in < 3: burst = max(burst, 1 - edge_in / 3)
        if si < len(PLAN) - 1 and si >= 1 and edge_out < 3 and PLAN[si + 1][5] != "quote" or (si == 2 and edge_out < 3):
            burst = max(burst, 1 - edge_out / 3)
        if si == 4 and edge_out < 5: burst = max(burst, 1.4 * (1 - edge_out / 5))   # the big burst into the drop
        if burst > 0:
            f = f * (1 - min(burst, 1)) + radial_blur(np.clip(f, 0, 255).astype(np.uint8), 1.5 * burst) * min(burst, 1)
            f = chroma(f, 14 * SCALE * burst)
        f = f * VIG
        # flashes: on drop downbeats, and a cluster on the bicycle kick
        flash = 0.0
        if in_drop:
            kb = int(np.searchsorted(bt, t + LEAD, side="right") - 1); since = t + LEAD - bt[kb]
            if (kb - 16) % 4 == 0 and since < 0.1: flash = 0.85 * (1 - since / 0.1)
        if role == "peak":
            key_t = seg["t"] + 0.35 * seg["dur"]
            for d in (0, 0.13, 0.26):
                if 0 <= t - key_t - d < 2 / FPS: flash = max(flash, 0.9)
        if flash > 0: f = f * (1 - flash) + 255 * flash
        # subtitles during the quote
        if role == "quote":
            q_t = t - float(bt[QUOTE_BEAT])
            for a0, a1, txt in SUBS:
                if a0 <= q_t < a1:
                    a, sh = text_layer(txt, 84, 0.86)
                    f = f * (1 - sh * 0.7); f = f * (1 - a) + 255 * a
        # outro: fade to black, CR7 comes up
        if role == "outro":
            fade = min(1, max(0, (t - (seg["t"] + 1.2)) / 1.4))
            f = f * (1 - 0.85 * fade)
            ca = min(1, max(0, (t - (seg["t"] + 1.6)) / 0.8)) * min(1, max(0, (TOTAL - 0.25 - t) / 0.6))
            if ca > 0:
                a, sh = text_layer("CR7", 300, 0.5)
                f = f * (1 - sh * 0.6 * ca); f = f * (1 - a * ca) + 255 * a * ca
        if t < 0.35: f = f * (t / 0.35)
        out = np.clip(f, 0, 255).astype(np.uint8)
        if STILLS is not None:
            cv2.imwrite(str(HERE / f"still_{t:05.2f}.jpg"), cv2.resize(out, (480, 270)))
        else:
            enc.stdin.write(out.tobytes())
            log.write(json.dumps({"frame": fno + i, "t": round(t, 3), "seg": si, "src": seg["src"], "src_t": round(float(st[i]), 3),
                                  "zoom": round(z, 3), "shake_px": round(math.hypot(sx, sy), 1), "burst": round(burst, 2),
                                  "flash": round(flash, 2)}) + "\n")
    rd.close()
    fno = end_f
    print("segment", si, seg["src"], seg["role"], nf, "frames", flush=True)

if STILLS is not None: sys.exit(0)
enc.stdin.close(); enc.wait()
# audio: song from AUDIO_START, quote pieces on top with the song turned down under them
qa = float(bt[QUOTE_BEAT]); qb = qa + Q2
fc = (f"[0:a]atrim=start={AUDIO_START:.3f}:duration={TOTAL:.3f},asetpts=PTS-STARTPTS,"
      f"volume='if(between(t,{qa - 0.1:.2f},{qb + 1.5:.2f}),0.4,1)':eval=frame[m];"
      f"[1:a]atrim=start=10.95:end=13.75,asetpts=PTS-STARTPTS,volume=1.6,adelay={int(qa * 1000)}|{int(qa * 1000)}[q1];"
      f"[1:a]atrim=start=14.55:end=15.95,asetpts=PTS-STARTPTS,volume=1.6,adelay={int(qb * 1000)}|{int(qb * 1000)}[q2];"
      f"[m][q1][q2]amix=inputs=3:normalize=0:duration=first,afade=t=out:st={TOTAL - 0.6:.2f}:d=0.6[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SONG), "-i", QUO, "-filter_complex", fc, "-map", "[a]",
                "-c:a", "pcm_s16le", str(HERE / "v4_audio.wav")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "v4_video.mp4"), "-i", str(HERE / "v4_audio.wav"),
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_path)], check=True)
json.dump({"format": "lab-v4-edit/0.1", "reference": "YouTube P1Gh6u0MUzo", "song": SONG.name, "drop_beat_index": DROP,
           "first_beat_index": K0, "audio_start_s": round(float(AUDIO_START), 3), "lead_s": LEAD, "fps": FPS, "size": [W, H],
           "segments": segments, "subtitles": SUBS}, open(HERE / "v4_plan.json", "w"), indent=1)
print("done", out_path, round(TOTAL, 2), "s")
