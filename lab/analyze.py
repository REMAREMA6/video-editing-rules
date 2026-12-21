"""Analyse the song (beats, energy) and the footage (shots, motion).

Writes lab/work/song.json and lab/work/shots.json.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np

LAB = Path(__file__).resolve().parent
WORK = LAB / "work"; WORK.mkdir(exist_ok=True)
MEDIA = LAB / "media"

SONG = MEDIA / "Volatile_Reaction.mp3"
SOURCES = [MEDIA / "tears_of_steel_720p.mov", MEDIA / "sintel_trailer-720p.mp4"]


def analyse_song():
    import librosa
    y, sr = librosa.load(SONG, sr=22050, mono=True)
    hop = 512
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, hop_length=hop)
    beat_t = librosa.frames_to_time(beats, sr=sr, hop_length=hop)
    onset_env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr, hop_length=hop, units="time")
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rms_t = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop)
    # energy at each beat (mean RMS over the beat interval), normalised 0..1
    e = []
    for i, t in enumerate(beat_t):
        t2 = beat_t[i + 1] if i + 1 < len(beat_t) else t + 60 / float(np.atleast_1d(tempo)[0])
        m = (rms_t >= t) & (rms_t < t2)
        e.append(float(rms[m].mean()) if m.any() else 0.0)
    e = np.array(e); e = (e - e.min()) / (e.max() - e.min() + 1e-9)
    # onset strength at each beat (how hard the beat hits), normalised
    on_t = librosa.frames_to_time(np.arange(len(onset_env)), sr=sr, hop_length=hop)
    hit = np.interp(beat_t, on_t, onset_env); hit = hit / (hit.max() + 1e-9)
    out = {
        "file": SONG.name,
        "duration": float(len(y) / sr),
        "tempo_bpm": float(np.atleast_1d(tempo)[0]),
        "beats": [round(float(t), 4) for t in beat_t],
        "beat_energy": [round(float(v), 4) for v in e],
        "beat_hit": [round(float(v), 4) for v in hit],
        "onsets": [round(float(t), 4) for t in onsets],
    }
    (WORK / "song.json").write_text(json.dumps(out, indent=1))
    print("song:", out["tempo_bpm"], "bpm,", len(out["beats"]), "beats,", round(out["duration"], 1), "s")


def analyse_shots():
    from scenedetect import detect, ContentDetector
    import cv2
    shots = []
    for src in SOURCES:
        scenes = detect(str(src), ContentDetector(threshold=27, min_scene_len=12))
        cap = cv2.VideoCapture(str(src))
        fps = cap.get(cv2.CAP_PROP_FPS)
        for a, b in scenes:
            s, e = a.get_seconds(), b.get_seconds()
            if e - s < 0.8:
                continue
            # sample ~6 frames per second, small size, measure motion + brightness
            ts = np.arange(s + 0.05, e - 0.05, 1 / 6)
            prev, diffs, lum = None, [], []
            for t in ts:
                cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
                ok, f = cap.read()
                if not ok:
                    break
                g = cv2.cvtColor(cv2.resize(f, (160, 90)), cv2.COLOR_BGR2GRAY).astype(np.float32)
                lum.append(g.mean())
                if prev is not None:
                    diffs.append(np.abs(g - prev).mean())
                prev = g
            if not lum:
                continue
            shots.append({
                "source": src.name, "fps": fps,
                "start": round(s, 3), "end": round(e, 3),
                "motion": round(float(np.mean(diffs)) if diffs else 0.0, 3),
                "luma": round(float(np.mean(lum)), 1),
            })
        print(src.name, len(scenes), "scenes")
    (WORK / "shots.json").write_text(json.dumps(shots, indent=1))
    print("usable shots:", len(shots))


if __name__ == "__main__":
    what = sys.argv[1:] or ["song", "shots"]
    if "song" in what:
        analyse_song()
    if "shots" in what:
        analyse_shots()
