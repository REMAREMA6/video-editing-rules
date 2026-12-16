# Edit lab findings (branch `edit-lab`)

This branch is the working lab for **video editing rules**. The aim is the same as `software-rules`:
capture data about an edit that can be **measured and compared**, so a second video can be made with
the same editing rules and then checked against the first.

Videos are stored in Sanity (project "Video Editing Rules", `gjyaqzhk`, dataset `production`).
Copyrighted footage and music never go into this repo, because the repo is public.

---

## 1. What we measure, and why project files

- A finished (flattened) video is only frames and sound. You cannot read the edit back out of it the
  way a browser lets you read the DOM and computed CSS.
- So, for now, the "runtime" we read is a **project file** (the editor's source). We render it and log
  what every frame resolved to (`*.resolved.jsonl`: which clip, which source time, scale, position,
  flash, shake, text).
- Then we measure the output (cut times, flash brightness, beat phase) to check the render did what the
  project file said.

## 2. Two rules from Victor (confirmed in tests)

1. **Beats drive changes.** Find the song's beats first. Cuts and effects happen on beats.
   Never stretch the song to fit fixed template times.
2. **The picture leads the beat.** The new clip starts about **0.1 s before** the beat, so the eye
   and ear register the hit together.

How we test rule 2: detect the cuts in the render, detect the song's beats, and take the
strength-weighted average gap (beat time minus cut time). A good edit sits near +100 ms and stays
steady from start to end.

| Render | Measured lead | Verdict |
|---|---|---|
| CR7 template v1 (song stretched to 152 BPM) | +59 ms (+52 / +68) | steady, a bit short |
| Comb-fit 154.95 BPM | +82 ms then −157 ms | drifts, rejected |
| CR7 template v2 (offset 23.993 s, tempo 0.91941) | **+98 ms** (+89 / +109) | target hit |

## 3. Short-form football edits: how they are built (research)

Short edits do not tell a story. They are built around the song.

- **Styles:** velocity (speed ramps), aura / phonk (slow, moody close-ups, then hard cuts on the drop),
  cinematic / story (voiceover), hard After Effects style, trend formats (skull, freeze frame),
  debate / ranking.
- **Shape:** a hook in the first ~1.5–2.3 s, then build, escalate, finish on the loudest moment,
  then loop back to the start.
- **Techniques:** cut on the bass drop, white flash on kicks, effects used sparingly,
  60 fps footage or higher for velocity ramps.

## 4. Where footage can come from (tested 2026-12)

Direct download with yt-dlp, from the Codespace:

| Site | Result |
|---|---|
| YouTube | blocked: "Sign in to confirm you're not a bot" |
| TikTok | blocked: "No working app info" |
| Instagram | blocked: HTTP 429 |
| X | needs login |
| Vimeo | HTTP 403 |
| Dailymotion | works, but only 288p |
| **Bilibili** | **works** using `av` links (BV pages gave 412) |

In a real browser (Playwright Chromium in the Codespace, CDP port 9222, saved profile):

| Site | Result |
|---|---|
| Bilibili | search loads ✅ |
| YouTube | page loads, player asks to sign in ❌ |
| TikTok | "Something went wrong", even after Refresh ❌ |
| Instagram | navigation fails (ERR_HTTP_RESPONSE_CODE_FAILURE) ❌ |

YouTube, TikTok and Instagram need a signed-in session (ideally a spare account). Robot checks are
handed back to Victor, not bypassed.

## 5. Alight Motion template (real project file)

Full format notes are in `lab/am/NOTES.md`. In short: times in ms, layers listed bottom to top,
keyframe time 0..1 over the layer, easing stored on the destination keyframe,
transform = T(location+pivot)·R·S·T(−pivot), `blending="mask"` multiplies everything below.

## 6. Ronaldo aura edit test (`lab/v3`)

**Footage:** Bilibili av116705451839765, "C罗 VS 智利全场触球" (Ronaldo vs Chile, all touches),
1920x1080, 30 fps, 269 s. 97 shots detected. Shots 40–61 (129–165 s) are a sponsored ad and are excluded.
The footage has no Ronaldo goal, so the aura style was chosen (close-ups and presence, not a goal).

**Shot labels (by eye from the contact sheets):**
- close-ups: 95 (stare), 90/91 (sunlit profile), 11, 29, 63/64, 84–87, 76 (hands on head)
- back of jersey: 14, 81, 82, 73/74
- walking: 89, 96 (armband), 12 (lineup), 13, 5
- wide action: 17–33, 62–72, 78, 88, 93

**Song:** PASSO BEM SOLTO (Slowed), ATLXS, from Bilibili av114330183931005. 116 s, 117.4 BPM,
beat gap 511 ms, very regular. Drop at beat 32 (16.65 s). Downbeats every 4 beats.

**Font:** Bebas Neue (Google Fonts, open licence).

**Plan (in beats, not seconds):** uses song beats 16 to 56.
- Build (beats 16–32): 8 close-up / walking shots, 2 beats each, played at 0.85× speed. The last one
  rushes in (zoom to 1.35) into the drop. Title "CRISTIANO RONALDO" over beats 16–20.
- Drop (beats 32–56): alternate wide action and close-ups, mostly 1 beat each.
  Wide shots ramp 1.8× → 0.55× (velocity). Close-ups 0.7× with frame blending.
  White flash (0.75) on drop downbeats. Shake when the beat's hit strength is above 0.45.
  Ends on "CR7" over beats 54–56 on the stare shot.
- Look: cold, desaturated grade (saturation 0.72, contrast 1.18), vignette.
- Every cut starts 0.10 s before its beat (rule 2).

**Framing:** close-ups are a 9:16 crop around the player. The OpenCV build in the Codespace has no
face detector, so the crop positions are set by hand per shot (`MANUAL_X`). Wide shots were first
placed full-width over a blurred fill, but that made them a thin strip in the middle of a vertical
video; they are now scaled to 1.7× width (centre crop) so the action fills more of the screen.

**Known limits of this test:** the source has the uploader's watermark and the Bilibili logo; the
centre crop on wide shots can miss the ball when play is near the touchline.

Outputs (not in git): `edit.mp4` in Sanity; `plan.json` and `edit.resolved.jsonl` are committed.
