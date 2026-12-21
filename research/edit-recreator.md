# Research note: Ahsuu27488/edit-recreator

Written 2026-12-19 after the owner shared the repo as possible inspiration. Nothing from it has been installed or run. This is a reading of its README, file list, `reference/analyse.md` and `reference/sound.md`.

Repo: https://github.com/Ahsuu27488/edit-recreator (MIT licence)

## What it is

A Claude Code plugin and skill that recreates a short-form edit (TikTok, Reels, Shorts, CapCut or After Effects template) with the user's own clips. It measures the reference (every cut, flash, transition, speed ramp, slow motion, text position and colour), rebuilds the edit in Remotion, and compares its render with the reference side by side, frame by frame, until they match.

## What is useful for us

All of it belongs to checkbox 2 (inspect) and checkboxes 5 and 6 (recreate and verify) in issue #7. None of it replaces context or story.

| Tool in the repo | What it does | Where it could help us |
|---|---|---|
| `motion_profile.py` | Per-frame motion. Finds every transition window and draws a speed graph. | Finding the slowed moments on the sung line, more exactly than our quick motion measurement. |
| `find_cuts.py` | Hard cuts and one-frame flashes, listed separately. | Cut and freeze list for any reference. |
| `song_map.py` | Tempo, beat grid, drops (uses librosa). | Where the sound hits. It also prints where to start a song so a drop lands on a chosen moment. |
| `pair_sheet.py`, `pair_hi.py` | Reference-versus-ours sheets, every frame or large and ruled. | Checkbox 6, comparing our video with the reference. |
| `sync_check.py` | Proves audio and cuts did not move between two renders. | Checkbox 6. |
| `make_sfx.py` | Synthesises whoosh, hit, stamp, click, riser, ding, glitch with no downloads. | Sound effects without licence problems. |
| `vo_words.py` | Word timings of a voiceover (faster-whisper). | A possible helper for the sung words. Not tested on singing. |
| `speed_match.py` | Finds which source frame each reference frame shows (slow motion, freezes, reverse). | Only works when the source clip is available. |

It also has a method for studying the reference: extract every frame, study each transition window one frame at a time, write a scene plan with measured numbers and the footage each scene needs (reference/analyse.md). The last point is close to our rule that the story says what material it needs.

Loudness advice in reference/sound.md: master the final mix to -14 LUFS, true peak -1 dB (the Reels and Shorts norm). One licensing note there: a commercial song cannot be baked into a file you post as an ad, so the post version should be built without the song and the song added in the app. The sound doc also says to check which section of a song a trend actually uses before assuming.

## What we should not copy

- **The goal.** It copies the reference by measured timings and layers, with swapped footage. Our rule is the opposite: never copy a reference by its timings, and an example is never a definition. The story is the rule.
- **There is no context step.** Nothing in it asks why the sound or the clips were used, or what the video means. That is the gap our checkbox 3 fills.
- **Remotion.** It builds in Remotion, which is free for individuals and companies of up to 3 people, and needs a company licence above that (stated in the repo's own licence section).
- **GPU tools.** RIFE, BiRefNet and Real-ESRGAN run on CPU but slowly. Our Uppcoder machine has no GPU and 3 GB of RAM.

## Not done

No script from the repo was run on our test video. Whether to run its cut, motion and beat scripts on KBDiPNIlnJ4 (for checkbox 2 only) is waiting for the owner's go-ahead.
