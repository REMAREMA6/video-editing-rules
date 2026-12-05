# Standards and Prior-Art Review

**Status:** Research synthesis for proposed v1 capture specifications  
**Purpose:** Assess which existing standards, technical reports, and implementation methods can support an agent's capture of observable properties in finished videos.  
**Boundary:** This document specifies the research basis for capture methodology. It is not a repository for findings from individual videos.

## 1. Research question and method

The question is not simply "what video standards exist?" It is:

> For a particular observable property of a finished audiovisual file, what authoritative source defines its meaning, measurement, representation, or assessment—and what additional capture procedure must this repository define?

Each source is assessed along distinct dimensions:

- **Description/semantics:** Does it define what a property means?
- **Signal/format:** Does it define how the media signal or metadata is encoded?
- **Measurement:** Does it define a way to measure the property?
- **Extraction:** Does it define how to obtain the property from media?
- **Conformance:** Does it define how to test whether an implementation conforms?
- **Assessment:** Does it define human or perceptual evaluation conditions?

These are not interchangeable. A schema can standardize a field without standardizing how it is detected. A detector can produce a score without defining a ground-truth label. A conformance test for one descriptor does not validate an entire capture system.

## 2. Major findings

1. **No single existing standard defines the whole capture task.** The project must combine signal standards, metadata semantics, measurement recommendations, technical reports, algorithms, and carefully defined human review.
2. **The distinction between metadata and extraction is essential.** IPTC Video Metadata Hub defines shared property semantics and mappings across formats; it does not provide pixel/audio extraction algorithms for every property.
3. **Time is foundational.** Capture records must preserve stream PTS and rational time bases. Nominal frame rate, frame index, SMPTE timecode, and seconds are related but not interchangeable.
4. **Technical signal metadata affects visual measurement.** Colour and luminance analysis cannot be interpreted correctly without considering range, primaries, transfer characteristics, matrix, bit depth, and HDR/SDR context.
5. **Detection is not confirmation.** Scene detectors, OCR, optical flow, and audio classifiers generate candidates/estimates. Their parameters, input assumptions, evidence, and failure modes must remain visible.
6. **Subjective quality requires a protocol.** A numerical similarity metric cannot replace controlled viewing/listening and human assessment where the question is perceptual.
7. **Causal claims remain bounded by the render.** A flattened output can establish visible appearance, not necessarily the original editor operation, effect stack, camera movement, source footage, or intent.

## 3. Standards and source assessments

### 3.1 MPEG-7 / ISO/IEC 15938 family

**Sources:** [MPEG-7 standards index](https://www.mpeg.org/standards/MPEG-7/), [ISO/IEC 15938-15:2019](https://www.iso.org/standard/75399.html), [ISO/IEC 15938-16:2021](https://www.iso.org/standard/77232.html).

**Relevance:** The family provides multimedia description technologies, including visual/audio descriptors and description schemes. It is important prior art for representing media properties in structured ways.

**Specific bounded examples:** Part 15 concerns compact descriptors for video analysis and visual content matching/retrieval. Part 16 addresses conformance assessment and reference software for Part 15.

**Limitations:** These parts do not constitute a universal editing-property extraction procedure. Visual matching descriptors do not automatically represent pacing, editorial transitions, soundtrack design, title animation, or editing intent. The source index/catalogue and public descriptions were reviewed; no claim is made here that every paywalled clause has been examined.

**Project treatment:** Reuse concepts only where descriptor semantics match a property. Keep the project's capture, evidence, uncertainty, and cross-facet provenance requirements separate.

### 3.2 EBU TR 032 — Practical Guidelines for the use of AVDP

**Source:** [EBU TR 032 PDF](https://tech.ebu.ch/docs/techreports/tr032.pdf). Version 18, January 2015.

**Relevance:** This technical report gives practical guidance and examples for the MPEG-7 AudioVisual Description Profile. Its contents cover shot/scene segmentation, face detection/recognition, logo detection, visual quality analysis, OCR, copy detection, visual concepts, speech recognition, audio keywords, translation, audio-event detection, and other metadata structures.

**Limitations:** It is a 2015 technical report and its examples are not automatically current best practice or universal accuracy guarantees. It illustrates how description profiles and extraction systems can be used; the project must still validate selected algorithms and define current evidence/provenance requirements.

**Project treatment:** Use as cross-facet prior art and a research map. Do not blindly adopt its historical tools or imply its profile covers all present-day editing properties.

### 3.3 IPTC Video Metadata Hub

**Source:** [IPTC Video Metadata Hub User Guide](https://www.iptc.org/std-dev/videometadatahub/userguide/). The reviewed page identifies revision 1.7 and a November 2025 revision date.

**Relevance:** Provides common video/audio metadata properties with precise semantics and mappings to existing formats. It includes descriptive, rights, administrative, technical, and time-related fields. It is useful for avoiding inconsistent meanings for common fields such as title, creator, location, transcript, shot type, duration, frame rate, and stream properties.

**Limitations:** The Hub is a semantic vocabulary and mapping resource, not a complete capture algorithm. A property such as "Person Shown" still requires an extraction/annotation procedure, evidence, and uncertainty.

**Project treatment:** Consult its field definitions before creating duplicate property terms. Map compatible concepts where useful; add capture-specific fields only when needed for method, evidence, timing, or uncertainty.

### 3.4 FFmpeg and FFprobe

**Sources:** [FFprobe documentation](https://ffmpeg.org/ffprobe.html), [FFmpeg Filters documentation](https://ffmpeg.org/ffmpeg-filters.html).

**Relevance:** FFprobe gathers container and stream information in machine-readable form. FFmpeg filters provide implementations for specific analyses, including black-interval detection and scene-change metrics, plus many signal operations.

**Limitations:** These are implementation documents, not standards for every property. Reported metadata may be absent or wrong; filter thresholds and outputs depend on version, decode path, and input. A black interval may be a creative fade, a gap, a leader, or an invalid recording; it is not automatically a transition classification.

**Project treatment:** Use for baseline probing and candidate analysis. Pin versions, retain raw output and commands, and validate candidate events against decoded media.

### 3.5 PySceneDetect

**Sources:** [Detector API v0.7.3](https://www.scenedetect.com/docs/latest/api/detectors.html), [CLI guidance](https://www.scenedetect.com/cli/).

**Relevance:** Documents several detector families: content difference in HSV, threshold-based fades, adaptive rolling-average scores, histogram differences, and perceptual hashes. It documents parameters and tuning workflows.

**Limitations:** It detects candidate scene changes, not editorial truth. Fast camera movement, flashes, overlays, lighting changes, compression, and threshold/minimum-duration settings can affect results. The project must not copy default thresholds as universal requirements.

**Project treatment:** Use as one candidate-generation implementation. Retain per-frame statistics and parameters; validate candidates with dense/native-rate evidence and, when required, human review.

### 3.6 ITU-R BS.1770-5 and EBU R 128

**Sources:** [ITU-R BS.1770-5 (2023)](https://www.itu.int/rec/R-REC-BS.1770-5-202311-I/en), [EBU R 128 version 5.0 (2023)](https://tech.ebu.ch/publications/r128/).

**Relevance:** BS.1770 specifies algorithms for programme loudness and true-peak audio-level measurement. EBU R 128 recommends programme loudness and loudness-range/maximum-true-peak descriptors for its broadcast context.

**Limitations:** A standardized measurement does not dictate the creative mix. The EBU's -23 LUFS recommendation is not a universal social-media, web-video, or artistic target. Channel configuration, gating, windowing, and implementation must be recorded.

**Project treatment:** Use BS.1770 when capturing programme loudness/true peak. Treat target levels as context-specific constraints only when the task declares that context.

### 3.7 W3C WebVTT

**Source:** [W3C WebVTT](https://www.w3.org/TR/webvtt1/).

**Relevance:** Defines time-aligned cues with start/end timestamps, cue payload, settings, and regions. It provides a useful reference for parsing and representing timed captions/subtitles and related cue data.

**Limitations:** It does not represent every arbitrary animated title, lower third, logo, composited graphic, or text effect. Burned-in text and a sidecar subtitle track are different evidence sources.

**Project treatment:** Parse conforming WebVTT tracks with a suitable parser and retain source files. Use OCR and temporal tracking separately for visible burned-in text.

### 3.8 ITU-R BT.709, BT.2020, and BT.2100

**Sources:** [BT.709 status/index](https://www.itu.int/rec/R-REC-BT.709/en), [BT.2020-2](https://www.itu.int/rec/R-REC-BT.2020-2-201510-I/en), [BT.2100-3](https://www.itu.int/rec/R-REC-BT.2100/en).

**Relevance:** These recommendations define signal/image parameter systems for HDTV, UHDTV, and HDR television respectively. They are important for interpreting colour, luminance, transfer characteristics, and image geometry.

**Limitations:** Resolution alone does not establish colour primaries, transfer function, range, or HDR status. BT.709, BT.2020, and BT.2100 are not interchangeable.

**Project treatment:** Capture signal metadata first. Use the relevant signal interpretation only when supported by metadata or validated evidence. Preserve unknowns and raw code values when interpretation is uncertain.

### 3.9 ITU-R BT.500-15

**Source:** [ITU-R BT.500-15 (2023)](https://www.itu.int/rec/R-REC-BT.500/).

**Relevance:** Defines methodologies for subjective assessment of television image quality, including test requirements, grading scales, and viewing conditions.

**Limitations:** It is not an editing-style similarity metric and does not turn all creative judgements into objective labels. Its procedures must be applied in their intended context.

**Project treatment:** Use as prior art when a task requires controlled subjective image-quality assessment. Keep human ratings and aggregation methods explicit.

### 3.10 OpenCV optical-flow methods

**Source:** [OpenCV video tracking and optical-flow API](https://docs.opencv.org/4.x/dc/d6b/group__video__track.html).

**Relevance:** Documents sparse Lucas–Kanade feature tracking and dense Farnebäck optical flow, among other tracking operations.

**Limitations:** Flow estimates depend on image texture, motion magnitude, sampling interval, occlusion, blur, camera movement, and parameter selection. Flow vectors do not uniquely identify the physical cause of motion.

**Project treatment:** Use as implementation choices for motion estimation, not as a normative definition of camera movement. Preserve vectors/track evidence and validate under target conditions.

### 3.11 SMPTE ST 2064-1:2015

**Source:** [SMPTE ST 2064-1:2015 PDF](https://pub.smpte.org/latest/st2064-1/st2064-1-2015.pdf).

**Relevance:** Specifies audio/video fingerprint generation and packaging for audio-to-video synchronization measurement.

**Limitations:** It addresses a bounded synchronization measurement problem; it is not a general-purpose event detector or complete editing-analysis system.

**Project treatment:** Relevant as a specialized method where fingerprint-based sync measurement is needed. Other event-level synchronization questions require their own method contracts.

## 4. Source hierarchy for capture agents

When choosing a method, the agent should:
1. identify the exact property and intended claim;
2. search for a primary standard or recommendation for that property;
3. check whether it defines semantics, signal format, measurement, extraction, conformance, or assessment;
4. consult authoritative technical reports and peer-reviewed methods where the standard does not cover extraction;
5. select an implementation only after checking its algorithm and assumptions;
6. document deviations and validate against appropriate evidence.

## 5. Research gaps and limits

The following areas remain research-led and must not be presented as universally solved:
- reliable camera-motion/object-motion separation in complex scenes;
- robust transition subtype classification across arbitrary edits;
- animated typography and compositing analysis from flattened pixels;
- attribution of speed changes without paired source footage;
- general-purpose perceptual equivalence across different content;
- semantic/narrative annotation consistency;
- calibrated uncertainty across heterogeneous tools and facets;
- representative benchmark sets with expert-reviewed ground truth.

## 6. Review policy

- Prefer issuing bodies' pages and official technical documents.
- Record exact edition/status and the date reviewed.
- Distinguish full-text review from abstract/catalogue/public-preview review.
- Do not claim inaccessible clauses were read.
- Treat software documentation as evidence of implementation behaviour, not universal accuracy.
- Recheck status before a release; standards and software documentation change.
- A new source may inform a facet but does not become a requirement until the property/method contract is updated and validated.
