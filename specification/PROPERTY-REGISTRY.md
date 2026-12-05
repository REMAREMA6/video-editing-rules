# Property Registry and Discovery Method

**Status:** Proposed v1 governance method  
**Purpose:** Maintain an extensible inventory of video properties without pretending a static list can be exhaustive.

## 1. A registry is a controlled vocabulary

Every accepted property receives a stable identifier and versioned definition:
- identifier, preferred label, synonyms and facet;
- operational definition and scope;
- data type, unit, value domain and unknown states;
- evidence class: direct, derived, inferred, declared or human-annotated;
- required asset/stream and temporal/spatial granularity;
- applicable method contracts;
- evidence and provenance requirements;
- confounders, uncertainty and failure modes;
- validation procedure and maturity;
- relations to broader, narrower or dependent properties.

A property name without an operational definition is not a capture requirement.

## 2. Keep five registries distinct

1. Property concepts: what is described.
2. Method contracts: how it is captured.
3. Controlled vocabularies/ontologies: allowed labels and relations.
4. Tool implementations: software that implements a method.
5. Constraint types: how observations become verifiable requirements.

Do not bind a property permanently to one tool. Multiple implementations may satisfy the same method contract if validated.

## 3. Discovering missing properties

Use a recurring residual-analysis process:
1. Review in-scope phenomena that have no property definition.
2. Group systematic disagreements between annotators or methods.
3. Cluster false positives and false negatives by recurring cause.
4. Inspect verification residuals that remain after current constraints pass.
5. Use open coding to name recurring phenomena when vocabulary is unknown.
6. Search standards, technical literature and established taxonomies for terminology and methods.
7. Operationalize the candidate so trained annotators or implementations can apply it consistently.
8. Pilot it across representative material, edge cases and negative cases.
9. Approve, revise, merge, split or reject it with a recorded rationale.

This combines established content-analysis and annotation-development practice. It does not make the property universe enumerable once and for all.

## 4. Codebook stabilization and reliability

For qualitative or semantic properties:
- begin with exploratory open coding when categories are not yet known;
- preserve original annotator language and evidence;
- group labels only when definitions and boundaries are defensible;
- create a codebook with inclusion/exclusion criteria and ambiguity guidance;
- independently annotate a shared subset;
- select an agreement statistic appropriate to coder count, missingness, measurement level and prevalence;
- revise the codebook and retain its version history;
- preserve original disagreements and adjudicated labels separately.

Do not rely on percent agreement alone when chance agreement or prevalence imbalance matters. Cohen's kappa, Krippendorff's alpha, Gwet's AC or another statistic may be appropriate depending on the design. Record the rationale and assumptions.

## 5. Property maturity

- candidate: discovered, not operationalized;
- defined: operational meaning and scope exist;
- method_proposed: method and evidence contract exist;
- pilot_validated: tested on a documented pilot set;
- accepted: supported for the declared operational scope;
- restricted: usable only under stated preconditions;
- deprecated: retained for compatibility, not recommended for new captures.

Maturity belongs to the property-method pair when reliability depends on the method.

## 6. Completeness is scoped

A registry can be complete for a declared task profile, not for every conceivable video. Each capture profile declares:
- downstream purpose;
- mandatory and optional facets;
- required temporal/spatial coverage;
- semantic depth and annotation policy;
- acceptable uncertainty;
- exclusions and unsupported properties.

Agents must not claim that all video properties were captured. They may claim that all required properties in a named profile/version were captured to stated coverage and validation criteria.

## 7. Governance

Any new or changed property requires a change proposal, authoritative terminology review, definition, method contract, backward-compatibility analysis, tests, validation evidence, reviewer decision and version history.

A new property is not added merely to explain one unexplained output. First determine whether the discrepancy is a reusable construct, exception, data-quality issue or comparison mismatch.


## 8. Initial v1 property inventory

The following is the **declared baseline inventory for the current v1 scope**. It turns the facet-level candidate lists into stable, addressable property concepts. It is not a claim that every property is mature, automatically measurable, or exhaustive for every audiovisual task. A profile selects the subset it needs. Each property still requires a method contract and validation evidence before it can be marked accepted.

| Facet | Stable property ID | Operational capture target | Principal method family |
|---|---|---|---|
| F01 Media | video.f01.asset_identity | Asset identity, byte size, cryptographic digest and provenance status | Hashing and asset manifest |
| F01 Media | video.f01.container_metadata | Container, format/brand, duration and declared metadata | Container probing |
| F01 Media | video.f01.stream_inventory | Stream IDs, kinds, dispositions, language and attachments | Full stream probing |
| F01 Media | video.f01.video_signal_format | Codec, profile, pixel format, bit depth, dimensions and aspect ratios | Probe plus decode validation |
| F01 Media | video.f01.video_timing | PTS, DTS where available, rational time base, frame presentation intervals and VFR/CFR evidence | Packet/frame timestamp inspection |
| F01 Media | video.f01.audio_format | Audio codec, sample format/rate, channels and layout | Probe plus decode validation |
| F01 Media | video.f01.timed_text_streams | Timed-text stream identity, format, language and cue availability | Stream probe and format parser |
| F01 Media | video.f01.display_transform | Rotation, display matrix, crop and pixel/display aspect handling | Metadata inspection and decoded-frame validation |
| F01 Media | video.f01.colour_signal_metadata | Range, primaries, transfer, matrix and HDR metadata | Signal metadata inspection |
| F02 Temporal | video.f02.segment_boundaries | Candidate and confirmed segment/shot boundaries with native timestamps | Frame-difference detection and native-rate review |
| F02 Temporal | video.f02.segment_duration | Half-open segment intervals and duration series | PTS arithmetic after reviewed segmentation |
| F02 Temporal | video.f02.segment_order | Presentation sequence and segment adjacency | Timeline/event ordering |
| F03 Transition | video.f03.transition_class | Visible transition class with uncertainty | Dense frame-sequence analysis |
| F03 Transition | video.f03.transition_interval | Transition start/end and duration | Frame-level temporal measurement |
| F03 Transition | video.f03.transition_trajectory | Luminance, colour or spatial evolution during transition | Signal/region trajectory measurement |
| F04 Pacing | video.f04.cut_rate | Cuts per declared time window | Derived statistic from reviewed boundaries |
| F04 Pacing | video.f04.duration_distribution | Segment-duration distribution and ordered series | Descriptive statistics |
| F04 Pacing | video.f04.event_density | Count/rate of declared event classes over time | Event annotation and windowed counts |
| F04 Pacing | video.f04.audio_visual_alignment | Signed offset between visual boundary and audio beat/onset | Separate audio/visual event capture and alignment |
| F05 Composition | video.f05.subject_geometry | Subject/region bounding box, centroid, area and occupancy | Detection/tracking and geometry |
| F05 Composition | video.f05.subject_scale | Relative subject size and change over time | Tracking and normalized geometry |
| F05 Composition | video.f05.spatial_relationships | Declared spatial relations such as headroom/look-room | Operationalized geometry plus review |
| F05 Composition | video.f05.crop_and_reframe_outcome | Visible crop, framing loss and display-region changes | Display geometry and paired comparison where available |
| F05 Composition | video.f05.picture_in_picture_geometry | Inset/region bounds and placement | Region detection and geometry |
| F06 Motion | video.f06.local_motion_field | Local optical-flow vectors or sparse feature tracks | Optical flow/feature tracking |
| F06 Motion | video.f06.global_motion_estimate | Robust global image-motion model and fit quality | Motion estimation with outlier handling |
| F06 Motion | video.f06.object_trajectory | Tracked object/region position and trajectory | Detection and tracking |
| F06 Motion | video.f06.motion_activity | Declared motion magnitude/activity series | Flow/track statistics |
| F06 Motion | video.f06.temporal_rate_change | Freeze, repeat, apparent speed change or interpolation evidence | Frame cadence and motion analysis |
| F07 Colour | video.f07.luma_distribution | Luma/code-value distribution under declared signal interpretation | Signal analysis |
| F07 Colour | video.f07.chroma_distribution | Chroma/saturation distribution in a declared space | Colour-managed analysis |
| F07 Colour | video.f07.contrast | Global/local contrast descriptors | Signal and spatial analysis |
| F07 Colour | video.f07.colour_distribution | Colour histograms/statistics and shot-to-shot change | Colour-space statistics |
| F07 Colour | video.f07.clipping_and_levels | Black/white clipping and level anomalies | Signal analysis and review |
| F07 Colour | video.f07.image_artifacts | Blocking, banding, ringing, noise, blur and sharpening halos | Objective indicators plus review |
| F08 Text | video.f08.timed_text_cues | Parsed cue text, cue timing and source stream | WebVTT/TTML/IMSC or format parser |
| F08 Text | video.f08.visible_text_content | OCR text with original/corrected strings and confidence | OCR plus frame-level review |
| F08 Text | video.f08.text_geometry | Text region bounds, size, alignment and line geometry | OCR region tracking and geometry |
| F08 Text | video.f08.text_style | Visible font-like class, weight, fill, outline, shadow and background attributes | Raster measurement and qualified review |
| F08 Text | video.f08.text_visibility_timing | Text appearance/disappearance and per-word highlight intervals | Temporal region tracking |
| F09 Graphics | video.f09.graphic_region_geometry | Graphic bounds, masks and spatial placement | Segmentation/region tracking |
| F09 Graphics | video.f09.occlusion_relationships | Visible overlap and supported front/back ordering | Frame-level region analysis |
| F09 Graphics | video.f09.opacity_estimate | Opacity only where background/compositing assumptions support estimation | Model-based compositing analysis |
| F09 Graphics | video.f09.graphic_animation | Graphic position/scale/appearance trajectory | Temporal tracking |
| F10 Audio | video.f10.programme_loudness | Integrated loudness and declared loudness time series | ITU-R BS.1770-based measurement |
| F10 Audio | video.f10.true_peak | True-peak level by declared channel/programme scope | ITU-R BS.1770-based measurement |
| F10 Audio | video.f10.dynamic_range | Named dynamics descriptor with exact algorithm | Declared audio-analysis method |
| F10 Audio | video.f10.silence_intervals | Silence/near-silence intervals under explicit threshold | Windowed signal analysis |
| F10 Audio | video.f10.spectral_profile | Spectral distribution and time-varying descriptors | STFT/spectral analysis |
| F10 Audio | video.f10.audio_impairments | Clipping, distortion, noise and other assessed impairments | Signal diagnostics and listening review |
| F11 Audio events | video.f11.speech_intervals | Speech regions, turns and overlaps | VAD/ASR plus review |
| F11 Audio events | video.f11.transcript_and_word_timing | Transcript, word/segment timestamps and uncertainty | ASR/forced alignment plus review |
| F11 Audio events | video.f11.speaker_tracks | Speaker-turn/diarization tracks where in scope | Diarization and human review |
| F11 Audio events | video.f11.music_segments | Music entry/exit, structural segments and continuity | MIR and listening annotation |
| F11 Audio events | video.f11.beat_and_onset_events | Beat/onset series, confidence and method | MIR tracking and task-specific evaluation |
| F11 Audio events | video.f11.sound_events | Sound-effect/ambience event classes and intervals | Sound-event ontology/classifier plus review |
| F11 Audio events | video.f11.voice_prosody | Speaking rate, pauses, F0/intensity contours and prominence candidates | Acoustic phonetics and prosodic annotation |
| F11 Audio events | video.f11.affect_labels | Qualified mood/tone labels under declared codebook | Independent human annotation |
| F11 Audio events | video.f11.av_sync | Audio/video offset, drift and event alignment | Shared timeline and sync measurement |
| F11 Audio events | video.f11.cross_modal_relations | Typed sound-picture/dialogue-picture relations | Event graph and evidence review |
| F12 Temporal effects | video.f12.freeze_and_repeat | Freeze/repeated-frame intervals | Frame identity/difference analysis |
| F12 Temporal effects | video.f12.apparent_speed_profile | Apparent motion-rate profile over time | Motion trajectories and cadence |
| F12 Temporal effects | video.f12.interpolation_artifacts | Visible interpolation/temporal artifacts | Frame-sequence inspection |
| F13 Effects | video.f13.blur | Visible blur characteristics and interval/region | Image-frequency/edge analysis and review |
| F13 Effects | video.f13.glow_and_bloom | Visible glow/bloom appearance | Luminance/halo analysis and review |
| F13 Effects | video.f13.distortion | Visible geometric/lens-like distortion | Geometric feature analysis |
| F13 Effects | video.f13.vignette | Spatial luminance falloff | Spatial signal analysis |
| F13 Effects | video.f13.noise_and_grain | Visible noise/grain characteristics | Signal statistics and review |
| F13 Effects | video.f13.sharpening_artifacts | Edge enhancement/halo evidence | Edge analysis and review |
| F14 Quality | video.f14.objective_quality_metrics | Reference-based technical quality scores under declared assumptions | Validated metric implementation |
| F14 Quality | video.f14.subjective_quality_ratings | Human visual/audio/AV quality ratings and conditions | Applicable ITU subjective protocol |
| F14 Quality | video.f14.quality_artifact_intervals | Localized impairment type, time and region | Metric series and human review |
| F15 Semantics | video.f15.entities | Visible/audible entities with evidence and identity uncertainty | Declared ontology and annotation |
| F15 Semantics | video.f15.actions_and_events | Actions/events with temporal/spatial bounds | Event annotation |
| F15 Semantics | video.f15.dialogue_acts | Communicative function labels for utterances | ISO 24617-2-aligned scheme where applicable |
| F15 Semantics | video.f15.topics_and_propositions | Topic, claim and reference annotations | Codebook-based semantic annotation |
| F15 Semantics | video.f15.editorial_roles | Presenter, illustration, evidence/demo, reaction, bridge, title/outro roles | Declared editorial-role codebook |
| F15 Semantics | video.f15.narrative_relations | Qualified temporal, semantic and rhetorical relations | Semantic event graph and reviewed annotation |

### Inventory interpretation

- These IDs name what may be captured, not how a generation agent must create it.
- The method column names method families, not a guarantee that a particular tool is accurate.
- A property can be not_applicable, not_observed, unknown, unavailable, partial, or conflicting; absence of a measured value is not zero.
- A property may be split into more specific properties or combined only through a versioned change proposal. Never silently change an existing ID's meaning.
- Facet/property maturity is recorded separately from inclusion in this baseline inventory. No row is automatically accepted merely because it appears here.
