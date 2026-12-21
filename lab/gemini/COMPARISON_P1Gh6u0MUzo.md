# Test 1: Gemini capture vs. what is really in the video

Video: "THE GOAT Cristiano Ronaldo – Montagem Tomada [Edit] 4K" (YouTube `P1Gh6u0MUzo`, channel
iluxhaep, 32.7 s, 2560x1440, 60 fps). Song: MXZI – Montagem Tomada. The description says it was made
in After Effects, with sections Intro 00:00, Edit 00:10, Outro 00:29.

Gemini's full answer: `out/P1Gh6u0MUzo_v1.txt` (prompt: `CAPTURE_PROMPT.md`, about 40 s to answer).
Our measurements: `out/P1Gh6u0MUzo_measured.json` (`measure_ref.py`). Checked by eye on frames taken
every 0.5 s (contact sheets kept out of git).

## What Gemini got right

| Claim | Check |
|---|---|
| Intro: Man United tunnel walk with Puma banner, 0–2.5 s | Correct |
| Interview clip with subtitles ("someone's… don't like me… maybe I'm too good"), about 5–9.5 s | Correct |
| Drop at about 10 s, after the interview | Correct within 0.5 s. Measured: first flash at 10.43 s, and the description says "Edit 00:10" |
| Bicycle kick on a green-lit pitch, about 13 s | Correct (seen at 12.5–13 s) |
| Ronaldo shouting in a red Portugal kit, about 16 s | Correct |
| Bent over, "RONALDO 7" on his back, about 18.5–19.5 s, then again about 28.5–29.5 s | Correct. The same shot really is used twice |
| Hand on chest in a blue kit | Correct shot, but it appears at 15.5 s and 25.5 s; Gemini placed it at 23.8–25.2 |
| Radial "burst" transitions between shots | Correct. These blur bursts link most shots in the drop |
| Outro: anime face in a circle on black, "THANKS FOR WATCHING", fade | Correct (29.5–32 s) |
| Song name | Correct (it read it from the description) |

## What Gemini got wrong or could not know

- **Times are rough, about ±0.5–1 s.** Its drop shots are spaced almost evenly (about 1.4 s each),
  which looks like it sampled the video and estimated, not like real cut times.
- **Some detail can't be confirmed:** "4/2/07" text in the intro was not visible in our frames.
- **It does not give beats or exact cut times.** Those must come from measurement.

## What our measurement found

- Tempo about 99 BPM (librosa).
- Only 6 hard cuts were detected (12.37, 14.8, 16.07, 22.2, 24.63, 25.9 s). All 6 sit within 150 ms
  of a beat, with a median of about 13 ms (cuts land almost exactly on the beat in this edit).
- 19 flash frames (very bright single frames), several in clusters at 18.5 s and 28.4 s.
- The loudest 1-second stretch is at about 27 s.
- **Limit found:** most shot changes in this edit are hidden inside transition bursts and flashes, so a
  simple hard-cut detector misses them. The cut detector needs to treat bursts and flashes as shot
  changes too.

## Verdict

Gemini is good at the meaning layer: what each shot is, the order, the sections, the effects used, and
the feeling. It is weak on exact timing. That fits the plan: **Gemini for meaning, measurement for
timing**, and when the two disagree on a time, the measurement wins.

## Rules this edit suggests (to compare across more edits)

- Structure: intro with a spoken quote (about 10 s), the drop starts right as the quote ends, about
  19 s of fast shots, then a short outro sign-off.
- The quote sets the attitude ("maybe I'm too good"), and the drop is the proof.
- Most shots are linked by radial blur bursts and flashes rather than plain cuts.
- The strongest shots (bent over, hand on chest) are reused near the end.
