# v4 review: the beat must land on the action

Victor watched v4: the cuts follow the beat, but the beat does not follow the action. Moments
(strike, jump, scream) happen between beats, and some beats land where nothing happens.

## Gemini comparison (our upload vs. the reference), asked one question at a time

Answers: `lab/gemini/out/cmp_Q1..Q4.txt`, questions: `lab/gemini/cmp/`.

- Q1, our edit: every key moment sits mid-shot, about 0.2–0.4 s after the cut, with no cut or flash
  on it. Strike 8.7 s, jump 9.8 s, scream 13.3 s, bicycle-kick contact 21.3 s. The flashes for the
  kick came at 19.9 s and 20.2 s, before the contact.
- Q2, the reference: it also could not confirm frame-exact sync (all "unsure"). Gemini can't measure
  sync at frame level, so we have to.
- Q3: the reference follows the action better. The three clearest misses in ours: the strike
  (8.7 s), the jump (9.8 s) and the bicycle kick (21.3 s).
- Q4, techniques we lack: fire overlays (ref 0:20), tunnel/vortex transition (0:14), glowing outline
  on players (0:17), an outro graphic (0:30), letterbox bars (0:11).

## Our own measurement of why

1. **Planning bug:** the plan put each key moment at a fixed fraction of its shot (40% in), not on
   a beat. Result: key moments land about 190 ms before the nearest beat (see the table in the chat
   log / `v4_plan.json`).
2. **Rough key moments:** the key-moment times came from Gemini's footage log (±0.5–1 s). For the
   bicycle kick, the planned contact was 19.9 s but the real contact is 21.3 s.

The mental model already says this: TC001 (external cutting rhythm vs internal in-shot rhythm is the
lever) and "cutting on action for impact".

## The fix (tool-agnostic)

1. **Hit points, measured.** For every clip, record its hit points: the frame of contact, the top
   of the jump, the peak of the scream. Gemini gives the rough window; our motion measurement finds
   the exact frame (peak of motion change inside the window); a frame check confirms it.
2. **Plan around hit points, not shots.** The rule becomes: a hit point lands on a strong beat, with
   the accent (flash, shake, zoom punch) on that same frame. The cut comes 1–2 beats earlier, also on
   a beat. The speed of the shot is solved so both fit: speed = source time from cut to hit ÷ the
   time between those two beats.
3. **Measure it the same way on any edit.** New capture property: *action-to-beat offset*, the time
   from each detected hit point to the nearest strong beat, and whether an accent sits on it. Run it on
   the reference and on our replica, then compare the numbers. That makes the rule comparable
   data, not an instruction, and it doesn't depend on any editor.
