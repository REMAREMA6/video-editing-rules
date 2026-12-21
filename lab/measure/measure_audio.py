"""Tool-agnostic sound measurement of a finished edit.

usage: python3 measure_audio.py VIDEO_OR_AUDIO OUT.json WORKDIR

Layer 1, signals:
  beats, tempo, onsets (librosa) and loudness per 0.1 s
  stems: the mix split into vocals / drums / bass / other (Demucs), with the loudness of each per 0.1 s.
         Speech, shouts and added effects end up mostly in "vocals" and "other".
Layer 2, events:
  sound_events: labelled sounds with start / end / peak confidence, from PANNs (AudioSet, 527 classes),
                run on the full mix and on each non-drum stem. E.g. Speech, Shout, Cheering, Crowd,
                Applause, Clapping, Whoosh, Thump, Explosion, Boom, Whistle.
  speech:       what is said, word by word with times (faster-whisper), on the vocals stem.
  top_classes:  the 3 strongest sound classes every 0.5 s.
Every stage is optional: if a model can't load, the rest still runs and the error is recorded.
"""
import sys, os, json, subprocess, traceback, numpy as np

SRC, OUT, WORK = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(WORK, exist_ok=True)
res = {"source": SRC, "errors": {}}
mix = os.path.join(WORK, "mix.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-vn", "-ac", "2", "-ar", "44100", mix], check=True)

import librosa
y, sr = librosa.load(mix, sr=22050, mono=True)
oenv = librosa.onset.onset_strength(y=y, sr=sr)
tempo, bt = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, units="frames")
res["tempo_bpm"] = round(float(np.atleast_1d(tempo)[0]), 1)
res["beats"] = [round(float(t), 3) for t in librosa.frames_to_time(bt, sr=sr)]
res["onsets"] = [round(float(t), 3) for t in librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, units="time")]
hop = int(sr * 0.1)
res["loudness_db_per_0.1s"] = [round(float(v), 1) for v in librosa.amplitude_to_db(librosa.feature.rms(y=y, frame_length=hop * 2, hop_length=hop)[0], ref=1.0)]

# --- stems ---
stems = {}
try:
    subprocess.run([sys.executable, "-m", "demucs", "-n", "htdemucs", "-o", os.path.join(WORK, "sep"), mix], check=True,
                   stdout=subprocess.DEVNULL)
    sd = os.path.join(WORK, "sep", "htdemucs", "mix")
    for s in ["vocals", "drums", "bass", "other"]:
        p = os.path.join(sd, s + ".wav")
        if os.path.exists(p):
            stems[s] = p
            ys, _ = librosa.load(p, sr=22050, mono=True)
            rms = librosa.feature.rms(y=ys, frame_length=hop * 2, hop_length=hop)[0]
            res.setdefault("stem_loudness_db_per_0.1s", {})[s] = [round(float(v), 1) for v in librosa.amplitude_to_db(rms, ref=1.0)]
except Exception:
    res["errors"]["demucs"] = traceback.format_exc()[-800:]

# --- sound events (PANNs) ---
WANT = ["Speech", "Male speech, man speaking", "Female speech, woman speaking", "Shout", "Yell", "Battle cry", "Screaming",
        "Children shouting", "Crowd", "Cheering", "Applause", "Clapping", "Hubbub, speech noise, speech babble", "Chant",
        "Whoosh, swoosh, swish", "Thump, thud", "Explosion", "Boom", "Bang", "Slam", "Whip", "Crack", "Shatter", "Whistle",
        "Laughter", "Sound effect", "Zing", "Bouncing", "Ping", "Beep, bleep", "Static", "Reverberation", "Echo",
        "Television", "Radio", "Music", "Singing", "Rapping", "Drum", "Bass drum", "Snare drum", "Cymbal", "Synthesizer",
        "Heart sounds, heartbeat", "Gunshot, gunfire", "Air horn, truck horn", "Vehicle horn, car horn, honking", "Glitch"]
try:
    import torch
    _load = torch.load   # PANNs checkpoint (official Zenodo release) predates the zip format; torch>=2.6 refuses it by default
    torch.load = lambda *a, **k: _load(*a, **{**k, "weights_only": False})
    from panns_inference import SoundEventDetection, labels
    sed = SoundEventDetection(checkpoint_path=None, device="cpu")
    idx = {name: labels.index(name) for name in WANT if name in labels}
    events, top = [], {}
    sources = {"mix": mix, **{k: v for k, v in stems.items() if k != "drums"}}
    for sname, path in sources.items():
        a, _ = librosa.load(path, sr=32000, mono=True)
        fw = sed.inference(a[None, :])[0]               # (T, 527), 100 frames per second
        fps = 100.0
        k = 15; ker = np.ones(k) / k
        for name, ci in idx.items():
            p = np.convolve(fw[:, ci], ker, mode="same")
            on = p > 0.25
            i = 0
            while i < len(on):
                if not on[i]: i += 1; continue
                j = i
                while j + 1 < len(on) and on[j + 1]: j += 1
                if (j - i + 1) / fps >= 0.08:
                    events.append({"source": sname, "class": name, "start": round(i / fps, 2), "end": round((j + 1) / fps, 2),
                                   "peak": round(float(p[i:j + 1].max()), 3)})
                i = j + 1
        step = 50
        top[sname] = []
        for s0 in range(0, fw.shape[0], step):
            m = fw[s0:s0 + step].mean(0)
            best = np.argsort(m)[::-1][:3]
            top[sname].append({"t": round(s0 / fps, 1), "top": [[labels[b], round(float(m[b]), 3)] for b in best]})
    res["sound_events"] = sorted(events, key=lambda e: (e["start"], e["source"]))
    res["top_classes"] = top
except Exception:
    res["errors"]["panns"] = traceback.format_exc()[-800:]

# --- speech (what is said) ---
try:
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    target = stems.get("vocals", mix)
    segs, info = model.transcribe(target, word_timestamps=True, vad_filter=True)
    out = []
    for s in segs:
        out.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                    "words": [[round(w.start, 2), round(w.end, 2), w.word.strip(), round(w.probability, 2)] for w in (s.words or [])]})
    res["speech"] = {"language": info.language, "language_prob": round(info.language_probability, 2), "segments": out}
except Exception:
    res["errors"]["whisper"] = traceback.format_exc()[-800:]

json.dump(res, open(OUT, "w"), indent=1)
ev = res.get("sound_events", [])
print("tempo", res["tempo_bpm"], "| beats", len(res["beats"]), "| events", len(ev), "| speech segments",
      len(res.get("speech", {}).get("segments", [])), "| errors", list(res["errors"]))
