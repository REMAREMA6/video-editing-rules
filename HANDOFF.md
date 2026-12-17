# Handoff (2026-12-17)

For starting a new chat. Read this first, then `README.md`.

## How to work with Victor

- Do exactly what he asks, in the form he asks. Do not add extra content, findings or scope. If you will not do something, say so plainly.
- Keep replies short and in plain words.
- Work directly on GitHub so nothing is stranded.
- The number one rule is in `README.md`: an example is never a definition and never a fallback.

## State of this repo

- Branch `rebuild`: the restructured repo (this branch). Not merged. `main` and `edit-lab` are unchanged.
- Branch `archive/pre-restructure-2026-12-17`: the repo as it was before. Holds the removed capture specifications, plan, validator and a downloaded reference video.
- Branch `codespace-snapshot-2026-12-17`: work that was only in the Codespace and had never been pushed. Two things were left out of it and exist only in the Codespace `video-edit-lab-7vxrp6vq79x6hwwv4` (stopped, kept until 2027-01-16): the folder `lab/browser/noVNC` and the 31 MB file `lab/v8/v8_edit.mp4`.
- Files from that snapshot that were new were also added to `rebuild`. One file, `lab/gemini/out/v9_S2.txt`, differs between the snapshot and `edit-lab`; `rebuild` keeps the `edit-lab` version.
- `TOOLS.md` lists every script, `LESSONS.md` lists every notes file. Scripts were not moved, because the workflows in `.github/workflows/` depend on their paths. Those workflows trigger on pushes to `edit-lab`.

## Issues

- #7 Restructure the repo and refine the mental model. This is the next work.
- #5 Find the edits that exist (picture and sound). For a different agent.
- #6 Find edit combinations (picture and sound). For a different agent.
- #2, #3 and #4 are older issues and are still open.

## What Victor said about the last video

- The highlights on the player were good and in sync. The video overall was good, and so was the story.
- Some edit combinations did not fit the story. He cannot say why, and we do not know enough edit combinations or techniques to say. Identifying them is the problem.
- He decided not to add a rule against repeating a combination. Repeating can be fine. What matters is whether the combination fits the story.
- A good story and good clips can make up for weak edits.
- Picture and sound both count as edits and as edit combinations.

## Next

1. Issue #7: finish restructuring the other branches, refine the mental model, and extract the methodology from the mental model agent's repo (`agentic-frameworks`). Definitions must be built very well. No judges step.
2. Issues #5 and #6 are handled elsewhere.

## Simple Mailer (separate repo, `REMAREMA6/simple-mailer`)

- Branch `research/soft-limit-sending` holds the goal, the two rules (work with the real-world rules; soft limit, not hard limit), the no-money constraint, a rules log and a Playwright research workflow with its first results.
- Issue #92 listed the information needed. It is closed.
- Not tested yet: the Gmail sender script uses nodemailer without pooling, so it probably logs in again for every email.
