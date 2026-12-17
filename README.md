# Video Editing Rules

A repo for a video agent. The agent watches a video, understands the story it tells, and then tells the same story with different clips.

## Number one rule

**An example is never a definition, and never a fallback.**

When an example is given while explaining something, it is only there to convey the idea. It is not the thing itself. If the person already knew exactly what the thing was, they would not need the example.

So the definition is the definition. Never write a definition that is really just the example. Never fall back to the example when the definition is hard to find.

## The video and the story

The video is the video. The story is the story. The video tells the story. Watch the video and the story comes out of it.

Two different videos can tell the same story, the same way, with the same feeling. We replicate the story, not the video.

## What is in this repo

- `mental-model/` - how the agent thinks about editing: priorities, tradeoffs, technique choice, validation. Start at `mental-model/index.md`.
- `lab/` - the working tools and results from the experiments. The GitHub Actions workflows run scripts at these paths, so the paths are kept as they are.
- `TOOLS.md` - one line for every script.
- `LESSONS.md` - one line for every notes file.
- Branch `archive/pre-restructure-2026-12-17` - the repo exactly as it was before this restructure. It holds the capture specifications that were removed (facets, specification, schemas, conformance, examples, research), the plan, the validator, and a downloaded reference video.
- Branch `codespace-snapshot-2026-12-17` - work that was only in the Codespace and had never been pushed.

## Open work

See the open issues.
