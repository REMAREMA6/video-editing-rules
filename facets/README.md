# Facet Catalogue

**Status:** Proposed v1 inventory  
**Purpose:** Help a capture agent select the relevant capture methodologies. The catalogue classifies observation domains; it does not claim that each facet maps to one editing operation.

## Facet map

| ID | Facet | What is captured | Primary method family |
|---|---|---|---|
| F01 | Media and stream characteristics | Container, streams, codecs, frame/sample timing, dimensions, signal metadata | Metadata probing and selective decode validation |
| F02 | Temporal structure and segmentation | Shot/segment intervals, boundaries, ordering, duration | Frame-difference detectors plus native-rate review |
| F03 | Transitions and temporal appearance | Fades, dissolves, wipes, black/white intervals, boundary evolution | Dense temporal signal and frame analysis |
| F04 | Pacing and rhythm | Shot-duration sequence, event density, beat/event alignment | Derived temporal statistics and audio event timing |
| F05 | Composition and framing | Subject/region geometry, occupancy, crop, spatial relationships | Detection/tracking and geometric measurement |
| F06 | Motion | Image motion, local object motion, global motion fields, trajectories | Optical flow, feature tracking, motion estimation |
| F07 | Colour and image appearance | Luma, chroma, contrast, colour distributions, visible treatment | Colour-managed signal analysis |
| F08 | Text and captions | Visible text, subtitle tracks, cue intervals, placement and style | Timed-text parsing, OCR, region tracking |
| F09 | Graphic overlays and compositing appearance | Visible graphic regions, layering clues, occlusion, picture-in-picture geometry | Region tracking, segmentation, alpha/edge analysis |
| F10 | Audio signal and mix characteristics | Loudness, true peak, dynamics, silence, channels, spectral properties | Full-signal measurement and windowed analysis |
| F11 | Audio events, music, voice and synchronization | Speech/music/effect intervals, beat/onset structure, voice prosody, sound-picture relations and A/V offsets | MIR, acoustic phonetics, event ontology, human annotation and shared-timeline measurement |
| F12 | Speed and temporal effects | Freeze/repeat evidence, apparent motion-rate changes, temporal interpolation clues | Frame sequence analysis; paired-source comparison where available |
| F13 | Visible effects | Observable blur, glow, distortion, vignette, sharpening, noise, other appearance changes | Signal/feature measurement and qualified visual review |
| F14 | Perceptual quality and comparison | Technical impairments and human-rated visual/audio quality | Objective measures plus controlled subjective assessment |
| F15 | Semantic and narrative annotation | People/objects/actions/events/scene meaning when requested | Model-assisted or human annotation with provenance |

## Expanded facet methods

- [Music, voice and sound-event capture](MUSIC-VOICE-SOUND-EVENTS.md) extends F11 with MIR, prosodic and sound-event methodologies.
- [Semantic event graph](../specification/SEMANTIC-EVENT-GRAPH.md) provides shared event, meaning, sequence and concurrency semantics across facets.

## Boundaries and overlap

- A shot boundary is a temporal segmentation observation; a dissolve is a transition observation; shot duration contributes to pacing.
- Motion describes what changes spatially across frames. A camera-operation label is a separate inference.
- Composition describes where content appears; cropping and reframing causes may remain unknown.
- Visible text is distinct from subtitle/caption stream metadata. A subtitle track may exist without being burned into the image, and burned-in text may have no sidecar track.
- Graphic overlays are a visible-result facet. Hidden layer stacks and masks cannot be recovered reliably from a flattened render.
- Audio signal measurements differ from semantic event labels and from audio-visual synchronization.
- Perceptual quality is not equivalent to matching numerical signal descriptors.
- Semantic interpretation is optional, task-dependent, and must not be presented as a purely objective measurement.

## Required contract for every facet

Every facet specification must include:
1. scope and explicit non-goals;
2. property definitions and units;
3. required inputs and preconditions;
4. capture procedure and method alternatives;
5. sampling and temporal/spatial resolution;
6. raw evidence and provenance;
7. uncertainty and known failure modes;
8. review/escalation rules;
9. output interpretation and status;
10. verification and comparison requirements;
11. source references with exact status and relevance.

## Selection rule

A capture agent selects facets from the declared task, not by blindly running every possible model. It must always perform the F01 media/stream baseline. Other facets are selected according to requested coverage and downstream use. If a facet is excluded, the exclusion is recorded in the capture manifest.

## Maturity

The catalogue is a v1 working taxonomy. Facet boundaries may change as methods are tested. Such changes require versioning and must not silently reinterpret earlier capture artifacts.
