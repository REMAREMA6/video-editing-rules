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


## 3.12 ISO 24617-2:2020 — Dialogue acts

**Source:** [ISO 24617-2:2020](https://www.iso.org/standard/76443.html). Edition 2, published December 2020 and confirmed current in May 2026; the public catalogue abstract was reviewed, not the full paid text.

**Relevance:** Defines semantic units, communicative functions, multidimensional dialogue annotation and DiAML representation. Its public abstract describes extension/customization for application-specific concepts.

**Limitations:** It addresses dialogue acts and multimodal dialogue, not a complete ontology for visual narrative, editing roles or authorial intent.

**Project treatment:** Use it as a dialogue-annotation foundation where spoken interaction is in scope. Document any video-specific extension and its validation.

## 3.13 W3C OWL-Time — Temporal relations

**Source:** [W3C Time Ontology in OWL](https://www.w3.org/TR/owl-time/). The cited page identifies itself as a Candidate Recommendation Draft dated 15 November 2022.

**Relevance:** Represents temporal entities, instants, intervals, durations and interval relations based on Allen's interval algebra, including before, meets, overlaps, during, starts, finishes and equality.

**Limitations:** It is a temporal ontology, not a detector or event-segmentation algorithm. The status on the cited page is Candidate Recommendation Draft; do not label it a W3C Recommendation.

**Project treatment:** Reuse its temporal concepts to represent ordering and concurrency. Keep media-native PTS/timebase as the primary clock representation.

## 3.14 W3C Web Annotation and Media Fragments

**Sources:** [Web Annotation Data Model](https://www.w3.org/TR/annotation-model/) and [Media Fragments URI 1.0](https://www.w3.org/TR/media-frags/).

**Relevance:** Web Annotation provides a model for annotation bodies, targets and selectors. Media Fragments provides temporal and spatial media addressing concepts. Together they inform evidence localization and annotation linkage.

**Limitations:** These models do not decide the meaning or correctness of an annotation; media support and selector precision vary by implementation.

**Project treatment:** Use compatible selectors to point to frames, intervals and regions, while preserving native timestamps and coordinates in the capture artifact.

## 3.15 W3C IMSC 1.3 and Netflix timed-text guidance

**Sources:** [W3C IMSC Text Profile 1.3](https://www.w3.org/TR/ttml-imsc/) (W3C Recommendation, 21 May 2026); Netflix [subtitle timing guidance](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines) and [English (US) style guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide).

**Relevance:** IMSC defines a TTML2 text-only profile for worldwide subtitle/caption delivery. Netflix guidance provides professional delivery conventions for its platform and English-US language context.

**Limitations:** Timed-text standards do not define all burned-in title graphics or motion design. Platform/language guides are not universal aesthetic rules.

**Project treatment:** Parse timed-text source data separately from OCR/raster appearance. Record the applicable profile and locale when checking delivery-style constraints.

## 3.16 Music information retrieval and sound-event methods

**Sources:** [MIREX](https://www.music-ir.org/mirex/wiki/MIREX_HOME), [mir_eval](https://github.com/mir-evaluation/mir_eval), [Essentia](https://essentia.upf.edu/documentation.html), [Google AudioSet](https://research.google.com/audioset/), and the [Praat manual](https://www.fon.hum.uva.nl/praat/manual/).

**Relevance:** These provide community evaluation tasks and metrics, documented music/audio descriptors, a hierarchical sound-event ontology with human labels, and acoustic phonetics tools.

**Limitations:** Each covers particular tasks and assumptions. None provides a universal method for identifying music mood, sound-design intent, emotion or all editorial sound effects.

**Project treatment:** Select task-specific methods, retain parameters and raw series, and validate against representative annotations. Treat mood and paralinguistic labels as qualified human interpretations.

## 3.17 OpenTimelineIO

**Source:** [OpenTimelineIO documentation](https://opentimelineio.readthedocs.io/), maintained by the Academy Software Foundation.

**Relevance:** Provides an interchange model for editorial timelines, tracks, clips, gaps, transitions, markers and time ranges.

**Limitations:** It represents timeline data when supplied. A flattened rendered video does not expose the original edit decision list or project structure.

**Project treatment:** Use it to ingest or cross-reference supplied editorial timeline data. Do not claim to reconstruct an OTIO timeline from pixels alone.

## 3.18 ITU-T P.910, P.808 and Netflix VMAF

**Sources:** [ITU-T P.910 (07/2026)](https://www.itu.int/rec/T-REC-P.910-202607-P), [ITU-T P.808](https://www.itu.int/rec/T-REC-P.808/en), and [Netflix VMAF](https://github.com/Netflix/vmaf).

**Relevance:** P.910 edition 7 was approved on 29 July 2026 and is listed in force (prepublished); it describes non-interactive subjective assessment of one-way video, audio and audiovisual quality for multimedia applications. P.808 addresses crowdsourced speech-quality assessment. VMAF provides a reference-based video-quality model and implementation.

**Limitations:** P.910 full text is restricted to TIES users; the public catalogue/work-programme summary was reviewed. P.808 is speech-quality assessment, not semantic judgement. VMAF is limited by its model, alignment, viewing-condition and content-domain assumptions.

**Project treatment:** Record exact edition/protocol and test conditions. Use quality measures only for the quality question they address; they do not establish editing-style or semantic equivalence.

## 3.19 C2PA and W3C PROV-O — Provenance

**Sources:** [C2PA Technical Specification 2.5](https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html) and [W3C PROV-O](https://www.w3.org/TR/prov-o/).

**Relevance:** C2PA defines cryptographically verifiable media provenance assertions evaluated under a trust model. PROV-O provides a general ontology for entities, activities and agents in provenance descriptions.

**Limitations:** Credentials may be absent. A valid credential establishes integrity/association under its trust model, not the truth of every assertion or the meaning of the content. PROV-O is generic and does not prescribe video extraction.

**Project treatment:** Preserve provenance claims and validation results as a distinct evidence class. Do not equate provenance with ground truth about visual meaning or authorial intent.

## 3.20 Dynamic Time Warping and SSIM research

**Sources:** Sakoe and Chiba (1978), [Dynamic Programming Algorithm Optimization for Spoken Word Recognition](https://doi.org/10.1109/TASSP.1978.1163055); Wang et al. (2004), [Image Quality Assessment: From Error Visibility to Structural Similarity](https://doi.org/10.1109/TIP.2003.819861).

**Relevance:** Sakoe and Chiba provide foundational time-warping/time-normalization work for speech-pattern sequences. Wang et al. introduce the Structural Similarity Index (SSIM) for reference-based image quality assessment.

**Limitations:** Applying DTW to video is a task-specific adaptation requiring meaningful features, distance functions and warping constraints. SSIM is an image-quality metric, not a measure of story, semantic or editing-style equivalence.

**Project treatment:** Use DTW only where sequence correspondence is meaningful. Use SSIM only for compatible reference-image quality comparisons. Preserve assumptions and do not let either metric override semantic or mandatory constraints.
