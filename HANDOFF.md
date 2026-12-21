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

- Branch `rebuild`: the restructured repo and all current work. Not merged into `main`. `main` and `edit-lab` are unchanged.
- Branch `archive/pre-restructure-2026-12-17`: the repo as it was before. Holds the removed capture specifications, plan, validator and a downloaded reference video.
- Branch `codespace-snapshot-2026-12-17`: work that was only in the Codespace and had never been pushed. Two things were left out of it and exist only in the Codespace `video-edit-lab-7vxrp6vq79x6hwwv4` (stopped, kept until 2027-01-16): the folder `lab/browser/noVNC` and the 31 MB file `lab/v8/v8_edit.mp4`.
- One file, `lab/gemini/out/v9_S2.txt`, differs between that snapshot and `edit-lab`; `rebuild` keeps the `edit-lab` version.
- `TOOLS.md` lists every script, `LESSONS.md` lists every notes file. Scripts were not moved, because the workflows in `.github/workflows/` depend on their paths. Those workflows trigger on pushes to `edit-lab`.

## Issues

- #7 Restructure the repo and refine the mental model. Still open.
- #5 Find the edits that exist (picture and sound). For a different agent.
- #6 Find edit combinations (picture and sound). For a different agent.
- #2, #3 and #4 are older issues and are still open.

## Still open from before

- Finish restructuring the other branches, refine the mental model, extract the methodology from the mental model agent's repo (`agentic-frameworks`). Definitions must be built very well. No judges step.

## What Victor said about an earlier video

- The highlights on the player were good and in sync. The video overall was good, and so was the story.
- Some edit combinations did not fit the story. He cannot say why, and we do not know enough edit combinations or techniques to say. Identifying them is the problem.
- Repeating a combination can be fine. What matters is whether the combination fits the story.
- A good story and good clips can make up for weak edits.
- Picture and sound both count as edits and as edit combinations.

## Tools

- A signed-in Firefox (throwaway Google account) runs on an Uppcoder machine, used for Gemini and YouTube. SSH port 2222; the user name is the first part of the host name, the owner gives it. Details in `WORKFLOW.md`.
- `yt-dlp` was installed there on 2026-12-21 (with `~/tmpclips` for its ffmpeg). No videos are stored there.
- The agent reaches the machine and Sanity through the token proxy (`REMAREMA6/token-proxy`, on Render's free plan). It sleeps when idle and can answer 502; a redeploy has fixed that before.

## Simple Mailer (separate repo, `REMAREMA6/simple-mailer`)

- Branch `research/soft-limit-sending` holds the goal, the two rules (work with the real-world rules; soft limit, not hard limit), the no-money constraint, a rules log and a Playwright research workflow with its first results.
- Issue #92 listed the information needed. It is closed.
- Not tested yet: the Gmail sender script uses nodemailer without pooling, so it probably logs in again for every email.
