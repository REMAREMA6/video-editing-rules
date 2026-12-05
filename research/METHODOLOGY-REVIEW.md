# Methodology Research Review

**Status:** Research synthesis for the open-questions expansion  
**Review date:** 2026-12-05  
**Purpose:** Identify reusable methods and frameworks relevant to the 36 open questions. The repository uses established methods where applicable and labels project-defined combinations explicitly.

## 1. Methodological selection principle

The project does not treat all authoritative sources as interchangeable. For each property, determine whether the source provides:
- terminology or ontology;
- representation/data model;
- measurement procedure;
- extraction algorithm;
- annotation protocol;
- evaluation/benchmark method;
- quality-assessment protocol;
- provenance model.

A source that defines one layer does not automatically solve the others. A professional platform guide is authoritative for that platform's delivery workflow, not a universal creative rule. A research benchmark establishes task-specific evaluation, not guaranteed real-world accuracy.

## 2. Semantic content and dialogue

**ISO 24617-2:2020** provides an international semantic annotation framework for dialogue acts, including semantic units, communicative functions, multidimensional annotation and DiAML representation. It is a strong methodological anchor for spoken interaction, but it does not define a complete ontology of visual narrative or editorial function.

**Krippendorff's content-analysis methodology** supplies the research discipline for unitization, sampling, coding, reliability and validity. This is relevant when video meaning, rhetorical role or editorial function requires human annotation. The project therefore separates exploratory coding from a stabilized codebook and records independent annotation agreement.

**W3C Web Annotation** provides a general model for attaching annotation bodies to specific targets and selectors. **W3C Media Fragments** provides media-independent temporal/spatial addressing concepts. Together they support evidence localization; they do not decide what an annotation means.

## 3. Temporal order and concurrency

**W3C OWL-Time** (the cited W3C page is a Candidate Recommendation Draft dated 15 November 2022) uses interval relations originating in Allen's interval algebra. This provides a principled way to represent before, meets, overlaps, during, starts, finishes and equality relations. The project applies interval relations to events and parallel media tracks rather than forcing every event into one serial list. Treat it as a published W3C technical model with the status shown on that page, not as a W3C Recommendation.

**OpenTimelineIO**, developed under the Academy Software Foundation, provides a modern editorial interchange model for timelines, tracks, clips, gaps, transitions, markers and time ranges. It is relevant when project/timeline data exists. Its model must not be misrepresented as something recoverable from a flattened render.

**W3C Web Animations** defines timing concepts and interval behavior for animations. It can inform representation of continuous changes, but it does not make the original easing curve uniquely recoverable from a rendered sequence.

## 4. Music, voice and sound events

**MIREX** is a community evaluation campaign for Music Information Retrieval tasks. Its beat-tracking task evaluates estimated beat locations against human annotations. **mir_eval** provides task-specific metrics. **Essentia** documents audio-analysis algorithms and descriptors. These sources support separate measurement of rhythm, onset, tempo, spectral and structural features; they do not establish subjective mood or artistic intent.

**Google AudioSet** demonstrates a curated hierarchical sound-event ontology and a large human-labeled evaluation corpus. It informs sound-event vocabulary and annotation design but is not exhaustive for editorially designed sound effects.

**Praat** is an established acoustic phonetics analysis environment. It can support pitch, intensity, formant and timing measurements when the analysis parameters are recorded. Prosodic interpretation requires language-appropriate annotation conventions and trained review; acoustic pitch/intensity is not equivalent to emotion.

## 5. Text and graphics

**W3C WebVTT and TTML/IMSC** define interoperable timed-text formats and presentation features. **Netflix timed-text guidance** provides professional delivery rules for timing and language-specific subtitle formatting. These are useful for sidecar/embedded caption analysis, but they do not define universal typography for all burned-in titles or motion graphics.

The project therefore separates timed-text source data from raster appearance capture. It records measurable visual attributes and explicitly treats exact font/asset/layer reconstruction as unavailable unless source material exists.

## 6. Quality assessment and perceptual review

**ITU-R BT.500** provides controlled subjective image-quality assessment methods. **ITU-T P.910** is the current in-force/prepublished recommendation listing for subjective video, audio and audiovisual quality in multimedia applications as of this review; older P.910 editions are superseded. **ITU-T P.808** addresses crowdsourced speech-quality assessment.

**SSIM** was introduced by Wang et al. (2004; R40) as a reference-based image-quality metric based on structural similarity. **Netflix VMAF** is a reference-based video-quality assessment model. Its documentation describes viewing-condition and model-domain assumptions and warns against inappropriate comparisons across resolutions or artifact types. It is not a measure of narrative, editing style or content equivalence.

## 7. Provenance

**C2PA** defines cryptographically verifiable media provenance assertions and history. It is relevant when credentials are present and validate under the trust model. Absence of credentials does not prove that an asset is unedited; credentials do not prove that every claim is truthful or that the media's interpretation is correct.

## 8. Pattern discovery and rule derivation

The project combines:
- measurement-system traceability;
- content-analysis unitization and codebook development;
- independent annotation and inter-coder reliability;
- repeated observations across independent units/assets;
- statistical sampling and uncertainty;
- held-out validation;
- requirements traceability and explicit criticality/precedence.

This is a project methodology assembled from established disciplines. There is no known universal industry standard that says how many repetitions prove a creative editing rule or how to infer authorial intent from a render. The repository must not invent such a threshold.

## 9. Cross-content comparison

Use task-specific sequence alignment, semantic-role correspondence, property-specific metrics and controlled human assessment. Dynamic Time Warping (DTW), grounded in time-warping methods such as Sakoe and Chiba (1978; R39), can align suitable sequences of different lengths. Applying it to video is a task-specific adaptation: it requires a meaningful feature representation, distance function, and constrained warping path. It must not force unrelated semantic events into correspondence.

A multi-criteria decision model is appropriate because technical, temporal, semantic, visual, typographic and audio dimensions have different metrics and criticality. Mandatory gates must not be hidden by averages. Residual differences after a pass should trigger evidence-led gap analysis and property-registry review.

## 10. Source limitations

- ISO catalogue abstracts and public metadata are not substitutes for full paid standard text. The project records access level.
- Platform guides (Netflix) are delivery-specific, not universal rules.
- Tool manuals establish implementation behavior, not independent accuracy.
- Dataset taxonomies (AudioSet) have finite scope and annotation conventions.
- Research metrics apply only to their defined tasks and evaluation conditions.
- The project-defined combinations must be labeled as such and validated on representative material.
