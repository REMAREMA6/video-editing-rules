# Tradeoffs — Mental Model

The agent's trade-off reasoning: what to give up to get something else, where the balance lies, what costs are acceptable.

## How to read this file
Each pattern is a trade-off the agent must navigate — a decision about where to accept cost in exchange for benefit. The source trace links back to the material it came from.

---
## Patterns

### T001: Sacrifice from the bottom of the hierarchy
**Pattern**: When competing criteria cannot all be met, sacrifice from the bottom of the hierarchy upward — give up 3-D continuity before planarity, planarity before eye-trace, and never give up emotion before story.
**Source excerpt**: "Sacrifice-from-the-bottom trade-off logic: sacrifice criteria from the bottom up, never give up emotion before story"
**Source trace**: murch-rule-of-six.md
**Ontology concept(s)**: Editing decision priorities — the Rule of Six
**Reliability**: no tag

---
### T002: Segment-level over word-level timestamps
**Pattern**: Choose transcription timestamp granularity deliberately — segment-level rather than word-level (20 ms quantization) — trading finer alignment for a scale-driven, label-light design.
**Source excerpt**: "Timestamp granularity: segment-level, not word-level (20ms quantization); Scale-as-substitute-for-labels (680,000 hours)"
**Source trace**: whisper-speech-recognition.md
**Ontology concept(s)**: Audio / speech perception (what is said, who speaks — Gap 2)
**Reliability**: no tag

---
### T003: Time-vs-quality framing of the goal
**Pattern**: Frame the primary goal as a trade-off — reduce editing time while maintaining quality — and evaluate each modality with its own faceted evaluation method rather than one blended score.
**Source excerpt**: "Priorities as trade-off: reduce time while maintaining quality; Multi-faceted evaluation methodology per modality"
**Source trace**: ai-video-editor-integration.md
**Ontology concept(s)**: Audio / speech perception (what is said, who speaks — Gap 2)
**Reliability**: no tag

---
### T004: On-device resource/quality trade-off
**Pattern**: Make the resource/quality trade-off explicit — small on-device models (~50 Mb) for offline operation — and treat latency as a first-class requirement, not an afterthought.
**Source excerpt**: "Resource/quality trade-off made explicit (50Mb models); Latency as first-class requirement"
**Source trace**: vosk-speech-recognition.md
**Ontology concept(s)**: Audio / speech perception (what is said, who speaks — Gap 2)
**Reliability**: no tag

---
### T005: Tunable post-detection handling
**Pattern**: Treat post-detection handling as a tunable trade-off (full silence vs volume reduction) rather than a fixed output, and use frame-wise granularity as the task definition for arbitrary-length audio.
**Source excerpt**: "Post-detection handling as tunable trade-off (full silence vs volume reduction); Frame-wise granularity as task definition"
**Source trace**: breath-detection-respiro.md
**Ontology concept(s)**: Audio timing / energy / prosody perception (silence, breath, emphasis, tone — Gap 3)
**Reliability**: no tag

---
### T006: Simplest-generality over peak accuracy
**Pattern**: Deliberately value simplest-generality over peak accuracy for deployability, combining feature families (MFCC, chromagram, mel, Tonnetz, spectral contrast) as a representation strategy with incremental refinement.
**Source excerpt**: "Simplest-generality as deliberate valuation (deployability vs peak accuracy); Feature-combination as representation strategy"
**Source trace**: speech-emotion-recognition.md
**Ontology concept(s)**: Audio timing / energy / prosody perception (silence, breath, emphasis, tone — Gap 3)
**Reliability**: no tag

---
### T007: Universal-vs-specialized detectors
**Pattern**: Accept the universal-vs-specialized trade-off consciously — general detectors buy coverage at the cost of accuracy — and match the algorithm to the edit type (cuts/fades/dissolves need different approaches), with post-processing to remove false positives as standard.
**Source excerpt**: "Universal vs specialized detectors trade generality for accuracy; Edit type determines algorithm choice: cuts/fades/dissolves need different approaches"
**Source trace**: shot-boundary-detection-lienhart.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---
### T008: Expressivity without a media payload
**Pattern**: Choose an interchange trade-off that keeps expressivity without carrying a media payload (non-destructive by external media reference), and provide an API + format plus a plugin-adapter architecture rather than native vendor support.
**Source excerpt**: "Interchange-format trade-off: expressivity without media payload; Plugin-adapter architecture over native vendor support"
**Source trace**: opentimelineio-editorial-interchange.md
**Ontology concept(s)**: Shot cataloging & timeline representation (from boundary lists to shot structures — Gap 7)
**Reliability**: no tag

---
### T009: Abrupt-yes, gradual-no scope
**Pattern**: Accept the explicit scope trade-off — abrupt shot changes are promised, gradual ones are not — and adopt the output convention that a boundary marks the start of the new segment.
**Source excerpt**: "Scope trade-off: abrupt yes, gradual not promised; Output convention: boundary = start of new segment"
**Source trace**: google-video-intelligence-shot-change.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6), Shot cataloging & timeline representation (from boundary lists to shot structures — Gap 7)
**Reliability**: no tag

---
### T010: Raw-vs-editorial separation
**Pattern**: Make raw-vs-editorial separation the core design axis (SourceMob vs MasterMob/CompositionMob), terminate the derivation chain with a sentinel value, and enforce one source track per time position.
**Source excerpt**: "Raw-vs-editorial separation as core design axis (SourceMob vs MasterMob/CompositionMob); Single-source-track constraint per time position"
**Source trace**: aaf-advanced-authoring-format.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---
### T011: Generation units are not shot units
**Pattern**: Recognize that generation units are not shot units — 4–7 candidates per clip and >40% of final shots composited from multiple generations ("Frankenstein shots") — so plan for selection/compositing rather than one-shot prompts.
**Source excerpt**: "Generation units are not shot units (4-7 candidates per clip); Multi-generation compositing ("Frankenstein shots", >40% of final shots)"
**Source trace**: invideo-ai-shot-generation.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---
### T012: Metadata/media essence separation
**Pattern**: Separate metadata from media essence — the ALE holds one row per clip as the atomic logging unit while timecode lives in the media, not the ALE — and treat the self-describing format (custom columns) as an extensibility surface.
**Source excerpt**: "Metadata vs media essence separation; One row per clip as atomic logging unit; Timecode lives in media, not ALE"
**Source trace**: pomfort-ale-files.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### T013: Automation vs real economic cost
**Pattern**: Weigh automation against a real economic cost — manual transcription at ~10 EUR/min — with transcript lines becoming edit materials, and recognize the scale challenge ("factor 10") that requires automation.
**Source excerpt**: "Manual transcription cost as economic motivation (~10 EUR/min); Scale challenge ("factor 10") requires automation"
**Source trace**: limecraft-ebu-script-collaboration.md
**Ontology concept(s)**: Audio / speech perception (what is said, who speaks — Gap 2)
**Reliability**: no tag

---
### T014: Overnight batch vs duration cap
**Pattern**: Target overnight batch editing as the ideal workflow, taking story guidance as input for narrative structure while capping automated assembly duration (~40 min).
**Source excerpt**: "Overnight batch editing as ideal workflow; Duration cap on automated assembly (40 min)"
**Source trace**: redshark-eddie-ai-v3-nightshift.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### T015: Verbal call vs written record
**Pattern**: Verbal call and written record are complementary resolution levels — use "print" as the immediate agreement and "circle" as the persistent written record, and still insert safety takes after a printed take to hedge.
**Source excerpt**: "Print = verbal call; circle = written record" / "Printed takes can still be followed by safety takes"
**Source trace**: print-howtofilmschool.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### T016: Measurement definition before comparison
**Pattern**: Fix the measurement definition before comparing — clipping-rate definition changes the measurement's implications, and degradation grows nonlinearly with severity, so state the metric and treat clipping as a scalar severity, not a bit flag.
**Source excerpt**: "Clipping-rate definition matters: different measurements yield different implications" / "Quality degradation is nonlinear with severity"
**Source trace**: clipping-detection-hansen.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### T017: Normalize the taxonomy before aggregating
**Pattern**: Normalize the evaluation taxonomy before aggregating — heterogeneous datasets block comparison, so a shared three-modality taxonomy is the precondition for any cross-study verdict.
**Source excerpt**: "Three-modality taxonomy for performance evaluation" / "Heterogeneous datasets block comparison"
**Source trace**: aqa-surveys-sciencedirect.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### T018: Audio self-sufficiency vs fusion noise
**Pattern**: Do not assume crossing audio with visuals always helps — audio is often self-sufficient and visual cross-context can add noise; budget the fusion asymmetry (visuals need audio more than audio needs visuals).
**Source excerpt**: "Audio often self-sufficient; visual cross-context can add noise" / "Asymmetry: audio does not need visual support as much as visuals need audio"
**Source trace**: avvp-cross-modal-learning-lamba.md
**Ontology concept(s)**: Audio-vs-visual analysis ordering (which stream is primary when analyzing footage — Gap 4)
**Reliability**: no tag

---
### T025: Anchor and demote unverifiable content
**Pattern**: Anchor vocabulary to the material and demote what you cannot verify — "video abstraction" means keyframes + skims, and portions of the source that cannot be verified should be explicitly downgraded in confidence rather than asserted.
**Source excerpt**: "Vocabulary anchoring: 'video abstraction' = keyframes + skims" / "Source-quality validation: unverifiable portions explicitly demoted"
**Source trace**: truong-venkatesh-2007-video-abstraction.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16), Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: LOW (thin capture) — peer-reviewed venue, but the publisher elides the abstract; the file holds verified metadata + one search excerpt only. Treat as a vocabulary anchor, not as verbatim evidence.

---
### T026: Shipped default as accepted trade-off
**Pattern**: Treat a shipped default as an accepted trade-off, not a fact — 1 fps ships because the token math (258 tokens/frame default) forces it; when the default under-serves, escalate to dynamic timeline exploration.
**Source excerpt**: "Shipped default (1 fps) reflects accepted trade-off" / "Budget math: 258 tokens/frame default"
**Source trace**: gemini-video-understanding-1fps.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH — official vendor documentation (primary); page body captured directly. (Markdown source fetch timed out; token numbers also from official-source search excerpts).

---
### T027: Chunk instead of re-sampling on budget exhaustion
**Pattern**: When the budget runs out, chunk instead of re-sampling, and triangulate rate consensus across materials — 1 fps already fixes the earlier sparsity, so the decision is density-relative to the flawed status quo.
**Source excerpt**: "When budget runs out, chunk instead of re-sample" / "Rate-consensus triangulation across materials"
**Source trace**: llava-video-1fps-annotation.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH — peer-reviewed (TMLR per OpenReview listing); full-text PDF captured, quotes verbatim.

---
### T028: Audience-specific stricter thresholds
**Pattern**: Know the enforcement body's thresholds are harder than the recommendation — a broadcaster's spec (e.g. -3 dBTP) can be stricter than the base standard (-1 dBTP EBU) — so check the delivery target's spec, not the generic one, and grade failures by severity.
**Source excerpt**: "Stricter than EBU: -3 dBTP vs -1 dBTP" / "Failures graded by severity"
**Source trace**: clearcast-broadcast-audio-qc-spec.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH — the adopting broadcaster body's own spec document, fetched verbatim (full page body captured).

---
### T029: Detection distinct from restoration
**Pattern**: Keep detection distinct from restoration and evaluate with SDR plus perceptual metrics — clipping has a formal taxonomy, so name the clipping class and pick the evaluation metric for the goal before restoring.
**Source excerpt**: "Clipping has formal taxonomy" / "Distinguish detection from restoration"
**Source trace**: zaviska-audio-declipping-survey.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH — peer-reviewed IEEE journal survey; title/venue/DOI/abstract captured verbatim.

---
### T030: Territory-parameterized loudness gate
**Pattern**: Let the territory decide the target — ATSC A/85 vs EBU R 128 differ, so the loudness gate is parameterized by delivery territory; pair freeze and silence checks in the same combined output QC.
**Source excerpt**: "Territory determines target: ATSC A/85 vs EBU R 128" / "Freeze + silence in combined output QC"
**Source trace**: mediqctool-automated-broadcast-qc.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: MEDIUM — open-source third-party tool; README captured via search excerpt (some excerpts truncated).

---
### T031: Silence threshold as over/under-trim knob
**Pattern**: Run a two-pass detect-then-act loop and dial the silence threshold deliberately — the threshold choice is the control knob that decides over-trimming vs under-trimming.
**Source excerpt**: "Silence threshold choice controls over/under-trimming"
**Source trace**: video-review-os-audio-silence-render-pipeline.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: MEDIUM — open-source third-party pipeline; README captured via search excerpt (some excerpts truncated).

---
### T032: Fast syntax checks vs slower full-signal checks
**Pattern**: Use a rules engine that decode/verifies and reports pass/fail per check, verifying both syntax and signal — the QC is the guard against transcode integrity failure, so both layers must be checked, trading fast syntax checks against slower full-signal checks.
**Source excerpt**: "Rules engine: decode/verify, report pass/fail per check" / "Verify both syntax and signal"
**Source trace**: tektronix-cerify-automated-qc.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH for the quoted wording — official Tektronix documents (brochure, white paper, user-manual preface) captured via websearch excerpts at access time; the "world's first" claim is the vendor's own, independently echoed by M-154's Cerify lineage note.

---
### T033: Production-side guarantees vs output QC
**Pattern**: Verify at frame granularity inside the scheduler and use the job database as the audit log — production-side guarantees are a complement to, not a replacement for, output QC.
**Source excerpt**: "Verify render at frame granularity inside scheduler" / "Production-side guarantees complement output QC"
**Source trace**: qube-render-farm-verification.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: MEDIUM — vendor marketing documentation; the failed-frame retry behaviour is a concrete, checkable product claim, but statements about scale and reliability are self-published.

---
### T034: Freeze-parameter scale
**Pattern**: Treat freeze parameters as an explicit scale trade-off — EBU's 5-frame default vs FFmpeg's 2-second window change what a "freeze" is — so the chosen default must be justified against the material, not accepted implicitly.
**Source excerpt**: extraction-E13.md:26 — "- Default scale is critical trade-off (5 frames vs FFmpeg 2s)"
**Source trace**: ebu-qc-0044b-video-freeze-parameterisation.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH — official EBU QC platform; definitions published under CC-BY 4.0; page fetched directly and verbatim.

---
### T035: Threshold strictness as policy knob
**Pattern**: Treat detection thresholds as a policy knob that trades false positives against false negatives differently per material class, and state which class the chosen strictness is calibrated for.
**Source excerpt**: extraction-E13.md:88 — "- Calibrate threshold strictness to material class"
**Source trace**: comskip-black-frame-commercial-detection.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: MEDIUM — open-source tool documentation, self-published and unversioned; a real deployed implementation with named thresholds, but no formal specification or peer review.

---
### T036: Thresholds as product policy, not science
**Pattern**: Recognise that many "black/freeze" thresholds are product policy rather than scientific truth: the same question has multiple legitimate operationalisations, so the chosen one must be a deliberate product decision.
**Source excerpt**: extraction-E13.md:93 — "- Detection thresholds as product policy, not science"
**Source trace**: autoqc-brightness-black-freeze-thresholds.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: MEDIUM — commercial product documentation (unversioned), captured via search excerpts of the official page at access time; named, tunable thresholds but no specification version or peer review.

---
### T037: Accuracy-vs-cost as design driver
**Pattern**: Make the accuracy-versus-cost trade-off the explicit design driver when picking a UGC quality predictor, rather than defaulting to the most accurate model.
**Source excerpt**: extraction-E14.md:6 — "- Accuracy-vs-cost trade-off as design driver"
**Source trace**: rapique-ugc-vqa.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH — peer-reviewed publication (IEEE OJSP 2021); abstract captured verbatim from the arXiv abs page.

---
### T038: Plausibility vs pixel-matching for super-resolution
**Pattern**: Choose the metric by operation class, and when judging super-resolution results weigh perceptual plausibility against pixel-matching the ground truth as competing goals rather than assuming one objective is right.
**Source excerpt**: extraction-E14.md:124 — "- Plausibility vs pixel-matching for SR"
**Source trace**: aim2024-sr-qa-challenge.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH — peer-reviewed-conference (ECCV workshop) challenge report; key statement captured verbatim at access time.

---
### T039: Automated exhaustive pass, human verdict
**Pattern**: Split the QC workflow so automated tools do the exhaustive pass and the human reserves effort for the verdict, accepting this division of labour as the cost-effective trade-off.
**Source excerpt**: extraction-E15.md:8 — "- Human-vs-automated trade-off: automate exhaustive pass, human for verdict"
**Source trace**: tektronix-scott-qc-workflows.md
**Ontology concept(s)**: Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: MEDIUM-HIGH — industry article by a Tektronix application engineer describing broadcast practice; not a peer-reviewed paper, but a named expert source describing established workflows, captured fully and verbatim.

---
### T040: Model scale vs task fitness
**Pattern**: Trade model scale for task fitness: a small, tuned judge beats a larger frontier model on video understanding, when the smaller judge is trained on the specific judging task.
**Source excerpt**: extraction-E15.md:102 — "- Small tuned judge beats larger frontier judges"
**Source trace**: videojudge-video-understanding-judge.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH-MEDIUM — peer-review-pending preprint (comments: "Work in progress"), but the finding is directly testable; primary source captured.

---
### T041: Cheap deterministic alignment signal
**Pattern**: For alignment specifically, prefer the cheap deterministic yes/no VQA grounding signal over full descriptive judging, accepting the coarser granularity in exchange for low cost and determinism.
**Source excerpt**: extraction-E15.md:142 — "- Cheap alignment signal: yes/no VQA grounding question"
**Source trace**: vqascore-alignment-metric.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH — ECCV 2024, primary source captured.

---
### T042: Two-tier tooling balance
**Pattern**: Balance two tooling tiers — cheap local conversion vs native VLM understanding — and use a hybrid probe-then-escalate strategy so the heavy model is invoked only when the local tier cannot answer.
**Source excerpt**: extraction-E16.md:13 — "- Two-tier tool design: local conversion vs native VLM"
**Source trace**: kitdevua-video-vision-mcp.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM — public community GitHub implementation captured via search crawl; small/unverified project footprint (check maintenance and license on adoption).

---
### T043: Differentiate in a saturated niche
**Pattern**: Recognise that the ffmpeg-over-MCP niche is saturated (4+ servers), so differentiation must come from feature range mapped to pipeline phases rather than from building yet another generic ffmpeg wrapper.
**Source excerpt**: extraction-E16.md:39 — "- ffmpeg-over-MCP idea is saturated (4+ servers)"
**Source trace**: mcp-ffmpeg-ecosystem.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM — search-crawl excerpts; ecosystem entries verified to exist but not fully re-fetched this session (re-verify on adoption).

---
### T044: Pricing drives segmentation
**Pattern**: Let pricing drive where segmentation happens in agentic video understanding — the provider's chunking interface is both prebuilt and negotiable, and cost decides how coarsely you chunk.
**Source excerpt**: extraction-E16.md:48 — "- Pricing drives where segmentation happens"
**Source trace**: gemini-video-understanding-agentic-2026.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH — first-party official documentation, live-crawl captured full page.

---
### T045: Perception budget vs accuracy cost
**Pattern**: Spend perception budget only where needed — don't caption everything upfront — and accept a modest accuracy cost (e.g., +5.7% vs full passes) for a large inference-time saving (18.4%) as worthwhile.
**Source excerpt**: extraction-E16.md:70 — "- Cost numbers: +5.7% accuracy at 18.4% inference time"
**Source trace**: avp-active-video-perception.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH — primary source captured verbatim; preprint (re-verify venue from PDF on first build use).

---
### T046: Text-only reasoner, tools see
**Pattern**: Keep the reasoner text-only and let tools do the seeing — the context-window constraint is the reason to delegate perception to tools rather than push everything into the planning model.
**Source excerpt**: extraction-E16.md:82 — "- Context-window constraint as reason for tools"
**Source trace**: videodeepresearch-text-lrm-toolkit.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM-HIGH — arXiv abs captured via search crawl (full-page webfetch not performed this session); preprint (re-verify on first build use).

---
### T052: Cost/benefit of zero-shot per granularity
**Pattern**: Use a zero-shot interface for re-purposing (coarse local classification) because it is cheap and robust at coarse granularity, but re-check the trade-off at fine granularity where it is known to be unreliable.
**Source excerpt**: extraction-E18.md:7 — "- Cost/benefit calibration: cheap/robust at coarse, unreliable at fine"
**Source trace**: clip-openai-zero-shot-vision.md
**Ontology concept(s)**: Subjective assessment & vision-tool candidates — the self-labeled orphan files (M-199..M-205)
**Reliability**: HIGH — official project repository + official lab research page; model is open-source (MIT) and runnable; citation of the peer-reviewed paper (ICML 2021) confirmed.

---
### T053: Panel size vs cost
**Pattern**: Accept a small panel (tens of viewers and clips) as statistically sufficient when running subjective tests, trading panel size against cost while keeping the comparability caveat that raw scores must be transformed across studies.
**Source excerpt**: extraction-E18.md:35 — "- Scale-setting: tens of viewers and clips sufficient"
**Source trace**: ntia-subjective-testing-standards.md
**Ontology concept(s)**: Subjective assessment & vision-tool candidates — the self-labeled orphan files (M-199..M-205)
**Reliability**: HIGH — US government lab (NTIA/ITS, the nation's telecommunications lab) primary pages; page (a) fetched verbatim in full; paper (b) captured via search excerpts of the official PDF.
