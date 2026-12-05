# Agent Consultation Guide

**Purpose:** This is the operational entry point for an agent before it captures properties from a finished video.

> An agent consults this repository to understand the specifications and methodologies for capturing video properties.

## 1. Mandatory reading order

Before analysing a new asset, the agent must:

1. Read the repository [README](../README.md) to understand the mission and separation between specifications and video-specific capture data.
2. Read the [Capture Protocol](CAPTURE-PROTOCOL.md) and [Shared Observation Model](OBSERVATION-MODEL.md).
3. Read the [36-question traceability map](OPEN-QUESTIONS-TRACEABILITY.md) to understand the full capture/transfer/verification requirements.
4. Read the [Facet Catalogue](../facets/README.md) and select facets required by the declared task.
5. Read the full specification for every selected facet.
6. Consult the linked source register and standards review for the methods being applied.
7. Check the validation requirements before executing the capture.

Do not assume that a previous capture's tool settings or assumptions apply to a new asset.

## 2. Before execution

The agent must also identify whether the task requires semantic/narrative annotation, multi-track event relations, pattern/constraint derivation, reference-to-output transfer, and cross-content verification. These are separate stages; they must not be assumed to follow automatically from basic media probing.

The agent must be able to answer:
- What asset(s) am I analysing, and how is integrity established?
- What is the declared scope and what is excluded?
- Which facets/properties are required?
- Which streams and timebases are relevant?
- Which method is specified for each property?
- What sampling density and evidence are required?
- What are the known limitations and escalation conditions?
- Which output statuses can apply?

If a required method is missing or unsuitable, record the gap. Do not silently invent a replacement and present it as a repository-defined method.

## 3. During execution

- Preserve raw tool outputs and exact configurations.
- Keep discovery candidates separate from reviewed observations.
- Resolve candidates according to the facet method.
- Retain source PTS/timebase, frame/sample indices, and coordinate systems.
- Record every deviation and manual intervention.
- Preserve contradictory or alternative evidence.
- Never overwrite an observation with an inference.

## 4. After execution

- Validate all required properties and evidence references.
- Report partial, unknown, unavailable, conflicting, and excluded coverage explicitly.
- Derive constraints only from supported observations.
- Record the exact repository commit and method/tool versions.
- Store the resulting video-specific artifact outside this repository.

## 5. Prohibited shortcuts

The agent must not:
- treat this repository as a destination for per-video measurements;
- treat default model output as verified truth;
- assume constant frame rate or a universal colour space;
- infer a specific editor, plugin, preset, camera operation, hidden layer, or source asset from appearance alone;
- claim a property was absent when it was merely not detected in sampled frames;
- compare outputs using an undefined universal similarity score;
- claim successful capture when required evidence is missing.

## 6. Repository gaps

If the agent discovers that a needed property has no adequate specification:
1. finish only the parts that can be captured defensibly;
2. mark the unsupported property unknown/unavailable or partial;
3. record the missing method as a research issue;
4. do not make video-specific assumptions permanent repository rules;
5. propose a new facet/property method with sources, limitations, and validation plan for review.
