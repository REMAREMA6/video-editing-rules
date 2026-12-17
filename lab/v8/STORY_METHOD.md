# How we capture edit rules and replicate them: the story is the key

Said by Victor, 2026-12-17. This is the pattern for every edit from now on.

## The idea

A video is a story. We do not replicate the video. We replicate the story.

The next edit may not be about Ronaldo. It may be another player, or another genre. What carries over is the story: take it, then find materials that tell it the same way. Same kind of sound, same kind of edits, same story progression.

Example (v8): the story is doubt, then proving them wrong. Our clips, sounds, edits and order all have to push that story: they doubt him, he answers on the pitch.

This is not perfect, but we can make do with it. For software rules we focus on the runtime rules; here we focus on the story.

## The steps

1. **Study the reference with the mental model** (`mental-model/`, Rule of Six: emotion, story, rhythm, eye-trace; watch before working). Study the picture, the sound and everything else, and ask what each part does for the story.
2. **Get materials** (clips, sounds, quotes, music) that can tell the same story.
3. **Study our own materials the same way**, through Gemini, before building. This is how we learn the sequence and what each piece can do.
4. **Match by job and by story, never by timings.** Each edit combination has a job in the story; our moment gets the combination whose job fits.
5. **Build, then check** picture and sound against the reference and against the story. Every next edit uses this same method.

(Documentation point: every new edit follows steps 1 to 5 above, with the sound layer below.)

Gemini is used for studying because it understands context. Grok may be better at raw sound analysis, but it does not understand the context, so we do not use it for this.

## Sound is part of the story

The mental model does not cover sound well. The reason is that sound is much harder to capture than picture: you can see an edit, but you cannot easily see a sound. It is still as important as the picture. So the rules here add sound as a layer to study, with Gemini, on the reference and on our own materials. We do not have to study it perfectly; we study some, and improve it each time.

### What to ask about the sound of a moment

What is it doing for the story right now (tension, doubt, release, proof)? What kind of sound is it (song, voice, bass hit, whoosh, crowd)? How loud is it against the music (quieter, same, louder)? How does it land on the picture (just before the cut, on the cut, just after, or not tied to a cut)? The question file is `lab/gemini/snd/S2.md`. Ask it moment by moment, on the reference and on our own video, then compare the two answers.

### What the sound study found (reference vs our v8)

- Sweeps and whooshes lead the cut (they start just before it). Hits and bass impacts land on the cut.
- Quote from the interview sits at about the level of the music, with a sweep leading into it. In v8 it was quieter and landed just after the cut.
- The reference keeps the song as the spine and uses heavy bass hits and impacts through the whole highlight block (about 16 to 28 s), getting louder, and it ends on a closing bass or whoosh hit and a fade.
- v8 leaned on the commentator call and crowd roar, then after about 24 s it was a plain beat with only subtle impacts and had no closing hit.
- We keep the commentator: it carries the line "he answers on the pitch". We do not copy the reference's channel outro card ("THANKS FOR WATCHING") or its exact clips and timings. That would copy the video, not the story.

### How Gemini is run (the Gemini route)

Gemini is used through the web page, signed in once in the Codespace browser profile. There is no Gemini API key in the repo and no Actions secret, so the Gemini questions run in the Codespace: start it, ask all the questions in one go, then stop it. Files get into the Codespace through the `xfer` workflow (put the asset name in `lab/xfer/job.txt`, it puts the file on the temporary branch `tmp-xfer`, the Codespace fetches it with git). Scripts: `lab/gemini/gemini_upload_ask.py` (new chat plus upload) and `lab/gemini/gemini_ask.py` (follow-up). Gemini sometimes answers with an error sentence; ask again.

## Worked example: v8 then v9

Reference: YouTube P1Gh6u0MUzo. Our result: `v8_edit.mp4` (release `lab-media`; plan in `lab/v4/v8_plan.json`). It is not exactly the reference, but it still tells the story, and it is the version Victor likes. See `lab/v8/COMBINATIONS.md` for the moments, the slots and the combinations.

`v9_edit.mp4` is v8 with the sound fixed. The picture is unchanged. Changes (`lab/v4/v9_sound.py`): sound effects a little louder (SFX gain 0.55 to 0.7); the B, C, F and G sweeps start 0.25 s before the cut; added bass hits at G and at the transition after I; added a closing impact before the end. Loudness: -13.5 LUFS, LRA 5.2 LU, true peak -4.8 dBFS (v8: -13.5 LUFS, LRA 5.3, peak -5.2).

Gemini on v9 (`lab/gemini/out/v9_S2.txt`): sweeps now read as "just before the cut", heavy bass drops and impacts read as "on the cut" and "louder" from about 12 to 24 s, the second half has driving bass, and the end has a final whoosh. The interview quote still reads as "quieter" and "just after", so that is the next sound thing to fix.

## Still different from the reference (honest list)

- Picture: the reference plays one highlight block twice with the same clips; v8 and v9 go once with different clips. Zoom transitions are much weaker and shorter than the reference (about 4 frames vs 14), there are no flash or glitch transitions, the colour is flatter, and there are more cuts.
- Smoke, neon outline, tunnel warp, iris and speed lines are code-made stand-ins for the reference's effects.
- Sound: the interview quote level and placement.

## Status

- Mental model: all 8 files are copied into `mental-model/` (README, index, priorities, tradeoffs, technique-choice, validation-thinking, implementation-report, build-artifacts/source-map). Each one was checked by hash against the source in the private agent repo (`payload/mental-model/`) and they match exactly.
- Sound study: done with Gemini on the reference and on v8 (`lab/gemini/out/ref_S2.txt`, `v8_S2.txt`, `v8_C3.txt`, `v8_vs_ref_V1.txt`) and on v9 (`v9_S2.txt`). Measurements: `lab/measure/results/`.
- v9 (sound fix) rendered on Actions and checked.
