# Handoff (updated 2026-12-18)

For starting a new chat. Read this first, then `WORKFLOW.md`, then `README.md`.

## How to work with Victor

- Do exactly what he asks, in the form he asks. Do not add extra content, findings or scope. If you will not do something, say so plainly.
- Keep replies short and in plain words.
- Work directly on GitHub so nothing is stranded.
- The number one rule is in `README.md`: an example is never a definition and never a fallback.
- Follow `WORKFLOW.md` step by step. Do not ask him what materials he has. Tell him what the story needs.
- Never paste secrets (SSH key, service keys, the screen password) into chat or into this repo.

## State of this repo

- Branch `rebuild`: the restructured repo (this branch). Not merged. `main` and `edit-lab` are unchanged.
- Branch `archive/pre-restructure-2026-12-17`: the repo as it was before. Holds the removed capture specifications, plan, validator and a downloaded reference video.
- Branch `codespace-snapshot-2026-12-17`: work that was only in the Codespace and had never been pushed. Two things were left out of it and exist only in the Codespace `video-edit-lab-7vxrp6vq79x6hwwv4` (stopped, kept until 2027-01-16): the folder `lab/browser/noVNC` and the 31 MB file `lab/v8/v8_edit.mp4`.
- Files from that snapshot that were new were also added to `rebuild`. One file, `lab/gemini/out/v9_S2.txt`, differs between the snapshot and `edit-lab`; `rebuild` keeps the `edit-lab` version.
- `TOOLS.md` lists every script, `LESSONS.md` lists every notes file. Scripts were not moved, because the workflows in `.github/workflows/` depend on their paths. Those workflows trigger on pushes to `edit-lab`.

## Issues

- #7 Restructure the repo and refine the mental model. This is the current work.
- #5 Find the edits that exist (picture and sound). For a different agent.
- #6 Find edit combinations (picture and sound). For a different agent.
- #2, #3 and #4 are older issues and are still open.

## Decisions from 2026-12-18 (what the owner said)

- The **story is the video editing rules**. It is the specification, and it must be written in a structured format that holds all facets (edit combinations, sound, picture, materials, clips, moments). The format is not decided yet; decide it with him before writing rules.
- The mental model is the lens for studying any video, reference or finished. Sound is always included.
- Materials matter as much as edits. The story has moments, and our clips must have the same kind of moments.
- The agent never asks what materials he has. It states what the story needs, checks anything he provides and says whether it fits, then either he or the agent finds materials. Gemini is connected to YouTube and can give videos, timestamps and moments; the agent also searches itself and never trusts Gemini alone.
- The finished video is studied again with the same lens (Gemini, own research, screenshots side by side). The check is whether our story matches the reference story.
- Sanity is only storage for a downloaded video. It is not part of the workflow.

## The next video

The next reference video is this YouTube Short: https://youtube.com/shorts/KBDiPNIlnJ4

It is the test case for issue #7. While the repo is being rearranged (the other branches, the final structure, the refined mental model), this video is used to prove each part of the workflow on a real video. Nothing has been done with it yet.

## State of the browser and tools (2026-12-18)

- A signed-in Firefox (throwaway Google account) runs on an Uppcoder machine. Google, Gemini and YouTube were opened signed in. Details and limits are in `WORKFLOW.md`.
- The agent reaches the machine through the token proxy (`REMAREMA6/token-proxy`, on Render's free plan). The proxy sleeps when idle and can answer 502 Bad Gateway. On 2026-12-18 a redeploy of the same commit brought it back. If it answers 502, check the Render logs and redeploy.
- The proxy's SSH service was renamed to `Uppcoder ssh automation` by a migration (PR #51, merged). The owner must generate the skill again from that service and upload it, because generating makes a new key. Until he does, the old skill's key may stop working.
- On the Uppcoder machine the Express app is stopped so the screen page can use port 8000.
- Still to test: the YouTube sign-in check from the browser today, installing yt-dlp, downloading a short test video with the browser's session, and streaming it into Sanity.

## Next

1. Issue #7: finish restructuring the other branches, refine the mental model, extract the methodology from the mental model agent's repo (`agentic-frameworks`). Definitions must be built very well. No judges step.
2. Decide the structured format for the story/rules with the owner.
3. Use the next video (above) to prove the workflow while doing 1 and 2.
4. Issues #5 and #6 are handled elsewhere.

## What Victor said about the last video

- The highlights on the player were good and in sync. The video overall was good, and so was the story.
- Some edit combinations did not fit the story. He cannot say why, and we do not know enough edit combinations or techniques to say. Identifying them is the problem.
- Repeating a combination can be fine. What matters is whether the combination fits the story.
- A good story and good clips can make up for weak edits.
- Picture and sound both count as edits and as edit combinations.

## Simple Mailer (separate repo, `REMAREMA6/simple-mailer`)

- Branch `research/soft-limit-sending` holds the goal, the two rules (work with the real-world rules; soft limit, not hard limit), the no-money constraint, a rules log and a Playwright research workflow with its first results.
- Issue #92 listed the information needed. It is closed.
- Not tested yet: the Gmail sender script uses nodemailer without pooling, so it probably logs in again for every email.
