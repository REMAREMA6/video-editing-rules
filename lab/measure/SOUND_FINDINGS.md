# Sound design: reference vs our v5 (measured)

Run: GitHub Actions `measure-edit`, 2026-12-16. Data: `results/ref_audio.json`, `results/v5_audio.json`.

Both edits use the same song (MXZI "Montagem Tomada"). A sound that shows up in the reference but
not in v5 is therefore almost certainly something the editor **added**, not part of the song.

How it was measured: Demucs split each mix into vocals / drums / bass / other. PANNs (AudioSet
labels) then scored every 0.5 s of each part. faster-whisper wrote out the speech.

## What the reference adds on top of the song

| time (s) | what the labels say | where | likely meaning |
|---|---|---|---|
| 4.5–5.5 | Roar | bass part | low roar / riser into the drop |
| 5.4–7.5 | Speech ("someone, they don't like me, but…") | vocals + other | the quote |
| 8.5–9.5 | Speech | vocals | a second voice line |
| 9–13 | Boom, Smash/crash | mix + other | impact hits |
| 13.5–14.5 | Speech | vocals + other + mix | a third voice line |
| 17.5–24 | Boom, Smash/crash, Explosion (peak ~20.5 s and ~23.5 s) | mix | impact hits through the second block |
| 18.5–19.5, 20–20.5, 22.5–23.5 | Speech, Male speech | vocals | more short voice lines / commentary |
| 25.5–26.5 | Skateboard, Vehicle | mix + other | a rolling / whoosh-type effect |
| 28.5–29.5 | Vehicle, Car, Accelerating/revving | bass part | an engine-rev effect |
| 30–31.5 | Guitar + Speech | other + vocals | outro: a guitar sting with a voice line |

## What v5 has

- One voice line only: the quote, 2.6–6.8 s, which comes out much clearer (Speech 0.6–0.7).
- Everything else is the song. No Boom, Smash, Explosion, Vehicle, Roar or extra speech anywhere.

## In short

- The reference has about **7 voice moments** spread through the edit; v5 has **1**.
- The reference has **impact sounds (boom / crash)** in two blocks: 9–13 s and 17.5–24 s. v5 has **none**.
- The reference also uses a riser at the drop, a whoosh around 26 s, an engine rev around 29 s and a guitar outro.

## How sure this is

- The labels are weak: most non-music scores are 0.05–0.35, because the music is much louder.
  They show **where** something was added and roughly **what kind** it is. They are not exact names.
- "Speech" can be a commentator, a crowd shout or a voice sample; the labels can't tell these apart.
- Next check: cut each listed time window into a short clip and ask Gemini, one question at a
  time, what the sound is. Then write it next to the measurement here, marked as inference.

## Update 2026-12-17: left-over test (song subtracted)

Tool: `lab/measure/residual.py`. It finds where each part of the edit comes from in the song,
lines the song up under it, subtracts it, and reports what is left over. Checked first on a
made-up song with known added sounds (found all, no false alarms, also at 1.1x speed), then on
our own v5, where the truth is known (only the quote at 2.6-6.8 s): it found 2.79-6.76 s.
Results: `results/ref_left_over.json`, `results/v5_left_over.json`.

**Correction:** the reference does NOT use the song at normal speed. The best match is the song
slowed to about **0.76x** (about 98 BPM instead of 129.2). This agrees with the reference's own
measured tempo (99.4 BPM). The earlier "same song, so anything extra was added" reasoning above
assumed normal speed, so read the PANNs table above with care.

Left over in the reference after subtracting the slowed song:

| time (s) | band | likely |
|---|---|---|
| 0.0-8.9 | mostly mid, some low | intro: the quote (5.4-7.5) and other voice/sound layers; the song match is low here (0.63-0.82), so part of this may be the intro being processed differently |
| 11.4-11.7 | low | boom / impact |
| 14.5 | mid | short voice sound (Gemini heard "a brief excited male shout" at about 13.5 s) |
| 21.3-21.5 | low | boom / impact |
| 23.8, 24.2-24.6, 25.5 | low | impact hits |
| 31.7-32.7 | low | outro sound |

Gemini (S1, `lab/gemini/out/sound_S1.txt`, inference): the quote at 0:05 (about 4.5 s) and a short
excited male shout at about 0:13.5 during the tunnel transition; it could not tell whether whooshes
and bass hits are separate layers or part of the track.

For v6 this means: use the song slowed to about 0.76x, keep the quote in the intro, add a short
shout around the first big transition, and add low impacts on the hits in the second half.
