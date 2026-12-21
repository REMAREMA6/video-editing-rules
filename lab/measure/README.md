# lab/measure: measuring edits in finished videos

These tools read only the finished file, the frames and the sound. They don't care which editor
made the video, so the same numbers can be taken from a reference edit and from our replica, and
then compared.

Three layers:
1. **Signals, exact:** per-frame sharpness, blur direction (zoom vs spin), zoom / rotation / pan from
   optical flow, shake, brightness, white frames, saturation, hue, colour split (red/blue
   misalignment), vignette, black bars, shot change; for sound: beats, onsets, loudness, and the mix
   split into vocals / drums / bass / other.
2. **Events, built from the signals:** shots, transitions (kind, length, centre, strength, zoom,
   rotation, colour split, brightness change), flashes, shake windows; labelled sound events (speech,
   shout, cheering, crowd, whoosh, thump, explosion, clapping…) with start and end; the words spoken,
   with times.
3. **Meaning from Gemini** (what a shot shows, its emotion), attached to the same timestamps and
   marked as inference. Not done by these tools.

Files:
- `measure_video.py`: picture measurements. Runs anywhere with ffmpeg + OpenCV.
- `measure_audio.py`: sound measurements (librosa, Demucs stems, PANNs sound events, faster-whisper).
- `compare.py`: puts two measured edits side by side, including a check for repeated effect blocks.
- `run.py` + `.github/workflows/measure-edit.yml`: GitHub Actions runner. To measure, push a job file
  to `lab/measure/jobs/` on `edit-lab`; results are committed to `lab/measure/results/`.

## Prior work this builds on

- TransNetV2 / OmniShotCut / ClipShots: shot-boundary and transition detection research. These
  mostly classify cuts, dissolves, wipes and fades; none measure stylised zoom blurs, so blur
  direction and flow-based zoom/rotation are measured here directly.
- MovieCuts: cut-type recognition (e.g. "cutting on action"); useful vocabulary for later.
- Google's "Automatic Non-Linear Video Editing Transfer": recovers effect parameters (scale and
  position over time) from an example video, the same idea as the zoom/rotation measurements here.
- PANNs (AudioSet, 527 classes): frame-wise sound event detection.
- Demucs: splits music from voices and other sounds.
- faster-whisper: speech with word timestamps.

## First result (local run of the picture part, 2026-12-16)

| | reference (P1Gh6u0MUzo) | our v5 |
|---|---|---|
| zoom-type transition length (median) | 14 frames (~0.47 s) | 6 frames (~0.2 s) |
| rotation during zoom transitions | ~1.7°/frame | ~0.9°/frame |
| colour split in transitions | ~2 px | ~26 px |
| black bars (letterbox) | 48% of frames | 8% |
| colour (median hue) | 219° (cold blue) | 97° (green) |
| vignette (corner / centre) | 0.38 (strong) | 0.67 (light) |

The reference also repeats a block: 12 transitions starting at 10.4 s come back at 20.2 s, with the
same lengths, kinds and rotations.
