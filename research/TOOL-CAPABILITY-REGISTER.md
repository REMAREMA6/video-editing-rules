# Tool Capability and Limitation Register

**Status:** Research register; implementations remain replaceable  
**Purpose:** Map property families to method families and candidate tools without unsupported accuracy claims.

## 1. Tool selection policy

A tool is an implementation, not the methodology. For every tool/property pairing record target property, operational definition, algorithm, input assumptions, preprocessing, output/units, exact version/model/weights, benchmark domain, metric/threshold, class-wise results, failure modes, calibration, review requirements and fallback.

"Accuracy" without a task, dataset, threshold and evaluation protocol is not an acceptable claim.

## 2. Initial capability map

| Property family | Method family | Candidate implementation/source | Supports | Limitations |
|---|---|---|---|---|
| Container/stream metadata | Demux/probe | FFprobe | Stream inventory, metadata, timebase, codec and signal fields | Metadata may be missing/stale; decode validation may be needed |
| Shot-boundary candidates | Frame difference, histogram/content metrics, adaptive thresholds | PySceneDetect; FFmpeg | Candidate intervals and scores | Motion, flashes, lighting, overlays and compression cause errors |
| Timed text | Format parsing | WebVTT/TTML/IMSC parsers | Cue payload/timing/style fields supported by format | Does not detect burned-in graphics |
| Burned-in text | OCR and tracking | OCR engines; human review | Candidate text, region and visibility interval | Font/style, animation, contrast, language and blur limitations |
| Subject/object regions | Detection, segmentation, tracking | Validated vision models; OpenCV | Boxes, masks, tracks and geometry | Identity switches, occlusion, domain shift and bias |
| Motion | Optical flow and feature tracking | OpenCV | Estimated image/local motion fields | Not proof of physical camera operation |
| Colour/image signal | Decode and colour-managed analysis | FFmpeg and colour-science implementations | Code values, colour statistics and declared transforms | Requires correct range, primaries, transfer, matrix and display assumptions |
| Loudness/true peak | Standardized programme measurement | BS.1770-conforming meters | Integrated/short-term/momentary loudness and true peak | Channel mapping, gating and conformance matter |
| Music rhythm | Beat/onset/tempo/structure MIR | Essentia; evaluated MIR systems | Beat candidates, tempo, onset and descriptors | Expressive/ambiguous rhythm, half/double tempo and domain limits |
| Sound events | Ontology-based classification and human annotation | AudioSet-informed vocabulary; validated classifiers | Candidate event classes and intervals | Ontology coverage, overlap and source ambiguity |
| Speech/transcription | ASR, VAD, diarization, word alignment | Evaluated speech systems | Transcript, word timing, turns and speaker tracks | Accent, noise, overlap, language and diarization errors |
| Voice prosody | Acoustic analysis and annotation | Praat; pitch/intensity/duration; ToBI-style labels where suitable | Pitch, intensity, timing, pause and prosodic contour | Pitch is not emotion; labels need a defined scheme |
| Subjective quality | Controlled human assessment | ITU-R BT.500; ITU-T P.910; P.808 where relevant | Ratings under declared conditions | Not editing-style/narrative equivalence |
| Reference video quality | Full-reference perceptual metric | Netflix VMAF; SSIM/PSNR | Quality under model assumptions and alignment | Not semantic/style comparison; model domain matters |
| Editorial timeline | Timeline interchange model | OpenTimelineIO; AAF/FCPXML adapters | Tracks, clips, gaps, transitions and source ranges when project data exists | Flattened render does not expose original timeline |
| Media provenance | Signed provenance metadata | C2PA Content Credentials | Verifiable assertions/history when present and valid | Absence does not prove no editing; credentials do not prove subjective truth |

## 3. Human and paired-evidence requirements

Human annotation/review is often required for narrative function, rhetorical relation, ambiguous event categories, music affect, voice tone, sound-to-visual meaning, deliberate-versus-coincidental interpretation, aesthetic balance and ambiguous graphic identity.

Paired source footage or project metadata may be required for camera movement versus post movement, exact speed ratio versus cadence conversion, original crop versus camera framing, exact source graphic/font identity, hidden layers/blend modes/masks/effect stack and exact edit timeline structure.

Render-only properties that may remain unknown include original editor/plugin/preset/parameter values, creator intention, whether an effect was optical/in-camera/composited/generated, invisible source footage and acoustically ambiguous sound-source identity.

## 4. Accuracy policy

Do not publish one global accuracy score for a tool. Associate performance with property definition, exact version, representative benchmark, ground-truth protocol, threshold, class/condition results and confidence calibration.

A tool without suitable public evaluation may be used for discovery only; its output remains provisional and requires review.

## 5. Tool maturity

- not_assessed: no property-specific evaluation;
- discovery_only: candidate generation, not final evidence alone;
- pilot_evaluated: limited documented test set;
- validated_for_scope: evidence supports use within a declared domain;
- restricted: use only under listed preconditions;
- unsupported: no acceptable current method;
- retired: no longer recommended.

## 6. Unknowns are first-class

If no tool captures a property reliably, determine whether human annotation or paired source/project data can; otherwise mark unsupported/input-dependent, preserve the reason and research reference, and continue other facets without fabrication.

## 7. Source anchors

Candidate mapping is informed by FFmpeg/FFprobe, PySceneDetect, OpenCV, ITU-R BS.1770, ITU-R BT.500, ITU-T P.910, W3C timed text, OpenTimelineIO, AudioSet, Essentia, MIREX/mir_eval, Netflix VMAF and C2PA. See REFERENCES.md and STANDARDS-REVIEW.md.
