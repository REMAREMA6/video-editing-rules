# Standards and Prior-Art Review

**Status:** Initial research draft  
**Purpose:** Identify authoritative existing work that can inform specifications for capturing observable properties of finished videos.  
**Important boundary:** This document researches methods and standards for the capture specification. It does not define or contain findings captured from any particular video.

## 1. Research question

How do authoritative standards bodies, professional engineering organizations, and established technical research describe, measure, represent, and validate properties of video and audiovisual content?

The repository should reuse established concepts where appropriate, identify gaps, and specify a repeatable capture procedure where no single source covers the project's need.

## 2. Source assessment principles

Each source must be assessed for:

- Issuer and authority.
- Exact title, identifier, edition, publication date, and current status where available.
- Scope: what it actually specifies or recommends.
- Relevant video facet(s) and properties.
- Whether it defines a description/representation, a measurement method, a capture procedure, a conformance test, or only an implementation.
- Inputs, conditions, units, temporal/spatial conventions, and outputs.
- Known limits and what it does not establish.
- Proposed use in this repository: adopt, map, adapt, reference, or reject.
- Whether the source is normative, informative, research literature, or implementation documentation.

A tool's existence is not evidence that its output is correct for all videos. A descriptor standard is not automatically a full capture workflow. These distinctions must be maintained.

## 3. Initial authoritative sources

### 3.1 MPEG-7 — ISO/IEC 15938 multimedia content description interface

**Issuer:** ISO/IEC, developed through the MPEG standardization work.  
**Primary references:**
- [MPEG-7 standards index](https://www.mpeg.org/standards/MPEG-7/)
- [ISO/IEC 15938-15:2019 — Compact descriptors for video analysis](https://www.iso.org/standard/75399.html)
- [ISO/IEC 15938-16:2021 — Conformance and reference software for compact descriptors for video analysis](https://www.iso.org/standard/77232.html)

**What the sources establish:**

The MPEG-7 family provides standardized technologies for describing multimedia content. Its parts cover description tools and schemes, visual and audio descriptions, multimedia description schemes, reference software, conformance testing, extraction/use guidance, profiles, schemas, and query formats.

ISO/IEC 15938-15:2019 is specifically about compact descriptors for video analysis for visual-content matching and retrieval. Its stated scope includes matching visual content in video despite changes such as partial occlusion, vantage point, camera parameters, and lighting conditions. ISO/IEC 15938-16:2021 specifies conformance assessment and reference software for Part 15.

The MPEG-7 visual description work includes descriptors for colour, texture, shape, motion, and spatial/temporal localization. The motion description concepts include camera motion, motion trajectory, parametric motion, and motion activity.

**What this does not establish:**

- MPEG-7 Part 15 is not a universal method for extracting every editing property from a rendered video.
- A descriptor for matching visual content is not necessarily a descriptor for editorial intent or production technique.
- A standardized representation does not by itself prescribe every extraction algorithm or guarantee the correctness of a particular implementation.
- It does not supply the complete cross-facet capture workflow required by this project.

**Proposed treatment:**

Use MPEG-7 as important prior art for the structured description of visual and temporal properties, especially where its descriptor semantics match a proposed facet. Review the relevant parts individually rather than citing "MPEG-7" generically. Map compatible concepts; do not force every video facet into MPEG-7 descriptors.

**Research status:** Initial source review. Relevant parts and their exact descriptor semantics require facet-by-facet examination.

### 3.2 ISO/IEC 15938-15:2019 — Compact descriptors for video analysis

**Issuer:** ISO/IEC JTC 1/SC 29.  
**Reference:** [ISO catalogue entry](https://www.iso.org/standard/75399.html).

**Scope:** A published international standard addressing descriptor technology for visual-content matching and retrieval in video. The ISO catalogue describes matching views of objects and scenes under changes in viewpoint, camera parameters, lighting, and partial occlusion.

**Relevance:** This is a concrete example of an authoritative, narrowly scoped video-analysis descriptor standard. It demonstrates why the project must identify the exact property and task a standard addresses before reusing it.

**Limitation for this project:** Its stated purpose is visual content matching/retrieval, not broad extraction of editing rules such as pacing, transitions, text animation, soundtrack structure, or narrative organization.

**Proposed treatment:** Reference for visual-content description/matching only where relevant. Do not treat it as the overall Video Rules capture model.

### 3.3 ISO/IEC 15938-16:2021 — Conformance and reference software for CDVA

**Issuer:** ISO/IEC JTC 1/SC 29.  
**Reference:** [ISO catalogue entry](https://www.iso.org/standard/77232.html).

**Scope:** Specifies assessment of conformance to ISO/IEC 15938-15 and provides reference software.

**Relevance:** Conformance and reference software are important prior art for making a capture method testable and reproducible.

**Limitation:** Its conformance scope is tied to Part 15's compact video-analysis descriptors. It is not a general conformance framework for all video facets.

**Proposed treatment:** Study its approach to conformance and reference implementations as a possible model for facet-specific capture-method validation, without importing its narrow scope as the project's overall model.

### 3.4 MPEG-7 Visual motion description concepts

**Primary reference:** [MPEG-7 Visual — Motion Description Tools](https://mpeg.chiariglione.org/standards/mpeg-7/visual.html).

**Scope and relevance:** The MPEG-7 visual motion description material distinguishes motion in an image sequence that may arise from camera motion, object motion, or both. It describes concepts including camera motion, motion trajectory, parametric motion, and motion activity.

**Why this matters:** It provides established terminology and demonstrates that motion should not be reduced to one generic "movement" value. Different kinds of motion need different observation units and methods.

**Limitations:** A descriptor's availability does not prove that the cause of motion can always be determined from a flattened video. Camera motion and object motion can be ambiguous or mixed. The exact normative status and applicable edition of each descriptor must be checked against the relevant ISO/IEC part before it is used as a requirement.

**Proposed treatment:** Use as a research lead for motion facet decomposition. Record observable motion separately from claims about its production cause.

## 4. Early findings

The initial research supports several methodological conclusions:

1. **Video description is an established technical field.** There are standardized ways to describe selected visual, motion, temporal, and audiovisual properties.
2. **No single source should be assumed to cover the whole project.** Existing standards have bounded purposes; a catalogue of sources will be needed across facets.
3. **Description and extraction are different concerns.** A standard may define a descriptor or representation without fully prescribing the capture algorithm used to produce it.
4. **Conformance is a separate concern.** Where a standard provides conformance tests or reference software, that material should be examined separately from the descriptor itself.
5. **The project needs an explicit method contract.** For each property, the capture specification must say what to inspect, how to measure it, what evidence to retain, and what limitations to report.
6. **A rendered video limits causal claims.** Capturing an observable effect does not automatically reveal which camera, editor, effect, or parameter produced it.

These are preliminary findings and should be refined as the remaining authoritative sources are investigated.

## 5. Research areas still to investigate

The following are research tracks, not yet approved facets or final source selections:

- Video container, stream, codec, frame timing, colour metadata, and signal properties.
- Shot/scene boundary detection and temporal segmentation.
- Camera and object motion estimation.
- Composition, framing, subject localization, and tracking.
- Colour appearance, luminance, contrast, and colour management.
- Audio loudness, true peak, programme audio, and channel layout.
- Audio event detection and audiovisual synchronization.
- Captions, timed text, subtitles, and graphic overlays.
- Transitions, fades, dissolves, and other temporal image changes.
- Speed changes, freeze frames, and temporal interpolation.
- Layering, compositing, and visible effects.
- Narrative/semantic structure and human annotation.
- Quality assessment and perceptual comparison.
- Sampling strategies, uncertainty, repeatability, and conformance testing.

For each track, seek primary standards and peer-reviewed or authoritative technical sources before finalizing capture guidance.

## 6. Source register

| Source | Issuer | Scope relevant to this project | Current treatment |
|---|---|---|---|
| MPEG-7 / ISO/IEC 15938 family | ISO/IEC / MPEG | Structured multimedia description; visual/audio descriptors; extraction/use and conformance parts | Foundational prior art; review parts individually |
| ISO/IEC 15938-15:2019 | ISO/IEC JTC 1/SC 29 | Compact visual descriptors for video content matching/retrieval | Relevant narrow descriptor standard, not a complete capture methodology |
| ISO/IEC 15938-16:2021 | ISO/IEC JTC 1/SC 29 | Conformance and reference software for Part 15 | Prior art for conformance, narrow scope |
| MPEG-7 Visual motion description material | MPEG | Camera motion, trajectory, parametric motion, motion activity concepts | Research lead; verify normative mapping to applicable ISO part |

## 7. Citation and review policy

- Prefer the issuing standards body or official standards catalogue for standard identity, title, edition, publication date, and status.
- Use secondary sources only to locate or explain primary material; do not let them override the primary source.
- Where the full standard is paywalled, do not pretend to have reviewed inaccessible clauses. Clearly identify whether the assessment is based on the official abstract, public preview, public guidance, or full text.
- Record the exact part and edition. Avoid broad claims such as "the standard says" when only a summary page was reviewed.
- Revisit source status before a specification release because standards can be revised, superseded, or withdrawn.
