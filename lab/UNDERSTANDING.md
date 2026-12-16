# Understanding the footage before editing (lab notes, 2026-12-16)

## Why the first Ronaldo edit felt hollow

The beat timing was right (cuts about 0.1 s ahead of the beat), but the story was weak. The video
agent's own mental model (`agentic-frameworks/video-editing-methodology-framework/live-global/mental-model/video-editing/`)
names the reasons:

- **P001 Rule of Six:** rank what a cut must serve: emotion first, then story, then rhythm, then
  eye-trace, then planarity, then 3-D continuity. Never trade a higher one for a lower one.
  The edit served rhythm only.
- **P002 Watch before working:** build a picture of what was shot before choosing edit points.
  The edit picked shots by type (close-up / wide) without knowing what happens in them.
- **P003 Dual objective:** meeting low-level measurements alone gives a "hollow video". The edit
  hit every timing measurement and still felt empty.
- **P004 Find the moments first:** locate the time ranges first, then edit.

This matches the repo's `specification/SEMANTIC-EVENT-GRAPH.md` layers: the edit used only the
signal layer, and skipped entity, action and narrative.

## What to find out about each shot before editing

For every shot: what happens, who is in it, whether the player has the ball, the emotion, how big
the moment is (small / medium / big), and whether it works as an opening, a build-up, a peak or an
ending. The edit then places shots by their role in the story, and the beats decide the timing.

## How we get that understanding

- **YouTube** works from the Codespace with Victor's spare Google account. He signed in through a
  shared screen of the Codespace browser (noVNC). The session lives in the browser profile and a
  private cookie file outside the repo. yt-dlp needs the cookies plus the Deno JavaScript runtime.
  Tested: signed in, and a test video downloaded with picture and sound.
- **Gemini web** (same Google account, already signed in) is used to watch and listen to videos and
  answer questions: what happens, at which timestamps, the best moments. The account is a throwaway
  account, so a ban risk is accepted; use is kept light.
- **Transcripts:** YouTube's "Show transcript" panel or auto captions, or Whisper on the audio.
  Football edits usually have only music, so the visual description matters more than words.

## Helpers built for phone use (in the Codespace, `lab/browser/`)

- `remote_browser.sh`: starts Xvfb, Chromium (saved profile, CDP port 9222), x11vnc and noVNC on
  port 6080, shared privately through the Codespace port.
- `paste.html`: a noVNC page with Paste / Enter / Backspace / Clear buttons. It reads the phone
  clipboard and types it into the remote screen, showing only the first 2 characters of passwords.
  Tested: typing into the Google sign-in page and Clear both work.

## Existing editing skills worth reusing (found 2026-12-16)

Editing skills, not video-generation skills. Ones that send footage to an unknown cloud service
were left out.

| Skill | Why it is relevant |
|---|---|
| `ecliptic-ai/skills` → beat-sync-video-editing | Beat-synced edits from a source video plus a song, with Gemini choosing the clips. Closest to our plan. |
| `iart-ai/motion-design-skills` → beat-sync-editing | The craft of cutting on rhythm: when a cut lands. |
| Qwen `video-edit` plugin | "Watch the material first" review step, plus pacing-rhythm and music-beat-sync craft notes. |
| `browser-use/video-use` | The model reasons from a transcript plus visuals it asks for when needed. |
| `kajisho5/ffmpeg-skill` | Runs and measures edits (probe, scenes, beats, checks). It executes; it does not decide. |
| `heygen-com/skills` → video-edit | Plain ffmpeg/ffprobe recipes. |

Next step: read each one's SKILL.md and keep the parts that fill our gaps (understanding shots,
story order, speed ramps), rather than writing them from scratch.
