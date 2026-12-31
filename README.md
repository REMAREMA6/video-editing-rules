# Video Editing Rules

A repo for a video agent. The agent watches a video, understands the story it tells, and then tells the same story with different clips.

## Outcome

Get the editing rules of a reference video and apply them to our own video, so that an audience that watches the reference video and then ours gets the same feeling.

Every video must also meet the [minimum standard for picture and sound](docs/standard.md).

## Number one rule

**An example is never a definition, and never a fallback.**

When an example is given while explaining something, it is only there to convey the idea. It is not the thing itself. If the person already knew exactly what the thing was, they would not need the example.

So the definition is the definition. Never write a definition that is really just the example. Never fall back to the example when the definition is hard to find.

## Describe intent, not action

When describing anything about a video to Victor, never describe the action. Describe the intent: what it is there to do and what the viewer should feel. Say it in short, plain words.

## The video and the story

The video is the video. The story is the story. The video tells the story. Watch the video and the story comes out of it.

Two different videos can tell the same story, the same way, with the same feeling. We replicate the story, not the video.

## What is in this repo

- `WORKFLOW.md` - the steps from a reference video to our finished video. `HANDOFF.md` - where things stand.
- `mental-model/` - how to think from a video to its story, and the definitions. Start at `mental-model/README.md`.
- `rules/`, `context/`, `materials/`, `edit/` - for each video: its story rules, the context found, the clips and cut points, and the build script.
- `docs/` - the process as a diagram and in plain words.
- `research/` - notes on other people's tools.
- `lab/` - the working tools and results from the experiments. The GitHub Actions workflows run scripts at these paths, so the paths are kept as they are.
- `TOOLS.md` - one line for every script.
- `LESSONS.md` - one line for every notes file and old branch.
- `tools/check_model.py` - checks that everything in the mental model points to a source.
- Branch `archive/pre-restructure-2026-12-17` - the repo exactly as it was before this restructure. It holds the capture specifications that were removed (facets, specification, schemas, conformance, examples, research), the plan, the validator, and a downloaded reference video.
- Branch `codespace-snapshot-2026-12-17` - work that was only in the Codespace and had never been pushed.

## Open work

See the open issues.
