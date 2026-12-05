# Research References Register

**Status:** Living register  
**Review rule:** Record the exact source, edition/status where known, source type, what was actually reviewed, relevant facets, and limitations. A citation is not a claim that every clause was inspected.

| ID | Source | Issuer | Version/status reviewed | Relevant facets | Use and limitation |
|---|---|---|---|---|---|
| R01 | [MPEG-7 standards index](https://www.mpeg.org/standards/MPEG-7/) | MPEG / ISO/IEC | Standards family index; individual parts must be checked | Visual, motion, audio, description model | Prior art for structured multimedia descriptions; not a complete extraction workflow |
| R02 | [ISO/IEC 15938-15:2019](https://www.iso.org/standard/75399.html) | ISO/IEC | 2019 edition; catalogue entry | Visual matching/retrieval | Narrow compact video descriptors; not a general editing-property method |
| R03 | [ISO/IEC 15938-16:2021](https://www.iso.org/standard/77232.html) | ISO/IEC | 2021 edition; catalogue entry | Conformance | Conformance/reference software for Part 15 only |
| R04 | [EBU TR 032 — Practical Guidelines for the use of AVDP](https://tech.ebu.ch/docs/techreports/tr032.pdf) | European Broadcasting Union | Version 18, January 2015 | Segmentation, visual/audio structures, metadata | Practical guidance and examples; not a current universal method for every facet |
| R05 | [IPTC Video Metadata Hub User Guide](https://www.iptc.org/std-dev/videometadatahub/userguide/) | IPTC Video Metadata Working Group | User guide revision 1.7, page states revised 2025-11 | Metadata semantics and mapping | Useful property semantics and cross-format mapping; metadata schema does not define all extraction procedures |
| R06 | [FFprobe documentation](https://ffmpeg.org/ffprobe.html) | FFmpeg project | Live documentation reviewed 2026-12 | Container/stream metadata | Probe implementation documentation; output depends on input, demuxer, decoder, and version |
| R07 | [FFmpeg Filters documentation](https://ffmpeg.org/ffmpeg-filters.html) | FFmpeg project | Live documentation reviewed 2026-12 | Scene/black detection, signal analysis | Describes implementations; detector output needs task-specific validation |
| R08 | [PySceneDetect detector API](https://www.scenedetect.com/docs/latest/api/detectors.html) | PySceneDetect project | Documentation v0.7.3 | Shot/transition candidates | Documents algorithms and parameters; does not guarantee ground truth on arbitrary footage |
| R09 | [PySceneDetect CLI guidance](https://www.scenedetect.com/cli/) | PySceneDetect project | Live docs reviewed 2026-12 | Shot detection | Threshold tuning and detector selection guidance; validation remains project responsibility |
| R10 | [ITU-R BS.1770-5](https://www.itu.int/rec/R-REC-BS.1770-5-202311-I/en) | ITU-R | Edition 5, November 2023; in force | Loudness, true peak | Algorithmic measurement basis; not a universal creative mix target |
| R11 | [EBU R 128](https://tech.ebu.ch/publications/r128/) | EBU | Version 5.0, November 2023 | Programme loudness | Broadcast-oriented recommendation; its -23 LUFS target must not be imposed universally |
| R12 | [W3C WebVTT](https://www.w3.org/TR/webvtt1/) | W3C | Living standard page reviewed 2026-12 | Timed text/captions | Defines cue timing, payload, settings and regions; does not represent every animated graphic |
| R13 | [ITU-R BT.709-6](https://www.itu.int/rec/R-REC-BT.709/en) | ITU-R | Edition 6, June 2015; in force | SDR/HD signal interpretation | HDTV signal parameter recommendation; apply only when appropriate to signal |
| R14 | [ITU-R BT.2020-2](https://www.itu.int/rec/R-REC-BT.2020-2-201510-I/en) | ITU-R | Edition 2, October 2015; in force | UHDTV signal interpretation | UHDTV system parameters; not implied by resolution alone |
| R15 | [ITU-R BT.2100-3](https://www.itu.int/rec/R-REC-BT.2100/en) | ITU-R | Edition 3, February 2025; in force | HDR signal interpretation | HDR image parameters, including PQ/HLG; requires correct signal interpretation |
| R16 | [ITU-R BT.500-15](https://www.itu.int/rec/R-REC-BT.500/) | ITU-R | Edition 15, May 2023; in force | Subjective image quality | Methodologies for controlled subjective assessment; not an editing-style similarity metric |
| R17 | [OpenCV optical-flow tracking API](https://docs.opencv.org/4.x/dc/d6b/group__video__track.html) | OpenCV project | 4.x documentation | Motion | Documents optical-flow implementations; vectors are estimates and depend on assumptions/parameters |
| R18 | [SMPTE ST 2064-1:2015](https://pub.smpte.org/latest/st2064-1/st2064-1-2015.pdf) | SMPTE | 2015 standard PDF publicly available | A/V sync | Fingerprint generation for audio-video synchronization measurement; narrow scope, not general event semantics |
| R19 | [ISO 24617-2:2020](https://www.iso.org/standard/76443.html) | ISO | Edition 2, 2020; catalogue entry reviewed 2026 | Dialogue/semantic annotation | Dialogue-act units and multidimensional annotation; not a complete video narrative ontology |
| R20 | [W3C OWL-Time](https://www.w3.org/TR/owl-time/) | W3C | Candidate Recommendation Draft, 15 November 2022 (status as displayed on current page) | Temporal structure and concurrency | Represents instants, intervals and Allen-style relations; it is an ontology/model, not an event detector or a W3C Recommendation in the cited page status |
| R21 | [W3C Web Annotation Data Model](https://www.w3.org/TR/annotation-model/) | W3C | Recommendation | Evidence/annotation selectors | Model for bodies, targets and selectors; media-specific precision depends on selector support |
| R22 | [W3C Media Fragments URI 1.0](https://www.w3.org/TR/media-frags/) | W3C | Recommendation | Temporal/spatial evidence addressing | Defines temporal/spatial fragments; implementation support varies by media format |
| R23 | [W3C IMSC Text Profile 1.3](https://www.w3.org/TR/ttml-imsc/) | W3C | Recommendation, 21 May 2026 | Captions/subtitles | Timed-text interchange/presentation profile; not burned-in typography extraction |
| R24 | [Netflix Timed Text Style Guide: Timing](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines) | Netflix | Public partner guidance page reviewed 2026-12 | Subtitle timing | Professional delivery guidance, context-specific; not universal rules for all video |
| R25 | [Netflix English (US) Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) | Netflix | Public partner guidance page reviewed 2026-12 | Subtitle typography/formatting | Delivery conventions for Netflix English US; not a general rendered-text detector |
| R26 | [MIREX](https://www.music-ir.org/mirex/wiki/MIREX_HOME) | ISMIR community | 2026 task index reviewed 2026-12 | Music information retrieval | Community evaluation tasks; task-specific datasets/metrics, not a universal music-understanding standard |
| R27 | [mir_eval](https://github.com/mir-evaluation/mir_eval) | MIR research community | Project documentation reviewed 2026-12 | Beat/onset/segment evaluation | Evaluation metrics for defined MIR tasks; does not certify a detector outside benchmark conditions |
| R28 | [Essentia documentation](https://essentia.upf.edu/documentation.html) | Music Technology Group, UPF | Documentation reviewed 2026-12 | Music/audio descriptors | Algorithm documentation; output depends on method and input assumptions |
| R29 | [Google AudioSet](https://research.google.com/audioset/) | Google Research | Dataset/ontology site reviewed 2026-12 | Sound-event vocabulary | Hierarchical ontology and human labels; not exhaustive for designed editorial sound |
| R30 | [Praat manual](https://www.fon.hum.uva.nl/praat/manual/) | University of Amsterdam | Live manual | Speech prosody/acoustic phonetics | Acoustic analysis software; parameters and language assumptions must be recorded |
| R31 | [OpenTimelineIO documentation](https://opentimelineio.readthedocs.io/) | Academy Software Foundation | Documentation reviewed 2026-12 | Editorial timeline representation | Represents editorial tracks/clips/gaps/transitions when source timeline data exists; not recoverable from a flattened render |
| R32 | [ITU-T P.910 (07/2026)](https://www.itu.int/rec/T-REC-P.910-202607-P) | ITU-T | Edition 7, approved 29 July 2026; in force (prepublished); full text restricted to TIES users | Subjective video/audio/AV quality | Use the current edition and intended protocol; P.910 (10/2023) and earlier editions are superseded |
| R33 | [ITU-T P.808](https://www.itu.int/rec/T-REC-P.808/en) | ITU-T | Edition 2, June 2021; in force | Crowdsourced speech-quality assessment | Human listening protocol for speech quality, not semantic/creative judgement |
| R34 | [Netflix VMAF repository and FAQ](https://github.com/Netflix/vmaf) | Netflix | Current project docs reviewed 2026-12 | Reference video quality | Model assumptions depend on resolution/viewing conditions and artifact types; not editing-style similarity |
| R35 | [Krippendorff, Content Analysis: An Introduction to Its Methodology](https://www.sagepub.com/shop/buy-a-book/content-analysis-4-258450) | SAGE / Klaus Krippendorff | 4th edition, 2018 | Unitization, sampling, coding, reliability, validity | Methodological book; apply the relevant design, not a blanket reliability threshold |
| R36 | [C2PA Technical Specification](https://spec.c2pa.org/specifications/specifications/2.5/specs/C2PA_Specification.html) | C2PA | Specification 2.5 reviewed 2026-12 | Media provenance | Verifiable provenance assertions when present; does not establish truth or creative intent |
| R37 | [W3C Web Animations](https://www.w3.org/TR/web-animations-1/) | W3C | Recommendation | Continuous animation timing | Defines animation timing concepts; visual easing inference from flattened pixels remains approximate |
| R38 | [W3C PROV-O](https://www.w3.org/TR/prov-o/) | W3C | Recommendation | Provenance | General provenance ontology; does not define video-specific extraction.

## Source access and interpretation notes

- R01–R03: MPEG/ISO scope has been assessed from official index/catalogue material and public descriptions. Do not claim full clause-level review of paywalled parts unless the full text has actually been consulted.
- R04: EBU TR 032 is publicly accessible and provides practical AVDP guidance, including shot/scene segmentation, visual quality, OCR, speech recognition, audio events, and other metadata structures. It is a technical report, not a universal normative standard.
- R05: IPTC's hub defines semantics and maps fields across formats. A property definition does not by itself prescribe how to detect that property in pixels or audio.
- R06–R09 and R17: software documentation establishes what an implementation does and exposes; it does not establish universal accuracy.
- R10–R16 and R18: recommendations/standards have bounded purposes. Apply only to the property and conditions in scope.

## Research gaps

Further research is required before claiming mature capture methodologies for:
- robust camera/object motion separation and subject tracking;
- automated transition subtype classification;
- animated title and compositing reconstruction from flattened renders;
- perceptual comparison across different footage and codecs;
- semantic/narrative annotation agreement;
- speed-change attribution without paired source footage;
- cross-facet uncertainty calibration and method benchmark datasets.

These are explicit open research areas, not assumed solved capabilities.

| R39 | [Sakoe and Chiba (1978), Dynamic Programming Algorithm Optimization for Spoken Word Recognition](https://doi.org/10.1109/TASSP.1978.1163055) | IEEE | IEEE Transactions on Acoustics, Speech, and Signal Processing, 26(1), 43–49; DOI record reviewed | Sequence alignment | Foundational time-normalization/time-warping method in speech recognition; video use is an adaptation requiring task-appropriate features, distance and warping constraints |
| R40 | [Wang et al. (2004), Image Quality Assessment: From Error Visibility to Structural Similarity](https://doi.org/10.1109/TIP.2003.819861) | IEEE | IEEE Transactions on Image Processing, 13(4), 600–612; DOI record and abstract reviewed | Objective image quality | Introduces SSIM for reference-based image quality; not a narrative, semantic or editing-style equivalence metric |
