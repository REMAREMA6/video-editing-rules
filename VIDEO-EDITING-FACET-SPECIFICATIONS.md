# Video Editing Facet Specifications — Legacy Draft

**Status:** Superseded as the primary entry point; retained for project history.  
**Current authoritative navigation:** [Facet catalogue](facets/README.md), [Capture protocol](specification/CAPTURE-PROTOCOL.md), and [Shared observation model](specification/OBSERVATION-MODEL.md).

## Why this document changed

The repository's purpose is to provide specifications and methodologies that a capture agent consults to understand **how to capture video properties**. It is not a place to store video-specific observations, and it is not a guide to generating or editing a video.

The earlier draft mixed candidate facets, a capture model, early method notes, and replication concepts in one document. Its useful principles have been retained and separated into dedicated documents. Where this legacy draft conflicts with the current specification directory, the newer dedicated documents take precedence.

## Preserved foundational principles

- Analyse the rendered audiovisual result as the primary evidence.
- Do not infer a hidden production operation from appearance alone.
- Distinguish observation, inference, declared instructions, and unknowns.
- Preserve source PTS, rational time bases, frame/sample indices, and coordinate conventions.
- Treat automated detector output as candidate evidence requiring task-appropriate validation.
- Record method, tool/model/version, parameters, sampling, provenance, limitations, and uncertainty.
- Keep each capture artifact separate from this specification repository.
- Compare outputs only within declared scope and compatible measurement conditions.

## Current facet specifications

See [facets/README.md](facets/README.md) for the working catalogue and the dedicated facet methodology documents. The catalogue and methods are versioned working specifications; they are not claims that all video properties can be objectively recovered from a render.

## Historical note

This file is retained to avoid losing the initial research draft and to make the migration explicit. It should not be used as the operational capture manual.
