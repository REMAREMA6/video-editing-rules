# Conformance Test Case Catalogue

**Status:** Proposed v1 test design  
**Purpose:** Define reusable test conditions for capture methods. Test media should be synthetic or licensed, versioned, and accompanied by a known expected annotation. This catalogue is not a dataset of real video captures.

| ID | Facet | Test condition | Expected behaviour | Failure exposed |
|---|---|---|---|---|
| T01 | Media/timing | Constant-frame-rate clip with known frame count | Preserve stream metadata and frame PTS | Incorrect duration/rate derivation |
| T02 | Media/timing | Variable-frame-rate clip with irregular presentation intervals | Use actual PTS; do not assume constant cadence | Frame-index timing assumption |
| T03 | Media/timing | Non-zero stream start time or audio/video offset | Preserve offsets and mapping | Forced zero-origin timeline |
| T04 | Media/timing | Rotated video and non-square sample aspect ratio | Distinguish coded and displayed geometry | Incorrect coordinate transform |
| T05 | Segmentation | Single hard cut between static scenes | Candidate boundary localized to reviewed frame transition | Boundary off-by-one |
| T06 | Segmentation | Fast camera pan without an edit | Do not automatically confirm a cut | Motion-induced false positive |
| T07 | Segmentation | One-frame flash or strobe | Flag candidate; review native-rate evidence | False cut or missed transient |
| T08 | Segmentation | One-frame insert | Preserve short segment when in scope | Minimum-scene-length suppression |
| T09 | Transition | Linear fade to black and fade from black | Record interval and signal trajectory | Misclassified as hard cut |
| T10 | Transition | Cross-dissolve with both images visible | Identify dissolve-like interval, not preset name | Unsupported effect attribution |
| T11 | Composition | Subject moves behind an occluder | Record track uncertainty/loss | False continuous identity |
| T12 | Motion | Camera movement plus independently moving subject | Separate global/local estimates only if supported | Camera/object conflation |
| T13 | Colour | Known limited/full-range signals | Preserve range metadata and interpret accordingly | Incorrect luma/chroma statistics |
| T14 | Colour | HDR signal with PQ/HLG metadata | Preserve transfer/primaries and avoid SDR assumption | Invalid cross-space comparison |
| T15 | Text | Burned-in text with no subtitle stream | OCR detects visible text as image evidence | Assumed sidecar requirement |
| T16 | Text | WebVTT cues with overlapping intervals | Parse cue timing and overlap correctly | Forced non-overlap |
| T17 | Graphics | Semi-transparent overlay over known background | Estimate opacity only if model is identifiable | Unsupported alpha estimate |
| T18 | Audio | Multichannel audio with distinct channel signals | Preserve channel layout and per-channel evidence | Unrecorded downmix |
| T19 | Audio | Programme with isolated high true peak | Measure true peak separately from sample peak | Peak metric conflation |
| T20 | Audio events | Speech over music and sound effects | Allow overlapping event intervals and uncertainty | Single-label assumption |
| T21 | A/V sync | Known fixed audio/video offset | Report signed offset and units correctly | Sign convention error |
| T22 | Speed | Duplicated frames from cadence conversion | Distinguish cadence evidence from speed-edit claim | False slow-motion attribution |
| T23 | Speed | Paired source/output with known speed change | Estimate ratio from established correspondence | Unverified source matching |
| T24 | Quality | Same signal with codec/compression degradation | Separate quality result from edit-style similarity | Universal-score misuse |
| T25 | Coverage | Required stream missing | Mark unavailable/partial; never pass silently | Missing evidence treated as success |
| T26 | Provenance | Same method run with different version/parameters | Preserve separate execution provenance | Results merged without lineage |

## Test design requirements

Each executable test fixture should include:
- media file and hash;
- fixture-generation recipe and version;
- expected annotations/measurements with tolerances;
- test purpose and targeted failure mode;
- known limitations of the fixture;
- toolchain and environment;
- pass/fail interpretation.

A fixture is not a benchmark for all real-world footage. Maintain separate representative validation sets and expert-reviewed annotations for each method family.

## Regression policy

- Run relevant tests when a method, tool version, decoder, schema, or normalization procedure changes.
- Preserve old test results and versioned expected annotations.
- Add a regression case for every confirmed failure that could recur.
- Report coverage by test condition; do not hide failures in an aggregate score.
