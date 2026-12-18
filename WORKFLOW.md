# Workflow: from a reference video to our finished video

Corrected 2026-12-18 from what the owner said. This replaces the earlier version of this file. It belongs to issue #7.

## The idea in one paragraph

We take a reference video and study it with the mental model (`mental-model/`) until we understand its **story**. The story, written in a fixed structured format, **is the video editing rules**: it is the specification for that video. Then we find materials that fit the story, build our own video so it tells the same story, and finally study our finished video with the same lens to check that its story matches the reference's story.

## The workflow

1. **Get the reference video.** The owner gives a link.
2. **Study it through the mental model.** Look at the video with the lens of the mental model and find out everything that makes the story stand out. That is not only picture and sound. It includes the edits, the edit combinations (picture and sound together), the materials and the clips used, and the moments in the story. Sound is always included. Both Gemini (it can watch video) and the agent do the study. The agent also takes screenshots and compares them, so it is not only Gemini's word.
3. **Write the story as the rules.** The result of the study is the video editing rules for that video. They are written in the structured format described under Decisions below: one row per story moment. See `rules/KBDiPNIlnJ4.md` for the first one.
4. **Say what materials the story needs.** Do not ask the owner what materials he has. Tell him what the story needs. Good materials matter as much as the edits: if the story has a moment, our clips must have that kind of moment, and weak materials ruin a good edit.
5. **Check materials against the story.** If the owner provides materials, check whether they fit the story and tell him plainly whether they do. If they do not fit, say so.
6. **Find materials when they do not fit or there are none.** Either the owner looks, or the agent looks. The agent can ask Gemini, which is connected to YouTube and can give videos, timestamps and moments. The agent also searches YouTube itself and never trusts Gemini alone.
7. **Build the video with the story in mind.** The video has to tell the story. Apply the rules.
8. **Study our finished video with the same lens, with the raw materials in view.** Gemini cannot understand a finished video if it does not see what it was made from. So it always gets all three together: the reference video, the raw materials of our finished video (the individual clips we gathered), and the finished video. Use the mental model, ask Gemini, do our own research, and take screenshots to compare side by side with the reference. Then check what Gemini says against what we see ourselves.
9. **Compare the stories.** Does the story our video tells match the story the reference tells? If not, fix the video and check again. This is the end of the workflow.

Sanity is only the place where a downloaded video is kept. It is not part of the workflow.

## Rules that always apply

- An example the owner gives is never a definition and never a fallback. The definition is the definition.
- The video is the video and the story is the story. Two different videos can tell the same story.
- Never copy a reference by its timings. Replicate the story, not the video.
- Read edits as combinations (picture and sound together), each with a job. Do not read single effects.
- Vary the combinations to fit each moment of the story. Whether a combination fits the story is what counts.
- Do exactly what the owner asks, in the form he asks. Do not add extra scope.

## Decisions

- **The format of the story/rules (decided 2026-12-18 with the owner).** One row per story moment, in story order. Each row has five parts: picture, sound, edit combination (picture and sound together), job in the story, and material needed. Material needed is a kind of footage, never a name; the footage a reference happened to use is listed separately and is not a definition. Timings are not part of the rules; they are kept only as observed notes.
- **Downloading the reference video.** Proven 2026-12-18, see below.

## The browser (set up 2026-12-18)

The agent needs to sign in to YouTube and Gemini and drive them itself. This is done with a cloud machine, not a VNC app and not GitHub Actions, so the agent can see what goes wrong while it runs.

- **The machine:** an Uppcoder stack (free Spark plan, Debian, 3 GB RAM, no root, no Docker). The agent reaches it over SSH through the token proxy's SSH automation service, which keeps the SSH key. Each command is a new connection, so long jobs are started in the background and checked later. A command is limited to 10 minutes and 512 KiB of output.
- **Firefox:** installed with pixi in `~/app` on that machine, on a virtual phone-shaped screen (Xvfb display :99). Its profile is `~/.config/mozilla/firefox/` and holds the Google sign-in, so it survives restarts. WebDriver BiDi listens on port 9222 on the machine only. The agent drives Firefox with a small Node script using `puppeteer-core` in `~/pp` (`check.mjs`, `gem.mjs`).
- **Signed-in account:** a throwaway Google account. Proven on 2026-12-18: Google account page, Gemini and YouTube all open while signed in.
- **The cloud browser:** the session also has a separate cloud browser. It starts with no Google account. On 2026-12-18 the owner signed it in to the same account through the sign-in card (password and phone confirmation typed by the owner). It can open YouTube and take screenshots, but each action can raise an approval pop-up in the app.
- **Signing in again:** if Google logs the account out, the owner signs in through a screen page served from the machine (noVNC with a text box and Paste, Send, Enter, Tab buttons). The page needs port 8000, which the machine's default Express app also uses. The Express app was stopped on 2026-12-18 to free the port. Restart it with the supervisor program named `framework` when the screen page is no longer needed. The screen password is not stored in this repo.
- **Limits:** only 3 GB of memory. Some commands that contain web addresses are refused by the proxy. A command's output is cut at about 60,000 characters when it comes back through the proxy.

## Downloading a video and getting frames (proven 2026-12-18)

- Download: yt-dlp and ffmpeg run on the machine and use the signed-in Firefox profile for YouTube. The test Short (21.9 s, 720x800, AV1 video, opus sound) downloaded fine. It needs Node as a JavaScript runtime for YouTube's challenge.
- Upload to Sanity: a streaming upload from the machine through the token proxy worked, and the file fingerprint matched. Sanity accepts up to 100 MB per file.
- Frames: the agent cannot view frames on the machine, so a contact sheet (one frame per second, tiled, kept under about 45 KB per image) is made with ffmpeg and sent back as base64 in two parts, then decoded and viewed. Measurements (cuts, freezes, loudness) are also made with ffmpeg on the machine.
- Risk: the throwaway account can be flagged by YouTube. If it is blocked, say so plainly and find another way.
