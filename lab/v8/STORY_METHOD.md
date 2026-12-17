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
5. **Build, then check** picture and sound against the reference and against the story.

Gemini is used for studying because it understands context. Grok may be better at raw sound analysis, but it does not understand the context, so we do not use it for this.

## Sound is part of the story

The mental model does not cover sound well. The reason is that sound is much harder to capture than picture: you can see an edit, but you cannot easily see a sound. It is still as important as the picture. So the rules here add sound as a layer to study, with Gemini, on the reference and on our own materials. We do not have to study it perfectly; we study some, and improve it each time.

What to ask about the sound of a moment: what is it doing for the story right now (tension, doubt, release, proof)? What kind of sound is it? How does it land on the picture? How loud is it?

## Worked example: v8

Reference: YouTube P1Gh6u0MUzo. Our result: `v8_edit.mp4` (release `lab-media`; plan in `lab/v4/v8_plan.json`). It is not exactly the reference, but it still tells the story, and it is the version Victor likes. See `lab/v8/COMBINATIONS.md` for the moments, the slots and the combinations.

What v8 still needs on sound: a proper study of the reference's sound and of our sounds through Gemini, then fixing the choice and timing of each sound.

## Status

- Mental model: all 8 files are copied into `mental-model/` (README, index, priorities, tradeoffs, technique-choice, validation-thinking, implementation-report, build-artifacts/source-map). Each one was checked by hash against the source in the private agent repo (`payload/mental-model/`) and they match exactly.
- Sound study: not started yet.
