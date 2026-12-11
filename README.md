# Video Editing Rules — Capture Specifications

> **An agent consults this repository to understand the specifications and methodologies for capturing video properties.**

This repository is the reference manual for agents that inspect finished videos. It defines **what video properties can be captured, how to investigate and measure them, how to represent the findings, what evidence to retain, and how to validate the results**.

An agent should consult this repository before capturing a video so that its analysis follows documented, repeatable, evidence-backed methods rather than improvising measurements or turning visual impressions into unsupported claims.

## The separation this repository protects

This repository contains **capture specifications and methodologies for video properties**. It is not a database of findings from individual videos, and it does not prescribe how an AI agent or editor must edit, generate, or otherwise modify a video.

```text
This repository
  └─ specifies WHAT and HOW to capture
       └─ capture agent applies the specifications to a reference video
            └─ separate video-specific capture artifact
                 └─ downstream agent receives the captured properties
                      └─ downstream agent independently decides how, or whether, to use them
```

A video-specific artifact may contain shot boundaries, frame geometry, text intervals, audio measurements, motion observations, evidence references, and supported descriptions or constraints about the reference video's properties. Those values belong to that artifact—not in this repository's normative specification documents.

## Boundary between property capture and downstream editing

The repository's responsibility is to define how an agent identifies, observes, measures, records, and validates properties of a reference video. The resulting capture artifact describes the properties found in that video; it is not an editing recipe.

A downstream AI agent or human editor may use that artifact when working on another video. **How that agent chooses to edit the video, which tools or operations it uses, and how it attempts to achieve the captured properties are entirely its own decisions.** This repository does not prescribe an editing workflow, implementation strategy, sequence of editing operations, or generation method. It also does not guarantee that every captured property can be reproduced in every target video.

This separation applies to every kind of video—animation, live action, documentary, music video, advertisement, and other audiovisual formats. The capture methodology is video-independent; the captured property values are specific to the inspected reference.

## What the capture agent learns here

- Which facets and properties are in scope.
- What each property means and whether it is directly observable.
- Which source material, media streams, frames, intervals, and conditions to inspect.
- Which established standards, methods, algorithms, or tools are relevant.
- How to measure and timestamp the property, including units and coordinate conventions.
- Which raw evidence and provenance to retain.
- How to report uncertainty, ambiguity, missing coverage, and conflicting evidence.
- How to distinguish observation from inference and inferred editing behaviour from a known production operation.
- How to validate a capture and compare a new output against declared constraints.

## Foundational rules

1. **Observe the rendered result first.** A flattened video does not reveal every hidden production operation.
2. **A detector proposes; evidence supports.** Tool output is not ground truth without task-specific validation.
3. **Preserve original measurements.** Derived or normalized values must retain their transformation provenance.
4. **Use a common media timeline.** Preserve stream timestamps and rational time bases; do not silently assume constant frame rate.
5. **Make uncertainty explicit.** Unknown is a valid result. Missing evidence is not evidence of absence.
6. **Keep capture and inference separate.** A measured property is not automatically a reusable rule.
7. **Validate within declared scope.** Never claim whole-video equivalence from a small set of matching measurements.
8. **Keep this repository video-agnostic.** Per-video measurements and findings belong in separate capture artifacts.

## Start here

1. [36-question traceability](specification/OPEN-QUESTIONS-TRACEABILITY.md) — every question mapped to a methodology and its limits.
2. [Constraint derivation](specification/CONSTRAINT-DERIVATION.md) — how evidence becomes scoped, prioritized, conflict-checked constraints.
3. [Semantic event graph](specification/SEMANTIC-EVENT-GRAPH.md) — meaning, order, simultaneous events and cross-modal relations.
4. [Reference transfer](specification/REFERENCE-TRANSFER.md) — how to apply constraints to different footage and aspect ratios.
5. [Cross-content verification](conformance/CROSS-CONTENT-VERIFICATION.md) — tolerances, acceptance and discrepancy diagnosis.
6. [Property registry](specification/PROPERTY-REGISTRY.md) — how new properties are discovered and governed.
7. [Tool capability register](research/TOOL-CAPABILITY-REGISTER.md) — tool/method mapping and known limitations.
8. [Methodology research review](research/METHODOLOGY-REVIEW.md) — authoritative method families and their boundaries.
9. [Data contracts](schemas/CAPTURE-AND-CONSTRAINT-DATA.md) — JSON representation and progressive disclosure.

## Core agent workflow

1. [Agent consultation guide](specification/AGENT-CONSULTATION.md) — what an agent must read and follow before capture.
2. [Capture protocol](specification/CAPTURE-PROTOCOL.md) — the end-to-end method an agent follows.
3. [Shared observation model](specification/OBSERVATION-MODEL.md) — the entities and relationships used to record captures.
4. [Facet catalogue](facets/README.md) — the properties the capture agent can investigate.
5. [Research and standards review](research/STANDARDS-REVIEW.md) — what authoritative sources establish, and what they do not.
6. [References register](research/REFERENCES.md) — traceable source inventory.
7. [Capture artifact checklist](specification/CAPTURE-ARTIFACT-CHECKLIST.md) — a checklist for the separate per-video output.
8. [Conformance and validation](conformance/VALIDATION.md) — how to test whether a capture is complete and defensible.
9. [Test case catalogue](conformance/TEST-CASES.md) — synthetic conditions for regression and failure testing.

## Repository map

- `specification/` — shared capture protocol, concepts, and record requirements.
- `facets/` — facet-specific capture methodologies and measurement contracts.
- `research/` — standards, primary sources, literature, tool documentation, and source assessments.
- `schemas/` — machine-readable representation guidance and schema status.
- `conformance/` — validation, audit, and comparison requirements.
- `examples/` — synthetic, non-normative Markdown and JSON examples that demonstrate the model without storing actual reference-video captures.
- `tools/` — repository integrity checks for schemas, examples, local links, property IDs and question traceability.
- `.github/workflows/` — automated validation on pushes and pull requests.

## Scope and status

The repository defines a **general-purpose v1 capture framework** for observable technical, temporal, semantic, visual, textual, motion, and audio properties of finished audiovisual files. It does not claim that every semantic or creative quality can be fully automated or objectively measured.

Each facet document states its maturity, method class, evidence needs, limitations, and validation requirements. Where no universally accepted method exists, the document labels the approach as a project-defined procedure or research method—not as an international standard.

A specification is considered ready for operational use only when its meaning, method, units, timing, evidence, uncertainty, failure cases, and validation procedure are documented.

## Non-goals

- Reconstructing the original editing timeline, project file, software, plugins, or exact effect stack from a render.
- Prescribing how a downstream agent or editor must edit, generate, or otherwise modify a video to achieve captured properties.
- Treating a single model's semantic interpretation as objective ground truth.
- Requiring one editor, codec, model, language, or implementation stack.
- Claiming that one similarity score can establish equivalence across all video properties.

## Contribution principle

**Specify the capture; do not pre-populate the specification with video-specific findings.** Any new property or method must explain its evidence basis, operational meaning, applicability, known failure modes, and validation strategy before it is promoted to an accepted requirement.
