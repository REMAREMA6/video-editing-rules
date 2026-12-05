# Capture Protocol

**Status:** Proposed v1 core methodology  
**Audience:** An agent that must inspect a finished video and produce an evidence-backed capture artifact.  
**Purpose:** Define how to conduct capture, not how to edit or generate video.

## 1. Operating principle

The capture agent consults this repository to understand the specifications and methodologies for capturing video properties. It must apply the relevant procedures to the actual input media, preserve evidence and provenance, and report what it cannot establish.

The agent must not assume that a visual effect reveals its production cause. Capture the output property first; infer an editing operation only when evidence justifies it.

## 2. Inputs and declared scope

Before analysis, record:

- input asset(s), filenames as supplied, byte size, cryptographic hash, and acquisition/source description;
- whether the target is a single rendered file, a sequence, or a multi-file audiovisual package;
- available video, audio, subtitle, data, and metadata streams;
- intended analysis scope: whole asset, selected intervals, selected facets, or specific questions;
- whether original/source footage, project files, edit decision lists, sidecar captions, or human annotations are also available;
- expected downstream use, if declared (description, comparison, constraint extraction, or audit);
- excluded facets and reasons;
- any access, privacy, rights, or retention constraints.

Do not assume the downstream generation agent's needs. Capture only the declared scope plus required baseline metadata.

## 3. Workflow

### Step 1 — Establish asset identity and integrity
1. Hash each input file before analysis.
2. Record file size, container, acquisition date/time if known, and source provenance.
3. Preserve the original input; do not overwrite or transcode it in place.
4. If a proxy or normalized derivative is needed, record its hash and the exact transformation chain back to the original.

### Step 2 — Probe container and streams
1. Enumerate streams and identify codec, profile/level where available, dimensions, pixel format, sample rate, channel layout, frame-rate fields, time base, duration, start time, language, and attached metadata.
2. Preserve raw probe output and tool version.
3. Record missing, contradictory, or container-derived values separately.
4. Do not treat container metadata as proof that the decoded signal visually conforms to the metadata.

### Step 3 — Establish timeline and coordinate conventions
1. Preserve native stream PTS and time base as rational values.
2. Record frame index and presentation timestamp for video observations.
3. Record audio sample index and sample rate for audio-local observations.
4. Define the mapping between audio and video timelines and document offsets/discontinuities.
5. Record coded dimensions, display dimensions, sample aspect ratio, display aspect ratio, rotation/orientation, and crop metadata when available.
6. Never replace source timestamps with assumed frame-number arithmetic without recording the derivation and uncertainty.

### Step 4 — Select facets and scenarios
For each requested facet:
1. Read its facet specification.
2. Determine required inputs and whether they exist.
3. Define the temporal and spatial coverage.
4. Select methods appropriate to the media properties and task.
5. Define sampling density and any escalation to frame-by-frame/native-rate review.
6. Declare expected evidence and review criteria before executing the method.

If a facet method is not suitable for the media conditions, do not silently substitute another method. Record the deviation and its impact.

### Step 5 — Run discovery analysis
Use coarse or inexpensive analysis only to locate candidate events and establish an overview. Discovery output is provisional. Preserve the detector score and configuration.

Examples:
- scene-change detector output proposes boundaries;
- OCR proposes text regions and strings;
- optical flow proposes motion vectors;
- audio classifiers propose speech/music/effect intervals.

### Step 6 — Resolve candidates
For every candidate that affects a required property:
1. inspect the relevant native frames, samples, or surrounding context;
2. use a second method or human review where required by the facet;
3. classify as confirmed, rejected, uncertain, or unresolved;
4. preserve evidence supporting the decision;
5. document the reason for any correction to automated output.

Do not use a low-rate contact sheet as the sole evidence for a short transition, transient event, or frame-accurate boundary.

### Step 7 — Record observations
Each observation must:
- identify the asset and stream;
- identify the facet and property;
- identify the exact interval, frame/sample, region, or track;
- preserve raw value, unit, and representation;
- identify method, tool/model/version, parameters, and conditions;
- link retained evidence;
- include status, uncertainty, and limitations;
- distinguish measured facts from derived values and interpretation.

### Step 8 — Build semantic and temporal relationships

When requested, construct the layered semantic event graph: entities, utterances, visual/audio events, segments, temporal relations, cross-modal links and qualified narrative interpretations. Preserve concurrent events and distinguish presentation order from narrative order. Use the relevant ontology/codebook and annotation review procedure.

### Step 9 — Derive candidate rules/constraints
A rule is a proposition about a repeatable property or relationship, not a raw measurement. Record:
- the observations supporting it;
- contrary or exceptional observations;
- scope and applicability conditions;
- derivation method;
- parameter ranges and tolerances;
- confidence/evidence assessment;
- unresolved ambiguity.

One observation can support a local fact. It does not, by itself, establish a general editing rule unless the rule is explicitly scoped to that one observed instance.

### Step 10 — Validate capture coverage
Compare the executed work with the declared scope and facet inventory. Mark each property captured, partial, not observed, unknown, unavailable, conflicting, inferred, not applicable, or excluded. Missing results must never be silently counted as successful capture.

### Step 11 — Publish a separate capture artifact
The capture artifact must be stored outside this specification repository. It must include:
- specification version/commit;
- asset and stream identities;
- scenario definitions and executions;
- observations and evidence references;
- derived rules/constraints;
- coverage and validation report;
- unresolved questions and limitations.

## 4. Sampling policy

For semantic annotation, define unitization and sampling before coding. For music/speech, use continuous analysis or justified overlapping windows where transient or boundary events matter. For continuous visual changes, retain trajectories or sufficient temporal samples to estimate the change, not only endpoints. For cross-content matching, retain correspondence anchors and unmatched intervals.

Sampling is chosen by property, not by convenience.

| Task | Minimum strategy | Escalation |
|---|---|---|
| Stream metadata | Full stream/container probe | Decode and inspect if metadata is inconsistent |
| Shot boundary discovery | Consecutive-frame or dense frame metric | Native-frame review around candidates |
| Short transition | Dense sequence through entire candidate interval | Native-rate frame review |
| Motion | Consecutive frames at declared interval | Higher temporal density if fast motion or ambiguity |
| Text/overlay | Temporal sampling plus tracking | Frame-level review at appearance/disappearance and animation changes |
| Colour | Multiple representative frames per shot under known signal interpretation | Dense sampling for animated grading or rapid lighting changes |
| Loudness/true peak | Full programme signal per selected channel configuration | Segment/window measurements for local dynamics |
| Audio events | Continuous signal analysis or justified overlapping windows | Inspect event boundaries at sample/time resolution |
| A/V sync | Shared timeline and event-level measurements | Dedicated fingerprint/correlation analysis if needed |

A discovery pass may downsample. Final event timestamps and measurements must be re-evaluated at a resolution appropriate to the declared tolerance.

## 5. Method selection hierarchy

Prefer, in order:
1. applicable normative standard or formal recommendation for the exact property;
2. authoritative professional engineering guidance;
3. validated peer-reviewed method with a defined task and test conditions;
4. established implementation documentation with explicit algorithm details;
5. project-defined method, clearly labelled and validated on representative test material;
6. human annotation with reviewer identity, protocol, and disagreement handling.

A source's authority does not make it applicable to a different task. State when a method is adapted.

## 6. Human review

Human review is required when:
- automated systems disagree materially;
- a semantic label is ambiguous;
- the property is not directly measurable;
- a decision changes the inferred rule;
- evidence quality is insufficient for the declared tolerance;
- the facet specification explicitly requires review.

Record reviewer role/identifier according to privacy policy, review protocol, decision, timestamp, and disagreement resolution. Do not silently overwrite model output.

## 7. Output discipline

The capture agent must be able to say:
- measured and supported;
- inferred with stated evidence;
- partially captured;
- not observed in the inspected coverage;
- unknown from the available render;
- unavailable because required input or method is absent;
- conflicting because sources disagree.

The agent must not fabricate exact settings, hidden layers, camera operations, source footage properties, or creative intent.
