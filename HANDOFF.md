# Handoff (updated 2026-12-21)

For starting a new chat. Read this first, then `WORKFLOW.md`, then `README.md`.

## Where we are

**First full run done. The owner called it a good success.** A story was taken from a reference video and told again with different footage (wrestling to football).

- Reference: https://youtube.com/shorts/KBDiPNIlnJ4 (saved in Sanity as `test-kbdipniljn4.mp4`).
- Context: `context/`. The message the owner chose: **icons we love**.
- Story and rules: `rules/KBDiPNIlnJ4.md`.
- Clips and cut points: `materials/football_2026-12-21.md`.
- Build script: `edit/love_draft1.py`.
- Result: `love_football_draft1.mp4` in Sanity (project `gjyaqzhk`, dataset `production`), 1080x1200, 60 fps, about 22 seconds.

The owner's decision: do not refine this video now. Produce many videos first, to learn from them.

## Known weaknesses of draft 1 (lessons, not tasks)

- Ending (moment 8): the hug is about 2 s, one man has his back to the camera, the frame is not symmetrical.
- No watermark; the owner has not given a name.
- The build was checked from still frames only, not watched in motion or listened to.
- The "signature" clip had a burned-in caption and watermark that had to be cropped out. Prefer clean sources.
- Cut points and crop positions in the script were set by hand, shot by shot.

## How to build the next one

1. Study the reference (picture and sound), find its context, write the story and rules.
2. Say what kind of clip each moment needs. The owner downloads the clips himself and uploads them to Sanity, named by moment number. YouTube refused the downloader on the Uppcoder server; the agent does not use the owner's signed-in session to get past that.
3. Read frames, pick cut points, record them in `materials/`.
4. Copy `edit/love_draft1.py`, change the shot table, and time cuts to the song's sound hits, not to the reference's cuts.

Run the script as `python3 script.py <clips folder> <output.mp4> <font file>`. The clips folder holds `m1.mp4` to `m8.mp4` and `ref.mp4` (for the song). Font: Permanent Marker (npm `@fontsource/permanent-marker`). Needs ffmpeg, OpenCV, NumPy, Pillow.

## How to work with Victor

- Do exactly what he asks, in the form he asks. Do not add extra content, findings or scope. If you will not do something, say so plainly.
- Keep replies short, concrete and in plain words. Do not stop in the middle of a clear task.
- Work on GitHub: a branch, a pull request, then merge.
- The number one rule is in `README.md`: an example is never a definition and never a fallback.
- Follow `WORKFLOW.md` step by step. Do not ask him what materials he has. Tell him what the story needs.
- Sanity stores videos. The Uppcoder machine is not storage.
- Never paste secrets (SSH key, service keys, the screen password) into chat or into this repo.

## State of this repo

- `main` holds the current work (issue #7, 2026-12-21). Work on a new branch, open a pull request, merge.
- Old branches and what each taught: `LESSONS.md`.
- `archive/pre-restructure-2026-12-17` is the repo as it was before; `codespace-snapshot-2026-12-17` is work that was only in the Codespace.
- `TOOLS.md` lists every script. Scripts in `lab/` were not moved, because the workflows depend on their paths. Those workflows trigger on pushes to `edit-lab`.

## Issues

- #7: the mental model was rebuilt and the definitions written; they need Victor's approval. Verification of draft 1 (watching and listening) is not done.
- #5 Find the edits that exist. #6 Find edit combinations. Both for a different agent.
- #2, #3 and #4 are older and still open.

## Tools

- A signed-in Firefox (throwaway Google account) runs on an Uppcoder machine, used for Gemini and YouTube. SSH port 2222; the user name is the first part of the host name, the owner gives it. Details in `WORKFLOW.md`.
- `yt-dlp` was installed there on 2026-12-21 (with `~/tmpclips` for its ffmpeg). No videos are stored there.
- On 2026-12-21 the SSH proxy to that machine answered that the owner had switched it off.
- The agent reaches the machine and Sanity through the token proxy (`REMAREMA6/token-proxy`, on Render's free plan). It sleeps when idle and can answer 502; a redeploy has fixed that before.

## Simple Mailer (separate repo, `REMAREMA6/simple-mailer`)

- Branch `research/soft-limit-sending` holds the goal, the two rules (work with the real-world rules; soft limit, not hard limit), the no-money constraint, a rules log and a Playwright research workflow with its first results.
- Issue #92 listed the information needed. It is closed.
- Not tested yet: the Gmail sender script uses nodemailer without pooling, so it probably logs in again for every email.
