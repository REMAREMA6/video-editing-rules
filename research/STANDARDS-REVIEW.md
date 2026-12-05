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
