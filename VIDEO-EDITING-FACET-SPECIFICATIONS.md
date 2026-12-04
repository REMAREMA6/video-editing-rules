# Video Editing Facet Specifications

**Status:** Research draft — initial project foundation  
**Repository:** REMAREMA6/video-editing-rules

> This document establishes the observable facets, measurable properties, evidence requirements, and capture principles for extracting video-editing rules from finished reference videos and applying those rules to independent source footage. It is a research baseline, not a frozen schema or a claim that every facet can be inferred from a rendered video.

## 1. Project mission

Video Editing Rules aims to describe selected, observable editing properties of a rendered reference video in a technology-independent, machine-readable form, then use those descriptions to guide an independent edit of another video.

The project does not attempt to recover the original editing project, timeline, source code, editor, plugins, effect stack, or exact creative process. It captures the rendered result and the editing behaviour that can be established from that result.

Workflow:

1. Declare the reference video, available source footage, target replication scope, and constraints.
2. Define inspection scenarios and required properties for each selected facet.
3. Execute controlled media analysis and retain raw evidence.
4. Record timestamped, typed observations with units, methods, provenance, and uncertainty.
5. Infer candidate editing rules from one or more observations.
6. Apply selected rules to independent footage using a suitable editing implementation.
7. Capture the resulting video using equivalent methods.
8. Compare the reference and replica for the declared facets and report agreement, divergence, and unresolved coverage.

**Primary principle:** Every extracted editing rule must be supported by observable evidence and a reproducible measurement method. An agent must not turn vague impressions into rules or present an inferred editing operation as a directly observed fact.

## 2. Scope and foundational limits

### 2.1 Rendered output is the primary target

The system analyses decoded audiovisual output, not the editing application's internal project representation. Original footage and other production assets may be used as additional evidence when supplied, but are not assumed to exist.

### 2.2 Observable result is not necessarily recoverable operation

A rendered result may have multiple possible causes. A warm image may result from lighting, camera settings, a LUT, grading, or a combination. A zoom-like change may be camera movement, reframing, or a post-production scale animation.

Records must distinguish:

- **Observed property:** Directly measured or detected in the rendered output.
- **Inferred editing rule:** A proposed explanation or repeatable relationship supported by observations.
- **Replication instruction:** An operation chosen to produce a comparable result on new footage.
- **Unknown origin:** A property whose production cause cannot be established from available evidence.

Do not claim an exact editing operation or parameter when only the final appearance is known.

### 2.3 Bounded claims

A capture is complete only relative to an explicitly declared replication scope and property inventory. Matching a handful of measurements does not establish that the whole edit has been replicated. Report observed agreement separately from scope completeness.

### 2.4 Facets are observation perspectives

Facets are not necessarily separate editing operations or mutually exclusive categories. One event may create linked observations in multiple facets. A cut aligned to a music beat is simultaneously temporal structure, audio synchronisation, and pacing evidence.

## 3. Candidate facet catalogue

The following facets form the initial working catalogue. Their boundaries and property inventories remain open to research and empirical validation.

| Facet | Primary concern | Candidate measurable properties |
|---|---|---|
| Temporal structure | Arrangement of shots and segments over time | Shot boundaries, start/end PTS, duration, gaps, ordering, segment count |
| Cuts and transitions | Change from one shot/segment to another | Hard-cut candidates, fade/dissolve intervals, transition duration, transition curve where measurable |
| Pacing and rhythm | Temporal pattern and perceived rate of change | Shot-duration distribution, cuts/minute, duration variance, repeated patterns, cut-to-beat offsets |
| Composition and framing | Spatial arrangement of visible content | Subject bounding boxes, centroid, scale, frame occupancy, safe-area relationships, crop and aspect ratio |
| Motion | Movement within the image | Optical-flow magnitude/direction, global camera-motion estimate, subject motion, motion change over time |
| Text and graphic overlays | Visible titles, captions, labels, and graphic elements | OCR text, bounding boxes, position, scale, visibility intervals, opacity/appearance, line count |
| Colour and image treatment | Measurable visual appearance | Luminance, contrast, saturation, colour distributions, white-balance indicators, shot-to-shot consistency |
| Audio design | Soundtrack and sound-level characteristics | Integrated/short-term loudness, true peak, silence, onset times, spectral descriptors, speech/music/effect intervals |
| Audio-visual synchronisation | Timing relationships between image and sound | Cut-to-beat offsets, event alignment, onset differences, sync offsets and tolerances |
| Speed and temporal effects | Apparent temporal transformation | Frame-to-frame motion progression, repeated/held frames, freeze intervals, slow/fast motion evidence where inferable |
| Layering and compositing | Multiple visible image/graphic elements | Overlay intervals, alpha/opacity estimates, masks/regions where detectable, picture-in-picture geometry |
| Effects appearance | Visible effect outcomes | Blur, distortion, glow, vignette, sharpening, fade curves and other observable output characteristics |

**Boundary note:** Temporal structure, transition behaviour, and pacing are distinct. A shot boundary is not itself proof of a particular transition operation. A fast sequence of cuts is measurable pacing evidence, not a complete explanation of creative intent.

## 4. Capture and measurement requirements

Each facet specification must define:

1. What is observable in the rendered output.
2. The exact property being measured.
3. Measurement units and coordinate/time conventions.
4. The capture method and algorithm/tool version.
5. Sampling requirements, including when frame-by-frame or continuous analysis is required.
6. Relevant conditions and inputs.
7. Raw evidence to retain.
8. Normalisation rules, without destroying original values.
9. Known false positives, blind spots, and ambiguity.
10. Confidence/evidence quality requirements.
11. A replication interpretation, if justified.
12. A verification method and tolerance.

### 4.1 Time representation

Do not use approximate decimal seconds as the only time representation.

Where available, preserve:

- Frame index.
- Presentation timestamp (PTS).
- Stream time base as a rational numerator/denominator.
- Declared/average frame rate as a rational value.
- Whether timestamps are variable-frame-rate or constant-frame-rate.
- Derived time in seconds for convenience.
- Audio sample index/rate for audio-local events.
- Clock/source and timestamp uncertainty where relevant.

PTS and time base are necessary because frame number multiplied by an assumed frame duration is not always reliable, especially with variable-frame-rate media. Never silently rewrite source timestamps into a different timebase. Any conversion must preserve the source value and identify the conversion.

### 4.2 Sampling is facet-specific

A single fixed-interval screenshot strategy is insufficient.

- Shot-boundary candidates require analysis of consecutive or sufficiently dense frames.
- Transition classification requires denser inspection around candidate boundaries.
- Motion requires frame sequences and a stated sampling rate.
- Text/graphics require temporal tracking across appearance, animation, and disappearance.
- Colour measurements require representative frames and a stated within-shot sampling strategy.
- Audio requires continuous signal analysis or explicitly justified windows.
- Synchronisation requires a common time basis and event-level timestamps.

A reduced sampling rate may be used for discovery, but any missed-event risk must be documented. Critical event timing should be re-analysed at native or appropriately dense temporal resolution.

### 4.3 Coordinate and image representation

For spatial measurements, preserve source pixel dimensions and define coordinate origin, axis direction, and units. Normalised coordinates may be added for comparison across resolutions, but raw pixel geometry must remain available. Record crop, rotation, sample aspect ratio, display aspect ratio, pixel format, colour primaries, transfer characteristics, and matrix coefficients when available.

### 4.4 Audio measurement

Audio measurements must identify channel layout, sample rate, analysis window, weighting/algorithm, units, and aggregation method. LUFS and dBTP are not interchangeable. Loudness targets are context-dependent; do not impose broadcast targets on every reference. Measure the actual reference and declare any target-specific policy separately.

### 4.5 Evidence and raw/normalised values

Preserve raw measurements and derived/normalised measurements separately. Every transformation must identify the source value, method/version, parameters, units, precision/rounding, and any discarded information. Retain evidence such as extracted frames, contact sheets, waveforms, spectrograms, OCR boxes, detector scores, and machine-readable tool output as appropriate.

## 5. Common observation model

Adopt the proven separation used in the Software Rules project: scenario definitions, actual executions, observations, evidence artifacts, and rules are separate entities.

### 5.1 Capture

A bounded analysis package identifying the reference asset, target scope, source/replica assets when available, environment, toolchain, included facets, coverage, and limitations.

### 5.2 Scenario definition

A reusable inspection plan with a stable ID, purpose, selected facets, properties/questions, required inputs, conditions, expected evidence, and stopping criteria. A scenario definition does not prove that analysis ran.

### 5.3 Scenario execution

One actual analysis attempt. Record input asset identities/hashes, actual conditions, tool and version, configuration, start/end times, status, deviations, and produced observations/evidence. Repeated executions may be needed to assess deterministic or stochastic tools.

### 5.4 Observation

An atomic or appropriately bounded finding tied to a scenario execution and media interval. It records:

- Observation ID.
- Facet and property ID.
- Subject/segment/track/region, where applicable.
- Source asset and stream identity.
- Start/end frame, PTS, timebase, and derived seconds as applicable.
- Capture method class and concrete method/version.
- Conditions and parameters.
- Typed raw measurement and unit.
- Optional normalized value and transformation provenance.
- Evidence references.
- Status, limitations, and uncertainty.

### 5.5 Rule

A scoped proposition inferred from one or more observations. It records rule ID, facet, property, proposition, applicability conditions, scope, parameters/ranges/tolerances, supporting and contradicting observations, inference method, confidence/evidence assessment, status, and known limitations.

A measurement is not automatically a rule. One observed shot lasting 1.2 seconds is an observation. A repeated, evidenced pattern of shot durations under a defined condition may support a pacing rule.

### 5.6 Evidence artifact

A retained original or derived artifact supporting an observation or inference. Record media type, origin, asset hash, capture time, tool/version, integrity digest, redactions, retention, and access metadata as appropriate.

### 5.7 Replication instruction

A separate actionable description of how the rule should be applied to new footage. It must state required inputs, operation, parameters, constraints, fallback behaviour, and the observable result expected. Do not confuse this instruction with proof of what happened in the reference edit.

## 6. Evidence classes and uncertainty

Keep these classes distinct:

- **Direct output observation:** Measured from decoded reference audio/video.
- **Paired before/after observation:** Supported by both original footage and edited output, with source-to-output correspondence established.
- **Inferred rule:** A hypothesis supported by multiple observations or a documented analysis.
- **Declared instruction/contract:** A supplied brief, edit decision list, project file, or human instruction. It describes intent or production data, not necessarily the rendered result.
- **Unknown/unavailable:** The cause or property cannot be established from available evidence.

A project file or edit decision list may be valuable additional evidence, but it must not silently replace the rendered output as the primary object of analysis. Preserve contradictions between declared instructions and the rendered result.

Do not rely on one generic confidence score as a substitute for evidence quality. Assess directness, sampling/completeness, method reliability, temporal correspondence, reproducibility, and integrity separately. A facet may define a justified score later.

## 7. Initial authoritative technical foundations

No single standard defines the complete task of extracting editing rules from a finished video. The project should compose established standards, signal-processing methods, and media-analysis tools, then define its own cross-facet capture, provenance, uncertainty, and comparison model.

### 7.1 MPEG-7 — ISO/IEC 15938

MPEG-7 is a suite for multimedia content description and includes visual descriptors, audio descriptors, multimedia description schemes, reference software, and conformance material. It is relevant prior art for describing media characteristics in a structured way. It is not a complete video-editing-rule extraction or replication format.

Reference: [MPEG standards — MPEG-7 / ISO/IEC 15938](https://www.mpeg.org/standards/MPEG-7/).

### 7.2 FFmpeg

FFmpeg provides practical media inspection and filtering infrastructure. Its filter documentation includes scene-change detection (scdet) and black-interval detection (blackdetect), among many other filters. These are measurements/detectors with limitations, not ground truth labels for every editorial cut or transition.

Reference: [FFmpeg Filters Documentation](https://www.ffmpeg.org/ffmpeg-filters.html).

### 7.3 PySceneDetect

PySceneDetect documents several scene detectors. Its content detector compares adjacent frames using HSV content changes; its adaptive detector compares frame scores against a local rolling average to reduce false detections during fast camera movement. Thresholds are tunable and must be validated against the target footage. A detector output is a candidate boundary, not an unquestionable editorial fact.

References:
- [PySceneDetect detector API](https://www.scenedetect.com/docs/latest/api/detectors.html)
- [PySceneDetect CLI and threshold guidance](https://www.scenedetect.com/cli/)

### 7.4 ITU-R BS.1770

ITU-R BS.1770 specifies algorithms to measure programme loudness and true-peak audio level. It is a strong basis for reproducible loudness/peak measurements. It does not define the creative mixing rule for every video genre or platform.

Reference: [ITU-R BS.1770-5 (2023)](https://www.itu.int/rec/R-REC-BS.1770-5-202311-I).

### 7.5 W3C WebVTT

WebVTT defines time-aligned cues, including start/end timestamps, text, positioning, and regions. It is useful prior art for representing timed caption/text content, but it is not a complete representation for animated titles, arbitrary graphic overlays, or all text styling.

Reference: [W3C WebVTT specification](https://www.w3.org/TR/webvtt1/).

### 7.6 Standards review requirement

For every additional facet, research primary standards and authoritative technical literature before finalising its measurement contract. Record publication/status, scope, relevant clauses or concepts, what the source does not solve, and how the project will reuse, map to, or differ from it. Do not cite a library's existence as proof that its output is accurate for all footage.

## 8. Candidate facet-specific capture notes

These are starting requirements, not exhaustive final specifications.

### Temporal structure
- Detect candidate shot boundaries using frame-level metrics.
- Store each segment's start/end PTS and duration, with explicit boundary convention.
- Preserve detector scores and method parameters.
- Validate candidate boundaries against frames/contact sheets and classify false positives/uncertain cases.
- Derive duration distributions, median, quantiles, and cuts/minute only from a declared interval and boundary policy.

### Cuts and transitions
- Distinguish hard-cut candidates from gradual visual changes.
- Analyse frames densely around each boundary.
- For fades/dissolves, record interval, duration, luminance/visual change trajectory, and classification confidence.
- Do not infer a named editor transition preset from appearance alone.

### Pacing and rhythm
- Derive pacing from the ordered shot-duration series and relevant event series.
- Record window size and aggregation method for cuts/minute or other rates.
- Detect beat/cut relationships only when beat/onset evidence is available.
- Avoid treating a single average as a complete rhythm description; preserve the distribution and sequence.

### Composition and framing
- Detect relevant subjects/regions and track them over time.
- Record bounding boxes, centroids, scale, occupancy, coordinate system, and detector identity.
- Distinguish detected subject location from inferred editorial crop/reframe.
- Include per-shot variation and tracking uncertainty.

### Motion
- Separate global camera motion from local object motion where the method permits.
- Record algorithm, frame interval, vector units, coordinate system, smoothing, and confidence.
- Avoid naming camera moves such as pan/tilt/zoom unless the evidence supports that interpretation.

### Text and graphic overlays
- Combine OCR/text recognition with region detection and temporal tracking.
- Record text content separately from visual styling.
- Measure normalized and pixel bounding boxes, first/last visible time, line count, alignment, and observed animation trajectory.
- Distinguish captions burned into the image from external subtitle tracks when stream evidence permits.

### Colour and image treatment
- Measure per-frame/per-shot luminance and colour descriptors under known colour-space metadata.
- Preserve colour primaries, transfer function, matrix, bit depth, and range when available.
- Report output appearance, not assumed grading controls.
- Compare within-shot consistency and between-shot differences using declared metrics.

### Audio design
- Analyse the full audio stream and retain source sample rate/channel layout.
- Measure loudness and true peak using a declared standard/method.
- Detect candidate speech/music/effect intervals and onsets, recording classifier/model/version and uncertainty.
- Record silence/noise floor and dynamic changes using explicit window definitions.

### Audio-visual synchronisation
- Define event types and the time reference for both modalities.
- Measure cut-to-beat/event offsets in milliseconds or samples/frames as appropriate.
- Record tolerance and sign convention (audio before/after visual event).
- Do not claim intentional synchronisation from one coincidental alignment.

### Speed and temporal effects
- Identify observable evidence such as repeated frames, freeze intervals, or motion-rate discontinuities.
- When original footage is available, compare source and output timelines to estimate speed transformation.
- Without paired footage, mark the transformation origin as unknown unless independently established.

### Layering and compositing
- Detect persistent/animated regions and occlusion relationships where possible.
- Record visible intervals, geometry, opacity estimates, and compositing evidence.
- Do not claim access to hidden layers or masks from a flattened render.

## 9. Replication and verification model

Replication is facet-specific. There is no single similarity metric for all facets.

- Temporal structure: align segment boundaries and compare timestamps/durations under a declared tolerance.
- Transitions: compare type, interval, and temporal appearance trajectory.
- Pacing: compare ordered duration distributions and declared rhythm relationships.
- Composition: compare tracked geometry and subject/frame relationships.
- Motion: compare time-series motion descriptors.
- Text/graphics: compare content, geometry, timing, and appearance trajectory.
- Colour: compare declared colour descriptors in compatible colour spaces.
- Audio: compare loudness, peaks, event timing, and selected signal descriptors.
- Synchronisation: compare event offsets under a declared tolerance.

Before comparison, align target scope, source/replica media conditions, facet/property definitions, timebases, coordinate spaces, normalisation versions, and evidence coverage. If alignment is insufficient, report unknown or not comparable rather than pass.

Report separately:
1. **Observed agreement:** How well the measured properties match.
2. **Replication-scope completeness:** Whether all required properties for the declared scope were captured and verified.
3. **Uncertainty and limitations:** Unresolved causes, sampling gaps, and method limitations.

## 10. Required status vocabulary

At minimum, property inventory items should distinguish:

- captured — supported by adequate evidence for the declared property;
- partial — some evidence exists, but coverage is incomplete;
- not observed;
- unknown;
- unavailable;
- conflicting;
- inferred — supported by inference, not direct observation;
- not applicable;
- excluded — explicitly outside declared scope.

Missing evidence is not evidence of absence. Unknown, unavailable, or inferred properties must not silently pass as captured.

## 11. Proposed initial repository research deliverables

Before implementation is treated as ready, create and review:

- research/STANDARDS-REVIEW.md — primary standards, research, tools, status, relevance, limitations, and project treatment.
- specification/OBSERVATION-MODEL.md — shared capture/scenario/execution/observation/evidence/rule model.
- specification/CORE.md — common record envelope and comparison boundary.
- facets/README.md — accepted working facet catalogue and boundaries.
- One specification per facet with properties, methods, units, sampling, evidence, uncertainty, limitations, and verification.
- schemas/ — machine-readable schema only after conceptual models are reviewed.
- examples/ — measured reference captures with retained evidence and explicit limitations.
- conformance/ — validation, comparison, and mutation tests.

## 12. Research questions that remain open

1. Which facet taxonomy best separates observable properties without creating redundant categories?
2. Which measurements are robust across codecs, resolutions, frame rates, and colour spaces?
3. How should the capture model represent variable-frame-rate video and multi-stream timing?
4. Which motion/composition descriptors are sufficiently reproducible for cross-footage comparison?
5. How can the system distinguish an editing transformation from a property already present in source footage?
6. What is the minimum evidence needed to promote a candidate observation into a reusable rule?
7. Which properties require human review because automated detection is unreliable or semantically ambiguous?
8. How should rule tolerances adapt to different source footage while preserving the reference's observable behaviour?
9. Which output comparison metrics correlate with perceptual similarity for each facet, and how should they be validated?
10. How should capture and schema versions evolve without losing raw evidence or compatibility?

## 13. References

1. MPEG — [MPEG-7 / ISO/IEC 15938](https://www.mpeg.org/standards/MPEG-7/).
2. FFmpeg — [Filters Documentation](https://www.ffmpeg.org/ffmpeg-filters.html).
3. PySceneDetect — [Detector API](https://www.scenedetect.com/docs/latest/api/detectors.html).
4. PySceneDetect — [CLI and threshold guidance](https://www.scenedetect.com/cli/).
5. ITU — [Recommendation ITU-R BS.1770-5](https://www.itu.int/rec/R-REC-BS.1770-5-202311-I).
6. W3C — [WebVTT specification](https://www.w3.org/TR/webvtt1/).

---
This draft intentionally does not prescribe a programming language, editor, codec, AI model, or final JSON schema. Those choices follow from validated facet requirements, not the other way around.
