import librosa, numpy as np, json, sys
y, sr = librosa.load(sys.argv[1], sr=22050)
oenv = librosa.onset.onset_strength(y=y, sr=sr)
tempo, bt = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, units="frames")
beats = librosa.frames_to_time(bt, sr=sr)
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512))
freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
bass = S[freqs < 150].mean(0); t = librosa.frames_to_time(np.arange(S.shape[1]), sr=sr)
rms = librosa.feature.rms(y=y)[0]
def win(x, a, b): return float(x[(t >= a) & (t < b)].mean())
per = [(round(s, 1), round(win(rms, s, s + 1), 3), round(win(bass, s, s + 1), 2)) for s in np.arange(0, t[-1] - 1, 1.0)]
jumps = sorted([(per[i][2] - per[i - 1][2], per[i][0]) for i in range(1, len(per))], reverse=True)[:5]
hit = oenv[bt] / oenv[bt].max()
out = {"tempo": round(float(np.atleast_1d(tempo)[0]), 2), "ibi": round(float(np.median(np.diff(beats))), 4),
       "n_beats": len(beats), "beats": [round(float(b), 3) for b in beats], "hit": [round(float(h), 2) for h in hit],
       "bass_jumps": jumps, "per_second": per}
json.dump(out, open(sys.argv[2], "w"))
print("tempo", out["tempo"], "ibi", out["ibi"], "beats", len(beats), "first", out["beats"][:4])
print("biggest bass jumps (amount, second):", jumps)
print("per second (t, loud, bass):", per)
