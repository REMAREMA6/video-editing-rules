# Hit points (v5)

A hit point is the frame the edit is built around: the contact with the ball, the top of a jump,
the peak of a scream. Rule from Victor (and the mental model's "cut on action" / TC001 rhythm
layers): the beat must land on the hit point, and the accent (flash, strong shake, zoom punch) sits
on that same frame. Cuts come one or two beats earlier, also on a beat.

## How each hit point was found

1. Gemini's footage log gives a rough key second (±0.5–1 s).
2. `hit_strips.py` shows frames every 0.2 s for ±1.2 s around it, and the peak of picture change.
3. The hit frame is read off by eye. For the two biggest moments, a closer strip was made
   (0.1 s and 0.05 s steps, cropped on the play).

**Lesson:** the motion peak alone is not reliable. In 8 of 16 clips it landed on a cut inside the
window (another shot starting), not on the action. Shot boundaries have to be removed before
looking for the motion peak.

| Clip | Gemini | Motion peak | Hit point (checked) | What it is |
|---|---|---|---|---|
| Juventus goal (F42) | 32.0 | 32.2 | **31.4** strike, **32.4** ball in the net | low strike, keeper beaten |
| jump (F42) | 19.8 | 19.3 | **19.9** | top of the jump |
| point (F42) | 36.5 | 37.6 | **35.5** | arm out, pointing |
| shirtless, Real Madrid (MBF) | 27.5 | 26.9 | **27.1** | shirt off, scream |
| Man United (MBF) | 36.4 | 35.85 | **36.0** | arms out |
| arms spread (F42) | 45.5 | 44.75 (a cut) | **45.5** | arms spread |
| Juventus scream (MBF) | 46.2 | 46.6 | **46.2** | scream |
| flex by the post (F42) | 50.0 | 50.45 | **49.6** | pose (shot starts at 49.2) |
| Portugal, shirtless (MBF) | 180.0 | 180.6 | **180.9** | the jump |
| Juventus celebration (MBF) | 33.0 | 34.15 | **33.0** | arms out (small moment) |
| bicycle kick (F42) | 61.5 | 60.65 (a cut) | **62.07** | foot meets the ball |
| Zidane (P5U) | 12.0 | 13.0 (a cut) | **11.0** | hands go to his head |
| Buffon (P5U) | 16.5 | 17.5 (a cut) | **15.5** | beaten, small |
| wide celebration (MBF) | 60.5 | 59.7 | **60.5** | the "Siu" landing |
| hand on chest (F42) | 66.5 | 67.55 (a cut) | **66.0** | hand on chest, small |

## How the plan uses them

For each shot: the cut is on beat c, and its hit point is pinned to beat c+h (the sound time of
that beat). The source runs faster before the hit (speeds up into it), at real speed between two hits,
and in slow motion after the last hit. The speeds are clamped so the shot never leaves its clip.
The goal shot has two hits: the strike lands ON the drop (beat 16) and the ball hits the net two beats
later. The bicycle-kick contact lands on beat 40 (a downbeat), with a flash cluster and slow motion after.

Check: `v5_edit.py --hitstills --noflash` renders exactly the frame shown on each hit beat. All 16
show the intended moment (`v5hits.jpg`, kept out of git).
