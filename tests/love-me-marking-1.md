# Marking 1: motion-studio issue 5 (2026-12-21)

Marked against `love-me-answer-key.md`. Do not copy into Motion Studio before a retest.

## Result: not passed

| Section | Score | Needed |
|---|---|---|
| Picture, must find (9) | 5 found, 1 partial, 3 missed | all 9 |
| Sound (4) | 0 | 3 |
| Picture with sound (3) | 0 | 2 |
| Story (3) | about 1 | 2 |

## Found
- All 8 hard cuts, each within 0.3 s.
- LOVE text, its handwritten white glowing style, its changing layout, and the final fade.

## Partial
- Letter-by-letter reveal: seen only around 15 to 17 s.

## Missed
- The near-freeze in all 9 shots (the main technique).
- Letter pop-in overshoot.
- Slow push-in during freezes.
- The song and the repeated "love me"; that freezes land on it.

## Wrong
- Reported a smaller central picture with black bars. The video fills the frame.
- Transcription returned no words, though the song has sung words.

## Why
It judged from sampled still frames and never listened. Its loudness peaks (1.25, 4.25, 7.25, 10.25, 13.25, 14.75, 16.0, 17.75, 19.0 s) match the freeze times, but it did not connect them.

## To fix in the art before a retest
1. Measure motion frame by frame, to find speed changes and freezes.
2. Require a listening pass with a tool that can hear; treat an empty transcript as a tool failure to check.
3. Look at consecutive frames around each text appearance.
