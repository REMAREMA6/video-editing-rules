# Technique Choice — Mental Model

The agent's technique selection reasoning: how to pick the right tool, method, or approach for a given situation.

## How to read this file
Each pattern is a technique-choice rule — how the agent decides which tool, method, or approach to use when transforming video. The source trace links back to the material it came from.

---
## Patterns

### TC001: Rhythm Two-Layer Decomposition
**Pattern**: Decide the relationship between external (cutting) and internal (in-shot) rhythm as the manipulation lever for tone: choose a deliberate contrast between the layers to create a tonal discrepancy (erratic cutting over calm content breeds unsettlement), or a similarity between them to pinpoint a tone (slow external rhythm matched by slow internal movement), and pick which layer to change accordingly.
**Source excerpt**: "Two-layer rhythm decomposition: external (cutting) rhythm vs internal (in-shot) rhythm"
**Source trace**: wikipedia-rhythm.md
**Ontology concept(s)**: Rhythm and pacing
**Reliability**: no tag

---

### TC002: Shot Duration to Feeling Mapping
**Pattern**: Map desired feeling to shot duration as a technique lever: shorter shots read as exciting/energetic, longer shots read as calm/relaxed, so pick duration from the intended feeling.
**Source excerpt**: "Shot-duration -> feeling mapping: shorter = exciting/energetic; longer = calm/relaxed"
**Source trace**: palomar-editing-primer.md
**Ontology concept(s)**: Rhythm and pacing
**Reliability**: no tag

---

### TC003: Timing as Three-Part Decision
**Pattern**: Treat timing as a three-part decision — which frame to cut on, how long the shot runs, and where it sits in the edit — instead of a single "when to cut" choice.
**Source excerpt**: "Timing as three-part decision: cut frame, shot duration, position in edit"
**Source trace**: editmentor-rhythm-pacing.md
**Ontology concept(s)**: Rhythm and pacing
**Reliability**: no tag

---

### TC004: Technique-Selection Table
**Pattern**: Select a technique by matching its effect to the narrative goal (a technique-selection table), with storytelling as the priority filter and polish in pacing/transitions/visuals as the validation.
**Source excerpt**: "Technique-selection table: match technique effect to narrative goal; Storytelling as priority filter"
**Source trace**: techniques/miracamp-techniques.md
**Ontology concept(s)**: Editing decision priorities — the Rule of Six, Editing techniques
**Reliability**: no tag

---

### TC005: Effects Gate via Context-Purpose-Continuity
**Pattern**: Gate any effect/filter through Context–Purpose–Continuity questions before applying it, mapping each transition type to the narrative meaning it carries, and weight sound/music as often dictating mood.
**Source excerpt**: "Effects/filters gate: Context-Purpose-Continuity questions; Sound-first weighting: sound and music often dictate overall mood"
**Source trace**: techniques/filmlifestyle-techniques.md
**Ontology concept(s)**: Editing techniques
**Reliability**: no tag

---

### TC006: Technique-Purpose Matching
**Pattern**: Match the technique to the purpose — montage for development, match cut for continuity, cutting on action for impact — and treat J/L-cut timing as a lever while giving music equal weight with visuals.
**Source excerpt**: "Technique-purpose matching: montage for development, match cut for continuity, cutting on action for impact"
**Source trace**: techniques/wacom-techniques.md
**Ontology concept(s)**: Editing techniques
**Reliability**: no tag

---

### TC007: Editorial Rules as Reusable Idioms
**Pattern**: Encode editorial rules as reusable idioms (start wide, speaker visible, intensify emotion) and implement them with a decomposition pipeline (script → clips → labels → HMM per idiom), using speed to enable creative exploration.
**Source excerpt**: "Idioms as encapsulation of editorial rules; Named idiom vocabulary: start wide, speaker visible, intensify emotion"
**Source trace**: roughcut-dialogue-editing.md
**Ontology concept(s)**: Editing techniques
**Reliability**: no tag

---

### TC008: Failure-Mode-Driven Design
**Pattern**: Let failure modes drive the design — incoherence comes from neglecting visual context — so decompose like a human: character extraction → dialogue analysis → summarization, along an ASR → correction/subtitles → diarization → matching chain.
**Source excerpt**: "Failure-mode-driven design: incoherence from neglecting visual context; Dialogue-analysis chain: ASR → correction vs subtitles → diarization → matching"
**Source trace**: hive-dialogue-understanding.md
**Ontology concept(s)**: Audio / speech perception (what is said, who speaks — Gap 2)
**Reliability**: no tag

---

### TC009: ASR Engine Selection by Task
**Pattern**: Select the ASR engine from task and language needs (FunASR Paraformer chosen deliberately, not defaulted), and tighten accuracy with hotword customization; keep the selection axis flexible (text, hotwords, speaker labels).
**Source excerpt**: "Technique choice: FunASR Paraformer (task/language-driven, not defaulted); Hotword customization as accuracy control"
**Source trace**: funclip-speech-to-clip.md
**Ontology concept(s)**: Audio / speech perception (what is said, who speaks — Gap 2)
**Reliability**: no tag

---

### TC010: Three-Module Separation of Concerns
**Pattern**: Separate concerns across three modules — Atomizer (analyse), Librarian (catalog), Director (script + per-cut advice) — fusing audio semantics with visual semantics and planning before giving per-cut advice.
**Source excerpt**: "Three-module separation of concerns: Atomizer/Librarian/Director; Plan-first, then per-cut advice"
**Source trace**: instacut-ai-video-editor.md
**Ontology concept(s)**: Audio / speech perception (what is said, who speaks — Gap 2)
**Reliability**: no tag

---

### TC011: Engine Choice with Rationale and Scope Boundary
**Pattern**: Extract structured prosodic features (F0, intensity, HNR, speech/pause durations) as a bridge to pacing/emphasis reasoning, and choose the engine with an explicit rationale — Praat for reliability over speed; keep the scope analysis-only (features, not decisions).
**Source excerpt**: "Engine choice with rationale: Praat for reliability over speed; Analysis-only scope boundary: produces features, not decisions"
**Source trace**: prosodic-analysis-praat.md
**Ontology concept(s)**: Audio timing / energy / prosody perception (silence, breath, emphasis, tone — Gap 3)
**Reliability**: no tag

---

### TC012: Feature Combination Beats Single Features
**Pattern**: Combine features rather than picking one — color-histogram + object-boundary features beat single-feature methods (F 0.9794 vs PySceneDetect 0.9526) — showing non-learned methods can still be competitive.
**Source excerpt**: "Feature combination beats single-feature methods (F 0.9794 vs PySceneDetect 0.9526); Non-learned methods can still be competitive"
**Source trace**: shot-boundary-detection-gushchin-mixed-features.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---

### TC013: Target Failure Modes with Reduced Threshold Dependence
**Pattern**: Target documented failure modes explicitly — use block-level color clustering to weaken motion/illumination confounds and attention for gradual transitions, reducing dependence on threshold parameters.
**Source excerpt**: "Targets documented failure modes explicitly; Reduced dependence on threshold parameters"
**Source trace**: shot-boundary-detection-color-clustering-attention.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---

### TC014: Window-of-Frames Learned SBD Formulation
**Pattern**: Adopt learned shot detection with a ready-made model, not from-scratch training: use the window-of-frames formulation and a provided pre-trained 3D-conv model as the practical baseline for analyzing large archives, but re-verify it against its artificial-data training caveat and the survey-level methodology (M-16/M-17) before trusting it.
**Source excerpt**: "Window-of-frames as standard learned-SBD formulation; 3D convolutions as dominant deep paradigm"
**Source trace**: transnetv2-shot-detection.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---

### TC015: C/T/E Universal Classification Formulation
**Pattern**: Adopt C/T/E (cut/transition/empty) classification as a universal formulation — a 61-frame window with the boundary at center — and recommend standard precision/recall/F1 evaluation with the dataset's provenance and limitations documented upfront.
**Source excerpt**: "C/T/E classification as universal formulation; 61-frame window with boundary at center"
**Source trace**: shot-boundary-detection-windowed-cte-dataset.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---

### TC016: Format by Expressivity Requirement
**Pattern**: Pick the format by what it must express (CMX3600 simple vs AAF/XML sophisticated), watch small-but-important compatibility details (reels, timecode, fps), prefer primary sources, and treat fields 6–8 as authoritative with field 9 as reference only.
**Source excerpt**: "Pick format by what it must express (CMX3600 simple vs AAF/XML sophisticated); Computed-semantics precision: fields 6-8 authoritative, field 9 reference only"
**Source trace**: edit-decision-list-cmx3600.md
**Ontology concept(s)**: Shot cataloging & timeline representation (from boundary lists to shot structures — Gap 7)
**Reliability**: no tag

---

### TC017: Boundary List to Structured Shot Units
**Pattern**: Turn a boundary list into structured shot units with catalog metadata: define the "gap between shots" as a concept (transition frames belong to neither), type shots from the first keyframe, and be aware of detector-failure regimes.
**Source excerpt**: "Boundary list → structured shot units with catalog metadata; \"Gap between shots\" is defined concept (transition frames belong to neither)"
**Source trace**: azure-video-indexer-shot-detection.md
**Ontology concept(s)**: Shot cataloging & timeline representation (from boundary lists to shot structures — Gap 7)
**Reliability**: no tag

---

### TC018: Frame SBD as Structured Relational Prediction
**Pattern**: Formulate frame SBD as structured relational prediction that jointly estimates shot ranges with intra-shot and inter-shot relations, driven by the failure modes of existing methods; record benchmark numbers as reported and re-verify.
**Source excerpt**: "Frame SBD as structured relational prediction; Benchmark-number caution: record as reported, re-verify"
**Source trace**: omnishotcut-relational-shot-boundary.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---

### TC019: Standards-Level Segment-Time-Metadata Design
**Pattern**: Design at the standards level with a segment + time + attached-metadata model, separating content description from content metadata, and weigh standards stability (20-year stable) as a trust consideration.
**Source excerpt**: "Standards-level segment + time + attached metadata design; Layer separation: content description vs content metadata"
**Source trace**: mpeg7-multimedia-description-schemes.md
**Ontology concept(s)**: Shot cataloging & timeline representation (from boundary lists to shot structures — Gap 7)
**Reliability**: no tag

---

### TC020: Canonical Timeline Model for Detected Shot
**Pattern**: Use the canonical timeline model for a detected shot (E = S + D(A)) and apply the three time-point encodings with a documented preference rule (Elapsed Units preferred), choosing the base vocabulary for interoperability.
**Source excerpt**: "Canonical timeline model for detected shot (E=S+D(A)); Three time-point encodings with preference rule (Elapsed Units preferred)"
**Source trace**: ebu-core-tech3293.md
**Ontology concept(s)**: Shot cataloging & timeline representation (from boundary lists to shot structures — Gap 7)
**Reliability**: no tag

---

### TC021: Browser-Clip vs Track-Clip Structural Distinction
**Pattern**: Distinguish browser-clip from track-clip structurally and carry per-clip logging metadata (scene, shot/take, lognote, good Boolean) as the shot/take primitives, with UUID history for identity tracking.
**Source excerpt**: "Browser-clip vs track-clip structural distinction; Per-clip logging metadata as shot/take primitives"
**Source trace**: fcpxml-editorial-metadata.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---

### TC022: Half-Open Interval Temporal Addressing
**Pattern**: Address temporal media with half-open interval semantics [begin, end), define default behavior on omitted bounds, and adopt NPT as default while noting the frame-accuracy caveat.
**Source excerpt**: "Half-open interval semantics for temporal addressing [begin, end); NPT as default with frame-accuracy caveat"
**Source trace**: w3c-media-fragments-uri.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---

### TC023: Agent Integration via Project File
**Pattern**: Integrate an agent through the project file rather than a proprietary API — a plain-text project format (MLT XML) enables it — with MCP as a vendor-standardized agent interface.
**Source excerpt**: "Agent-to-project-file as integration model; Plain-text project format as enabler (MLT XML); MCP as vendor-standardized agent interface"
**Source trace**: shotcut-forum-ai-assisted-editing.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---

### TC024: Classic ML Pipeline Shape for Video Editing
**Pattern**: Follow the classic ML pipeline shape for video editing (6 steps), enumerate standard feature dimensions, and treat editing patterns as a meta-feature category with AI as augmentation, not replacement.
**Source excerpt**: "Classic ML pipeline shape for video editing (6 steps); Editing patterns as meta-feature category"
**Source trace**: medium-building-ai-video-editing-application.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---

### TC025: Reference-Segment Plus Prompt Edit Pattern
**Pattern**: Use a reference-segment + prompt pattern for edit-via-AI, scaling the shot-unit as a product-level decision (2–10 s) and limiting operations to three families: object change, scene extension, style/motion match.
**Source excerpt**: "Reference-segment + prompt as edit-via-AI pattern; Shot-unit scale as product-level decision (2-10s)"
**Source trace**: envato-edit-videos-with-ai.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---

### TC026: ALE as Clip List, Not Edit List
**Pattern**: Recognize an ALE as a clip list, not an edit list (inventory vs instruction), account for record-timecode gaps as a design consideration, and rely on independent cross-vendor format verification.
**Source excerpt**: "ALE is clip list, not edit list (inventory vs instruction); Record-timecode gap as design consideration"
**Source trace**: flame-loading-ale-files.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### TC027: Script-as-Index Text-Based Editing
**Pattern**: Use the script as an index — sync source clips to matching lines and let a click on a script line play/add it (text-based editing), a commercial precedent for a transcript-to-timeline bridge.
**Source excerpt**: "Script-as-index model; Text-based editing inversion; Commercial precedent for transcript-to-timeline bridge"
**Source trace**: avid-scriptsync-option.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### TC028: Per-Clip Transcription Caching
**Pattern**: Cache per-clip transcription for efficiency rather than re-transcribing, decompose the pipeline as transcribe → align → match, and respect real-world constraints (local/on-premise processing, single-track limitation).
**Source excerpt**: "Per-clip transcription caching as efficiency pattern; Pipeline decomposition: transcribe → align → match"
**Source trace**: avid-phrasefind-scriptsync-ai-faq.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### TC029: NG Classification as Hard Filter Before Editor
**Pattern**: Apply NG classification as a hard filter before the editor sees material, use mix-only subclips as an editor-experience optimization, and mark usable ranges with green action markers across the multi-application tool chain.
**Source excerpt**: "NG classification before editor sees material (hard filter); Mix-only subclips as editor-experience optimization"
**Source trace**: fsu-film-handbook-assistant-editing.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### TC030: Canonical Dailies Pipeline with Modern Analogs
**Pattern**: Follow the canonical dailies pipeline (optical era) with modern analogs — edge numbers as ancestor of timecode/keycode — and expect a rough assembly to leave shots longer than necessary, with rejected takes filed for possible future use.
**Source excerpt**: "Rough assembly leaves shots longer than necessary; Rejected takes filed for possible future use"
**Source trace**: reisz-technique-of-film-editing.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### TC031: Script-as-Map Per-Line Take Selection
**Pattern**: Use the script as a map and decompose selection per line — choose the best take for each scripted line, assemble a sequence, then export cross-NLE as a requirement.
**Source excerpt**: "Script-as-map editing; Per-line take-selection decomposition; Cross-NLE export as requirement"
**Source trace**: eddie-ai-scripted-mode.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### TC032: Picture/Sound Asymmetry and Sync Detection
**Pattern**: Respect the picture/sound asymmetry — picture rushes are not cut, sound is cut — using flash-out frames at the take head to locate the slate-clap sync mark and edge/log numbers for traceability.
**Source excerpt**: "Picture rushes are not cut, sound is cut (asymmetry); Sync mark detection via flash-out frames"
**Source trace**: cinematography-forum-traditional-film-editing.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### TC033: Slate as Origin of Per-Take Identifier
**Pattern**: Derive the per-take identifier from the slate and keep roll-naming conventions traceable — identifier discipline on set is what makes media IDs traceable downstream.
**Source excerpt**: "Slate as physical origin of per-take identifier; Roll naming conventions carry traceable media IDs"
**Source trace**: nfi-clapperboard.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### TC034: Film Element Identification via Container/Label Clues
**Pattern**: Identify film elements by container/label clues rather than assuming content — context (the container, labels, arrangement) determines which element a medium is, so read those clues first.
**Source excerpt**: "Context determines arrangement; Film-element identification via container/label clues"
**Source trace**: nara-film-element-terminology.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### TC035: Automated QC Flags as Take-Classification Signals
**Pattern**: Consume automated QC flags as machine-readable take-classification signals and route them through an accept/reject marker workflow — QC issues become timeline markers the editor acts on rather than free-text notes.
**Source excerpt**: "Automated QC flags as machine-readable take-classification signals; Marker navigator with accept/reject workflow"
**Source trace**: colorfront-on-set-dailies.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### TC036: Editing as Optimization Problem
**Pattern**: Formulate editing as optimization — energy minimization over candidate shots, driven by dialogue understanding, turns shot selection into a scorable search instead of a hunch.
**Source excerpt**: "Energy minimization as edit formulation; Dialogue understanding drives shot selection"
**Source trace**: editiq-acm-iui.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### TC037: Joint Moment Localization and Highlight Detection
**Pattern**: Treat moment localization and highlight detection jointly, and expect multi-moment reality — one query legitimately matches several disjoint moments, so the retrieval output should be a set, not a single span.
**Source excerpt**: "Joint moment retrieval + highlight detection; Multi-moment reality: one query matches several disjoint moments"
**Source trace**: qvhighlights.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### TC038: Dialogue Stringout as One Timeline Per Line
**Pattern**: Build one timeline per line of dialogue and leave room during prep — direct juxtaposition of performances is required for comparison, and generous prep gives the edit room to breathe.
**Source excerpt**: "Dialogue stringout = one timeline per line of dialogue; Performance comparison requires direct juxtaposition"
**Source trace**: frameio-workflow-stringouts.md
**Ontology concept(s)**: Audio-vs-visual analysis ordering (which stream is primary when analyzing footage — Gap 4)
**Reliability**: no tag

---

### TC039: Fix Analysis Order and Gate Fusion Through Bottleneck
**Pattern**: Fix the analysis order between streams and gate fusion through a bottleneck — the order in which streams are analyzed measurably changes the result, and physical-capture asymmetry explains why the streams cannot be treated symmetrically.
**Source excerpt**: "Analysis ORDER between streams matters measurably; Controlled fusion via bottleneck"
**Source trace**: rethink-cross-modal-fusion-wacv2024.md
**Ontology concept(s)**: Audio-vs-visual analysis ordering (which stream is primary when analyzing footage — Gap 4)
**Reliability**: no tag

---

### TC040: Verify at Step Granularity
**Pattern**: Verify the edit at step granularity, not render granularity — check each discrete decision along the timeline (each cut, trim, parameter change) as its own verifiable step instead of only the final rendered result, because per-step verification surfaces errors an acceptable-looking outcome hides, and the grain is a design variable you choose deliberately.
**Source excerpt**: "Step-level verification beats outcome-level; Granularity as design variable"
**Source trace**: verification-let-verify-step-by-step.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---

### TC042: Atomic-Fact Decomposition Before Checking
**Pattern**: Decompose claims about the edit into atomic facts before checking — split continuity/QC claims into individual assertions (per clip, per transition, per parameter) and check each against the source footage or standards, because that grain reveals hidden failures whole-claim judgments miss, and automated checking at that grain approximates human evaluation.
**Source excerpt**: "Atomic-fact decomposition; Granularity reveals hidden failure"
**Source trace**: factscore-min.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---

### TC047: Sampling Rate as Engineering Decision
**Pattern**: Decide the sampling rate as its own engineering decision, defended by a preservation goal — band consensus is 1–2 fps for information completeness, and the rate is chosen for what it preserves, not by habit.
**Source excerpt**: "Preservation as stated goal of rate choice (2 fps); Band consensus: 1-2 fps for information completeness"
**Source trace**: qwen2-vl-two-fps-sampling.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: MEDIUM — arXiv preprint (peer-reviewed venue unconfirmed in capture); abstract + sampling quote verbatim from arXiv.

---

### TC048: Standard Review Shape Probe-Extract-Read
**Pattern**: Follow the standard review shape — probe → extract → read — and choose a rate within the band guidance (2–4 fps, uniform or keyframe), with "sample every 25th frame" as a working reference.
**Source excerpt**: "Standard review shape: probe → extract → read; Rate-band guidance: 2-4 fps, both uniform and keyframe"
**Source trace**: openai-gpt4o-video-frames-guidance.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH (cookbook — official primary, full pipeline verbatim) / MEDIUM (2–4 fps guidance — vendor community announcement, not peer-reviewed).

---

### TC049: Let the Question Choose the Frames
**Pattern**: Let the question choose the frames — which frames to extract depends on what is being asked; token math makes some selection mandatory, so selection is a mechanism (CLIP scoring + Gumbel-Max), not an afterthought.
**Source excerpt**: "Which frames depends on what question; Token math makes selection mandatory"
**Source trace**: q-frame-query-aware-frame-selection.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH — peer-reviewed (ICCV 2025 per arXiv listing); abstract verbatim.

---

### TC050: Structured Memory with Tool-Based Querying
**Pattern**: Do not ingest the whole video — build structured memory and query it with tools, treating localization as a needed review action and sampling-rate only one axis of an object-centric model.
**Source excerpt**: "Don't ingest, query: build structured memory, use tools; Localization as needed review action"
**Source trace**: videoagent-memory-augmented-agent.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH — peer-reviewed (ECCV 2024); abstract verbatim; id verified (2403.11481).

---

### TC051: Principled Click Detection Formulation
**Pattern**: Treat click detection as serious signal processing, not a heuristic — a principled formulation (AR model + EM/MAP) is the classical baseline that any learned detector should be compared against.
**Source excerpt**: "Principled formulation: AR model + EM/MAP; Classical baseline against which learned detectors compared"
**Source trace**: godsill-rayner-digital-audio-restoration-click-detection.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH — published Springer book (primary source); verbatim captured from the book PDF front matter/TOC.

---

### TC052: Native Tool for Ecosystem
**Pattern**: Choose the native tool for the ecosystem and keep normalization axes separate — pick the library your pipeline already speaks, and treat normalize.peak versus normalize.loudness as two distinct operations.
**Source excerpt**: "Choose native tool for ecosystem; normalize.peak vs normalize.loudness separation"
**Source trace**: pyloudnorm-bs1770-loudness-library.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: MEDIUM — third-party open-source library; quotes captured via search excerpts (the pypi.org page itself was JavaScript-blocked at access time; the README at github.com/csteinmetz1/pyloudnorm corroborates the API).

---

### TC053: Non-Intrusive Quality for Monologue/Mixed Content
**Pattern**: Use a non-intrusive model for monologue/mixed-content audio where a reference is unavailable — per-dimension output maps to defect families for diagnostics, but the model is speech-domain trained, so keep the domain in mind.
**Source excerpt**: "Non-intrusive quality assessment viable; Per-dimension output maps to defect families"
**Source trace**: nisqa-deep-cnn-self-attention-speech-quality.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH — peer-reviewed conference paper; abstract captured verbatim from arXiv.

---

### TC054: Divide QC Labor by Estimator Kind
**Pattern**: Divide QC labor by estimator kind — keep deterministic meters for loudness and glitch detection (physical quantities) and use learned estimators for perceptual quality; reference-less is not a synonym for heuristic.
**Source excerpt**: "Reference-less ≠ heuristic: learned estimators; Keep deterministic meters for loudness/glitch; use learned for perceptual"
**Source trace**: torchaudio-squim-reference-less-quality.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH — peer-reviewed conference paper + official library release; abstract captured verbatim.

---

### TC055: UGC-Trained Model for Heterogeneous Content
**Pattern**: For heterogeneous, user-generated content, use a model trained on that content class — a UGC-trained model captures the actual distribution, with stacked-GRU the stated state of the art for non-intrusive UGC scoring.
**Source excerpt**: "UGC-trained model for heterogeneous content; Stacked GRU as state of art for non-intrusive UGC"
**Source trace**: mumtaz-ucg-nonintrusive-audio-quality-gru.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH — peer-reviewed IEEE journal paper; metadata + facts captured from the official PDF header and IEEE abstract capture.

---

### TC056: Derive Thresholds from File's Own Measurement
**Pattern**: Derive thresholds from the file's own measurement instead of hard-coding them — adaptive, content-derived thresholds stay valid across material with different noise floors.
**Source excerpt**: "Derive thresholds from file's own measurement; Adaptive, content-derived thresholds"
**Source trace**: remotion-skills-silence-detection.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: MEDIUM — community-provided skill documentation (open source); captured via search excerpt (partially truncated).

---

### TC057: Container Level Before Decoded Signal
**Pattern**: Check the container level before the decoded signal — and define QC as fitness for the intended purpose — with the documented pattern being automated QC plus a human pass.
**Source excerpt**: "Check container level first, then decoded signal; Automated QC plus human pass is documented pattern"
**Source trace**: telestream-vidchecker-file-based-qc.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: MEDIUM — vendor documentation; the check lists are specific and checkable, and the Cerify lineage is independently corroborated (M-156), but numbers/claims are self-published.

---

### TC058: Full Cross-Reference Beyond Hashing
**Pattern**: Go beyond hashing — cross-reference ASSETMAP/PKL/CPL fully and add identity/consistency checks (e.g. duplicate asset IDs) — and prefer an independent validator over any that shares the producing toolchain.
**Source excerpt**: "Beyond hashing: full cross-referencing of ASSETMAP/PKL/CPL; Prefer independent validator"
**Source trace**: dcpdoctor-dcp-validator.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: MEDIUM — open-source README feature list, captured via search excerpt; the listed capabilities are concrete and checkable in the repo, but no third-party verification.

---

### TC059: Per-Frame Hashing as Comparison Primitive
**Pattern**: Use per-frame hashing as the comparison primitive and canonicalize before hashing — alignment fields catch timing differences and canonicalization makes hashes comparable at all.
**Source excerpt**: "Per-frame hashing as comparison primitive; Canonicalise before hashing"
**Source trace**: ffmpeg-framemd5-framehash.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH — official FFmpeg documentation; section captured via direct webfetch of the formats page plus the muxers.texi source excerpt.

---

### TC060: Per-Frame Statistics Plotted Against Time
**Pattern**: Compute per-frame statistics and plot them against time — named per-frame metrics (PSNRf/MSEf) and the freeze/repetition statistic family turn a visual inspection into a data inspection.
**Source excerpt**: "Compute per-frame statistics, plot against time; Freeze/repetition as statistic family"
**Source trace**: qctools-bavc-audiovisual-analytics.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH for the quoted README wording — official repository of a well-known open-source tool; captured via search excerpt of the primary source.

---

### TC061: Compose Canonical Detector Primitives
**Pattern**: When building defect detection, prefer composing the two canonical detector primitives (blackdetect + freezedetect) in one scriptable pass over writing a single bespoke check that tries to catch both defect classes.
**Source excerpt**: "Two canonical detectors in one scriptable tool: blackdetect + freezedetect"
**Source trace**: ffmpeg-blackdetect-freezedetect-defect-detection-filters.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH — official FFmpeg filter documentation; both pages fetched directly and the body (past the sidebar) verified verbatim from the saved output.

---

### TC062: Complementary Primitives by Question Answered
**Pattern**: Keep complementary per-frame statistic primitives separate, choosing each by the specific question it answers, rather than forcing one filter to serve every defect question.
**Source excerpt**: "Complementary primitives by what each answers"
**Source trace**: ffmpeg-blackframe-signalstats-mpdecimate-frame-statistics-duplicate-detection.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH — official FFmpeg filter documentation; bodies verified verbatim from the saved fetch output.

---

### TC063: Black Detection as Four-Way Conjunction
**Pattern**: Implement "black" detection as a four-way conjunction of conditions (luma, chroma, duration, and structure) rather than a single darkness threshold.
**Source excerpt**: "Black detection as four-way conjunction"
**Source trace**: ebu-qc-0016b-constant-colour-frames.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH — official EBU QC platform; definitions published under CC-BY 4.0; page fetched directly.

---

### TC064: Localise-Then-Aggregate for Manipulation Detection
**Pattern**: Detect frame-level manipulation by localising suspicious regions first and then aggregating local evidence into a global verdict, rather than scoring the whole clip at once.
**Source excerpt**: "Localise-then-aggregate design"
**Source trace**: multimedia-forensics-chapter-frame-deletion-duplication.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH — peer-reviewed, editor-aggregated, Open Access book chapter (Springer, Advances in Computer Vision and Pattern Recognition series); captured via official-page search excerpts (direct fetch blocked by the site's JS client challenge).

---

### TC065: No-Reference Detection with Named Ambiguity
**Pattern**: When the pristine source is unavailable, choose a no-reference detection technique that names the fundamental ambiguity explicitly (frame drop vs shot break) instead of presenting one verdict as unambiguous.
**Source excerpt**: "No-reference detection when source unavailable"
**Source trace**: kitware-c3d-frame-drop-detection.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH — peer-reviewed CVPR workshop paper (CVPR 2017 Workshops of the IEEE/CVF); abstract captured verbatim.

---

### TC066: Distortion-Generic No-Reference Metric
**Pattern**: Choose a no-reference metric that deliberately constrains itself to distortion-genericity (any distortion, no training on specific distortions) when the defect class is unknown in advance.
**Source excerpt**: "Distortion-genericity as deliberate constraint"
**Source trace**: brisque-nr-iqa.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH — peer-reviewed IEEE journal paper; abstract fragment captured verbatim; the abstract's remaining sentences not re-verified in this pass (capture limit recorded).

---

### TC067: Zero-Training Opinion-Unaware Metric
**Pattern**: When no reference or training data exists, select a zero-training, opinion-unaware metric and monitor deviation-from-naturalness as the quality signal instead of error-to-reference.
**Source excerpt**: "Zero-training blindness as design goal"
**Source trace**: niqe.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH — peer-reviewed IEEE journal paper; abstract captured verbatim at access time from the author-hosted PDF record and the publisher record.

---

### TC068: Zero-Install Built-In Filters First
**Pattern**: Prefer zero-install built-in filters for routine quality checks, choosing the cheapest tier that answers the question and upgrading to fused/metric-tier only when the cheap tier is insufficient.
**Source excerpt**: "Zero-install technique choice"
**Source trace**: ffmpeg-quality-filters.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH — official FFmpeg documentation; filter descriptions captured verbatim; the pages were partially truncated in capture (sidebar-only for some sections), recorded as a capture limit.

---

### TC069: Ecosystem-Consistent Metric Choice
**Pattern**: Choose metrics that match the surrounding ecosystem (framework-native, with metrics usable as differentiable losses) so the same implementation serves both evaluation and training without a second toolchain.
**Source excerpt**: "Ecosystem-consistency technique choice"
**Source trace**: piq-pytorch-image-quality.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: MEDIUM — captured verbatim from the PyPI metadata/README; library reliability depends on its own testing and maintenance, and the current version's coverage was not exhaustively re-verified in this pass (recorded capture limit).

---

### TC070: Artifact-Class Augmentation of Fused Metric
**Pattern**: Augment a fused metric with an artifact-class-specific sub-metric when one defect class (e.g., banding via CAMBI) is invisible to the core metric — fused coverage alone is not enough for every artifact.
**Source excerpt**: "Artifact-class augmentation of fused metric"
**Source trace**: vmafba-banding.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH — arXiv preprint; abstract captured verbatim at access time.

---

### TC071: Separation-Then-Fuse Quality Estimator
**Pattern**: Build a quality estimator by separating per-signal estimators (audio and video independently) and then fusing at the integration layer, so the fusion input is clean sub-models rather than entangled features.
**Source excerpt**: "Separation-then-fuse: audio/video estimated independently"
**Source trace**: itu-t-p1203-integral-quality-modules.md
**Ontology concept(s)**: Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: HIGH — international standard (ITU-T Recommendation, openly published; modules verified as In force with displayed dates 01/19 for P.1203.1 and superseded versions 12/16, 10/17).

---

### TC072: Granular Failure Model With Spatial-Temporal Location
**Pattern**: Reject one monolithic "is this good?" question; design the failure model to be granular so the verdict says WHERE (which clip/time range) it fails, and emit machine-readable timestamped verdicts.
**Source excerpt**: "Failure model is granular: say WHERE the clip fails"
**Source trace**: twelvelabs-qc-node.md
**Ontology concept(s)**: Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: MEDIUM — vendor engineering blog (marketing-adjacent), but the *pattern* it describes (composable checks + machine-readable verdict) is corroborated by M-207, M-208, M-209, M-211; captured as a named-system example, not as authority.

---

### TC073: Grid Mini-Patch Sampling at Native Resolution
**Pattern**: Choose efficient sampling that preserves fidelity — grid mini-patch sampling at native resolution — over naive resize/crop shortcuts that discard exactly the texture quality you are rating.
**Source excerpt**: "Grid Mini-patch Sampling at RAW resolution"
**Source trace**: fast-vqa-fragment-sampling.md
**Ontology concept(s)**: Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: HIGH — peer-reviewed conference paper (ECCV 2022); official arXiv abstract captured verbatim.

---

### TC074: Discrete Named Levels for Judgement
**Pattern**: Collect judgements on discrete named levels rather than numeric scores, and treat the teaching format (the shared judgment syllabus) as a design decision that unifies otherwise incomparable tasks.
**Source excerpt**: "Discrete named levels beat numeric scores"
**Source trace**: q-align-discrete-text-levels.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH — peer-reviewed-adjacent technical report by the NUS/SJTU quality-assessment group; primary source captured.

---

### TC075: Structured Verdict — CoT First, Form Fill Second
**Pattern**: Structure the verdict as reasoning first and a machine-extractable form second, so the chain-of-thought justifies the final field values and the output remains parseable by tooling.
**Source excerpt**: "Structured-verdict: CoT first, form fill second"
**Source trace**: g-eval-cot-form-filling.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH — peer-reviewed (EMNLP 2023), primary source captured.

---

### TC076: Validate Before Render
**Pattern**: Validate the cut before rendering rather than after — the validate-before-render ordering is a shared industry pattern, giving feedback at the cheap, reversible stage of the pipeline.
**Source excerpt**: "Validate-before-render is shared industry pattern"
**Source trace**: cutclaw-validate-before-render.md
**Ontology concept(s)**: Intent-guided editing and validation (from the DIRECT project)
**Reliability**: HIGH — official project repo of an arXiv-published multi-agent editing framework; README captured verbatim.

---

### TC077: Canonical Tool Schema for Video
**Pattern**: Choose the tool surface deliberately: start with a bare-bones two-tool MVP (metadata + time-windowed frame extraction) and let the CALLER supply start/end/interval so windowing and context-budget control stay with the agent rather than the server, adding heavier tools only when the MVP cannot answer.
**Source excerpt**: "Canonical tool schema: get_video_info + extract_frames"
**Source trace**: vmram95-mcp-video.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM-HIGH — README captured verbatim with tool schemas; small community project (Phase 1 MVP only — transcribe/analyze tools are "Coming Soon").

---

### TC078: Full Editing Surface as MCP Tools
**Pattern**: Reuse the editing tool surface you already have (trim/concat/overlay/extract) rather than inventing a parallel editing API, and encode edit-validity rules as tool-side contracts — quick-mode concat only when element specs (width/height/rate) are consistent, positional args for overlay — so validity is checked where the command runs.
**Source excerpt**: "Full editing tool surface already built as MCP tools"
**Source trace**: video-creator-ffmpeg-mcp.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM-HIGH — verbatim README captured; public repo with 146 stars (community adoption signal); verify maintenance/license details on adoption.

---

### TC079: Screenshot/Thumbnail as Distinct Primitive
**Pattern**: Stage the check cheap-first: use a screenshot-at-a-timecode primitive to answer "what is at this timecode" before deeper analysis, and keep metadata inspection (probe) a first-class call so inspection is never a hidden side effect of an edit tool.
**Source excerpt**: "Screenshot/thumbnail as distinct primitive"
**Source trace**: gamhoi-mcp-ffmpeg-tools.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM — public community implementation captured via search crawl; small project footprint (check maintenance/license on adoption).

---

### TC080: Multi-Granularity Database With Three-Tier Tool Ladder
**Pattern**: Chunk once into a multi-granularity database and answer through a three-tier tool ladder (browse → retrieve → inspect), letting the workflow emerge from tool use rather than being predefined.
**Source excerpt**: "Three-tier tool ladder: browse → retrieve → inspect"
**Source trace**: deep-video-discovery-clip-database.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH — peer-reviewed NeurIPS 2025; verbatim abstracts captured from arXiv and the official NeurIPS page.

---

### TC081: Retrieve vs Perceive Tool Split
**Pattern**: Split tools by retrieval intent — a Retrieve tool to fetch known content and a Perceive tool to observe — with the VLM kept as a critical fallback when the retriever misses.
**Source excerpt**: "Retrieve vs Perceive tool split"
**Source trace**: agentic-video-intelligence-avi.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM-HIGH — arXiv HTML excerpts captured verbatim; preprint without confirmed venue (re-verify on first build use).

---

### TC082: Multi-Source Retriever with Entity Scene Graph
**Pattern**: Use a multi-source retriever (visual + audio + entity graph) with an entity scene graph as the structured memory, so retrieval draws on several modalities instead of a single embedding.
**Source excerpt**: "Entity scene graph as structured memory"
**Source trace**: egagent-entity-scene-graph.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM — arXiv HTML excerpts captured via search crawl; preprint without confirmed venue (re-verify on first build use).

---

### TC083: VLM-as-Module, LLM-as-Composer
**Pattern**: Compose reasoning as VLM-as-module with an LLM-as-composer across interpretable stages, using external memory as a first-class connector rather than threading everything through one model.
**Source excerpt**: "VLM-as-module, LLM-as-composer"
**Source trace**: morevqa-modular-reasoning.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH — peer-reviewed CVPR 2024; verbatim abstract captured; official CVPR Open Access entry confirms venue and pages.

---

### TC084: Description Tool Contract
**Pattern**: Give the description tool a contract (script + shot types + camera movements) because descriptions feed everything downstream — a structured description contract makes downstream consumers buildable.
**Source excerpt**: "Description tool contract: script + shot types + camera movements"
**Source trace**: vript-video-is-worth-thousands.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM-HIGH — peer-reviewed NeurIPS 2024 D&B; verbatim excerpts from proceedings + arXiv HTML; full-page webfetch not performed this session (re-verify page-level details on first build use).

---

### TC085: Parameterized Observation With Tool Roles
**Pattern**: Parameterize the observation itself and assign explicit roles to tool calls (scan, focus, stitch), so different calls do different jobs in a scheduled observation over long content.
**Source excerpt**: "Roles in tool call: scan, focus, stitch"
**Source trace**: lenswalk-reason-scheduled-observation.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM — CVPR 2026 posting captured via search excerpts; full PDF not fetched (page details may be truncated; re-verify on first build use).

---

### TC090: Unified Model for Images and Video
**Pattern**: When one tool must judge both single frames and multi-shot output, prefer a unified image+video model over separate encoders so the same representation serves both without swapping, prefer the locally-runnable option over cloud-bound, and select it by benchmark deltas on the actual task rather than by headline claims.
**Source excerpt**: "Unified representation: one model for images AND video"
**Source trace**: video-llava-unified-vision-language.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH — peer-reviewed (EMNLP 2024 main conference); arXiv abstract captured verbatim; official GitHub repository; code released (MIT-licensed implementation, open models).
