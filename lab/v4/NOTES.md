# v4: our version of the "Montagem Tomada" Ronaldo edit

Reference: YouTube `P1Gh6u0MUzo` (see `lab/gemini/COMPARISON_P1Gh6u0MUzo.md`).
Footage: free clip packs from YouTube (`F42fW1CfHxk`, `mbfxxhPYHAE`, `p5Uf4k44E3w`) and the 2007
interview (`AEKqqaRb1CI`). Song: MXZI – Montagem Tomada, official version (`EYaP4h6njtI`), 129 BPM.
Media is not in git. Video: Sanity `cr7_montagem_tomada_our_version_v1.mp4`.

## How the footage was understood

- Gemini web logged each clip pack (what, emotion, size, best use, key second):
  `lab/gemini/out/*_footage.txt`, prompt `lab/gemini/FOOTAGE_PROMPT.md`.
- Gemini transcribed the quote with times (`QUOTE_PROMPT.md`). Checked against the speech energy:
  speech at 11.0–13.7 s and 14.6–15.85 s, matching Gemini's 10.9–15.8 s. The pause between was cut.
- Our own cut detection split the packs into clips (`clips.json`), and frames were checked by eye.
  One Gemini key moment (pointing shot at 38.0 s) landed on an ad board and was moved to 36.5 s.

## Rules taken from the reference

| Rule | Reference evidence | In our version |
|---|---|---|
| Spoken quote with subtitles over a quiet intro, drop right after | Gemini + frames | 16 beats of intro over the song's quiet break, the quote over beats 6–16, drop on beat 16 (44.4 s in the song) |
| Cuts on the beat | 6/6 hard cuts within 150 ms of a beat | 11/12 detected cuts on the beat, picture 80 ms ahead (target 100 ms, Victor's rule) |
| Radial blur bursts with colour split between shots | frames | 3 frames each side of every drop cut, bigger burst into the drop |
| White flashes | 19 flash frames | 26 flash frames: drop downbeats, plus a cluster on the bicycle kick |
| Shake on every beat in the drop | shake bursts about 0.62 s apart (one beat at 99 BPM) | shake on every beat; our detector sees it about every 2 beats (smaller amplitude) |
| Glow on players, fire / cold looks | frames | bloom, warm tint on triumph shots, cold tint on others |
| Callback: a strong shot comes back at the end | "bent over" shot used twice | the intro stare comes back as the outro, then "CR7" |
| Short outro sign-off | anime circle + "thanks for watching" | fade to black with "CR7" |

## Story order (beats)

Intro 0–16: profile → stare → the number 7 shirt in the final kit bag → quote ("maybe some ones,
they don't like me, but… maybe I'm too good").
Drop 16–56: goal vs Juventus → celebrations building up (jump, pointing, scream, shirtless) → header
→ the bicycle kick in slow motion (6 beats, flash cluster) → Zidane reacts → Buffon beaten → wide
celebration → hand on chest. Outro 56–64: the stare again, CR7.

## Not copied (can't, or not yet)

- Composited fire, flames and particle overlays (needs overlay footage).
- 4K / 60 fps output (rendered at 1080p, 30 fps).
