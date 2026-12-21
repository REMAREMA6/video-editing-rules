# Marking 3: motion-studio issue 5, automated re-test (2026-12-21 20:30 UTC)

Marked against `love-me-answer-key.md`.

## Result: not passed

- Gained: all 8 cuts at the exact times (two detectors agreed).
- Also reported: correct format (972 x 1080, 60 fps, 21.87 s) and a tempo estimate of 103 BPM (not in the key).
- No new finding on: near-freezes, letter pop-in, push-in, the song or "love me", picture with sound, story.
- LOVE text: the text reader failed to read it. The earlier manual findings are the only ones.

Scores counting earlier findings are unchanged from marking 2: picture 5 found, 1 partial, 2 missed of 8; sound 0 of 4; picture with sound 0 of 3; story about 1 of 3.

## Fix next
1. Measure motion on every frame, not only sampled ones. Long low-motion runs after a short burst are the freezes.
2. Add a step that transcribes or listens to the song.
