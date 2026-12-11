# Capture report: cap-001-one-piece-edit-full

**Spec:** REMAREMA6/video-editing-rules @ `3dbcc8243c07ac2c305419684cbef91a0745a2bd`, schema `video-property-capture` 1.0.0 (the full artifact validated against it; repo validator passed)
**Asset:** `YTDown.com_..._One-Piece_003_1080p.mp4` (in the repo root), SHA-256 `1d4d36e763a47a7fe998924a31a960e379b5cd2d04a0375daa97c4ea70a1406b`, 10,887,361 bytes
**Scope:** profile `full-reference-capture-v1`, facets F01-F15, all 78 baseline property IDs given a status
**Overall status:** `complete_with_gaps`

## Key results
- 1920x1080 H.264 High, yuv420p 8-bit, bt709/tv, progressive; **constant** 24000/1001 fps, 450 frames, PTS step 1001 for every frame. AAC LC 44.1 kHz stereo; audio runs 62.6 ms longer than video. No subtitle streams.
- **31 confirmed cuts** (32 segments, lower bound), 11 further boundaries left uncertain, 30 candidates reviewed and rejected. Median segment 0.54 s, shortest 0.083 s (2 frames), longest 1.63 s. 22 of 30 non-fade cuts coincide with low-sharpness (motion-blur) frames. Ends with a fade to near-black (luma non-increasing from frame 410, steepest after about frame 422) and a title card.
- On-screen text: only **"EDITED BY MOLOB"**, readable by OCR from frame 431 to the end.
- 42 exact duplicate consecutive frames (all 2-frame holds); no longer freezes.
- Audio: -7.9 LUFS integrated, LRA 2.2 LU, true peak +0.9 dBTP, decoded samples above full scale (398 L / 511 R). About 72% of energy below 250 Hz. Tempo estimate 132.5 BPM.
- Cut-to-onset alignment: 9 of 31 cuts within 50 ms of an onset, median offset 84 ms. Random placement does as well in about 39% of trials, so beat-sync intent is **not** established.

## Not done / unresolved
- No human review: every native-frame decision and the semantic annotation came from the capturing model.
- ffmpeg scdet disagrees with reviewed decisions (44 low-score events, 6 confirmed boundaries); not reconciled.
- Not run: speech/music/sound-event/prosody/affect (F11), subject geometry and tracking (F05), glow/vignette/noise/sharpening/interpolation (F13/F12), objective or subjective quality (F14), dialogue acts, topics, narrative relations (F15).
- Blur threshold, OCR cutoff and detector thresholds are ad hoc and unvalidated.
- Source provenance is declared by filename only; no claim about editing tools or intent is supported.

## In this folder
- `CAPTURE-REPORT.md`: this file
- `tool-versions.json`: tool versions used
- `views/`: index view, constraint brief and timeline map (generated from the full artifact)

## Not in this folder
The canonical `capture-artifact.json` (about 230 KB: 149 observations, 65 evidence items with SHA-256, 10 recorded executions, constraints, coverage, validation) and the 12 MB `evidence/` folder (raw tool output, per-frame metrics, review sheets, one contact strip per boundary, derivative audio) could not be pushed through the GitHub proxy used for this commit, which only accepts content typed into the request. The views above point to them and are summaries only. Until the full artifact is added, the numbers here cannot be re-checked from this folder alone.
