# Workflow: from reference video to edited video

Written 2026-12-18. This is how the owner wants reference videos studied and rules gathered. Follow it step by step.

## The process

1. The owner gives a link to the reference video.
2. Download the video and save it to Sanity (see "Getting the video" below).
3. Study the video through Gemini, using the mental model (`mental-model/`): the picture and the sound, and the story of the video.
4. Compile the rules from what Gemini says and from our own analysis of the same video.
5. Ask the owner if he has materials (clips, sound).
6. If he has materials, use them.
7. If he has none, ask Gemini to find materials on YouTube (Gemini can read YouTube). Also search ourselves. Never trust only Gemini's result.
8. With the materials gathered, start editing and apply the rules, so the owner's videos follow the same rules as the reference videos.

## Rules that always apply

- An example the owner gives is never a definition and never a fallback. The definition is the definition.
- The video is the video and the story is the story. Two different videos can tell the same story.
- Never copy a reference by its timings.
- Read edits as combinations (picture and sound together), each with a job. Do not read single effects.
- Do not repeat the same combination across a video. Vary the combinations to fit each moment of the story.

## The browser (set up 2026-12-18)

A cloud machine from Uppcoder (free Spark stack, Debian, 3 GB RAM, no root, no Docker) runs a real Firefox that is signed in to a throwaway Google account (Gemini and YouTube both work). There is no VNC app and no GitHub Actions run. The agent works with it directly and can see what is wrong while it runs.

- **Reaching the machine:** over SSH, through the token proxy's SSH automation service (the key stays on the proxy). Each command runs in a new connection, so long jobs are started in the background and checked later. A command is limited to 10 minutes and 512 KiB of output.
- **Firefox:** installed with pixi in `~/app` on the machine. It runs on a virtual screen (Xvfb display :99, phone-shaped), with WebDriver BiDi listening on port 9222 on the machine itself. The agent drives it with a small Node script using `puppeteer-core` in `~/pp` (see `check.mjs` there). The Google sign-in is kept in the Firefox profile, so it survives restarts.
- **Signing in again:** if Google logs the account out, the owner signs in once through a screen page served from the machine (noVNC with a text box and buttons for pasting). The page and its password are not stored in this repo.
- **Limits:** only 3 GB of memory; some commands that contain web addresses are refused by the proxy; the machine's address may be blocked by some sites.

## Getting the video (plan, not yet proven)

The owner wants to use the signed-in YouTube session of the browser, and stream the download straight into Sanity so the file is not kept on the machine.

Not yet tested:
- Installing a downloader (yt-dlp) on the machine.
- Whether YouTube accepts the download from this machine's address, even when signed in.
- Streaming from the machine to Sanity through the proxy (the proxy's limit is 1 GiB per file).
- Risk: the throwaway account can be flagged for downloading.

If the download is blocked, say so plainly and find another way. Do not guess.
