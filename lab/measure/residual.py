"""Which sounds did the editor add on top of the song?

usage: python3 residual.py EDIT_VIDEO SONG_AUDIO OUT.json

1. Find how the song was placed in the edit: overall speed (the editor may have sped it up or
   slowed it down) and, for every 3-second window of the edit, where in the song it comes from
   (editors cut and repeat song parts).
2. Line the song up under the edit window by window and subtract it (spectral subtraction,
   with a gain fitted per frame). What is left over is sound the song does not contain:
   voice lines, shouts, impacts, whooshes.
3. Report, every 0.1 s: how well the song matched there, and how much sound is left over,
   plus the left-over events (start, end, strength, the frequency band they sit in).
"""
import sys, json, numpy as np, librosa

EDIT, SONG, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SR, HOP, NM = 22050, 256, 96
FPS = SR / HOP
edit, _ = librosa.load(EDIT, sr=SR, mono=True)
song0, _ = librosa.load(SONG, sr=SR, mono=True)

def mel(y):
    return librosa.feature.melspectrogram(y=y, sr=SR, n_fft=2048, hop_length=HOP, n_mels=NM, power=2.0)

E = mel(edit)
LE = np.log1p(E * 1e3)

def norm(m):
    m = m - m.mean(0, keepdims=True)
    return m / (np.linalg.norm(m, axis=0, keepdims=True) + 1e-9)

NE = norm(LE)
WIN, STEP = int(3 * FPS), int(0.5 * FPS)

def best_offsets(NS):
    """For each edit window, the song frame offset with the highest mean cosine similarity."""
    res = []
    for s in range(0, NE.shape[1] - WIN + 1, STEP):
        w = NE[:, s:s + WIN]
        # sliding correlation via FFT over the song axis: sum over bands of xcorr
        n = NS.shape[1] + WIN
        nfft = 1 << (n - 1).bit_length()
        acc = np.zeros(nfft)
        F1 = np.fft.rfft(NS, nfft, axis=1)
        F2 = np.fft.rfft(w[:, ::-1], nfft, axis=1)
        acc = np.fft.irfft((F1 * F2).sum(0), nfft)
        valid = acc[WIN - 1:NS.shape[1]] / WIN   # index k = song start frame
        k = int(np.argmax(valid))
        res.append((s, k - 0, float(valid[k])))
    return res

# overall speed: try a grid of speed ratios, keep the one with the best median window score
trials = []
for ratio in [0.80, 0.85, 0.90, 0.95, 1.0, 1.05, 1.10, 1.15, 1.20, 1.25]:
    song = librosa.resample(song0, orig_sr=SR, target_sr=int(round(SR / ratio))) if ratio != 1.0 else song0
    NS = norm(np.log1p(mel(song) * 1e3))
    offs = best_offsets(NS)
    trials.append((float(np.median([o[2] for o in offs])), ratio))
trials.sort(reverse=True)
best_ratio = trials[0][1]
# refine around the best ratio
fine = []
for ratio in np.round(np.arange(best_ratio - 0.04, best_ratio + 0.0401, 0.01), 3):
    song = librosa.resample(song0, orig_sr=SR, target_sr=int(round(SR / ratio))) if abs(ratio - 1) > 1e-9 else song0
    NS = norm(np.log1p(mel(song) * 1e3))
    offs = best_offsets(NS)
    fine.append((float(np.median([o[2] for o in offs])), float(ratio), song, offs))
fine.sort(key=lambda x: -x[0])
score, ratio, song, offs = fine[0]
S = mel(song)

# per-frame residual using each window's offset (frames get the offset of the window centred nearest)
T = E.shape[1]
frame_off = np.full(T, -1); frame_sim = np.zeros(T)
for s, k, sim in offs:
    lo, hi = s + WIN // 2 - STEP // 2, s + WIN // 2 + STEP // 2
    if s == 0: lo = 0
    if s + STEP + WIN > T: hi = T
    for t in range(max(lo, 0), min(hi, T)):
        frame_off[t] = k - s; frame_sim[t] = sim
# Each frame tries the offsets of the nearby windows and keeps the one that leaves the least
# over, so a cut in the song (the offset jumps) is not counted as an added sound.
cands = sorted({k - s for s, k, _ in offs})
win_off = [(s + WIN // 2, k - s) for s, k, _ in offs]
mel_f = librosa.mel_frequencies(n_mels=NM + 2, fmax=SR / 2)[1:-1]
bands = [(0, int(np.searchsorted(mel_f, 300))), (int(np.searchsorted(mel_f, 300)), int(np.searchsorted(mel_f, 2500))), (int(np.searchsorted(mel_f, 2500)), NM)]
resid = np.ones(T); resid_band = np.zeros((T, 3)); total = E.sum(0) + 1e-12
centres = np.array([c for c, _ in win_off])
for t in range(T):
    near = np.argsort(np.abs(centres - t))[:3]
    best = None
    for idx in near:
        o = win_off[idx][1]; st = t + o
        if st < 0 or st >= S.shape[1]: continue
        e, sv = E[:, t], S[:, st]
        m = sv > 0
        g = np.median(e[m] / (sv[m] + 1e-12)) if m.any() else 0.0
        r = np.maximum(e - g * sv * 1.25, 0)
        f = r.sum() / total[t]
        if best is None or f < best[0]: best = (f, r, o)
    if best is None: continue
    resid[t] = best[0]; frame_off[t] = best[2]
    for i, (a, b) in enumerate(bands): resid_band[t, i] = best[1][a:b].sum() / total[t]

def smooth(x, n=5): return np.convolve(x, np.ones(n) / n, mode="same")
rs = smooth(resid)
base = float(np.median(rs)); thr = max(0.25, base * 2.5)
events, i = [], 0
while i < T:
    if rs[i] <= thr: i += 1; continue
    j = i
    while j + 1 < T and rs[j + 1] > thr: j += 1
    if (j - i + 1) / FPS >= 0.08:
        bd = resid_band[i:j + 1].mean(0)
        events.append({"start": round(i / FPS, 2), "end": round((j + 1) / FPS, 2), "peak_left_over": round(float(rs[i:j + 1].max()), 3),
                       "song_match": round(float(frame_sim[i:j + 1].mean()), 3),
                       "band": ["low (<300 Hz: boom/impact/bass)", "mid (300 Hz-2.5 kHz: voice/shout)", "high (>2.5 kHz: whoosh/hiss/clap)"][int(np.argmax(bd))]})
    i = j + 1

step = int(0.1 * FPS)
timeline = [{"t": round(t / FPS, 1), "left_over": round(float(rs[t:t + step].mean()), 3), "song_match": round(float(frame_sim[t:t + step].mean()), 3),
             "song_time": round((t + frame_off[t]) / FPS * ratio, 2) if frame_off[t] > -T else None} for t in range(0, T, step)]
out = {"edit": EDIT, "song": SONG, "song_speed_ratio": ratio, "speed_trials": [[round(a, 3), b] for a, b in trials],
       "median_song_match": round(score, 3), "left_over_baseline": round(base, 3), "threshold": round(thr, 3),
       "events": events, "timeline": timeline}
json.dump(out, open(OUT, "w"), indent=1)
print("speed ratio", ratio, "| median song match", round(score, 3), "| baseline left-over", round(base, 3), "| events", len(events))
for e in events: print(e)
