# Priorities — Mental Model

The agent's priority reasoning: what comes first, what matters most, what to do before doing something else.

## How to read this file
Each pattern is a priority rule — something the agent should treat as coming before something else. The source trace links back to the material it came from.

---
## Patterns

### P001: Rule of Six hierarchy
**Pattern**: When a cut must satisfy several criteria at once, rank them by priority rather than treating them as equals — emotion first, then story, then rhythm, then eye-trace, then planarity, then 3-D continuity; never trade a higher criterion for a lower one.
**Source excerpt**: "Priority hierarchy (the Rule of Six): emotion > story > rhythm > eye-trace > planarity > 3-D continuity"
**Source trace**: murch-rule-of-six.md
**Ontology concept(s)**: Editing decision priorities — the Rule of Six
**Reliability**: no tag

---

### P002: Watch before working
**Pattern**: Before choosing an edit point, watch the covered footage and build the model of what was shot — because the edit-point decision (which frame to cut, at which angle) is judged for synchronization, juxtapositional meaning, or emotional-tone support, and those judgments are only decidable against the coverage actually shot; the watch is the prerequisite that makes the cut intentional rather than arbitrary.
**Source excerpt**: "In live action, scenes are usually shot with extensive camera coverage; such an editor must studiously watch the footage covered before working"
**Source trace**: wikipedia-rhythm.md
**Ontology concept(s)**: The watch-before-working principle and the discover-shots capability
**Reliability**: no tag

---

### P003: Dual-objective evaluation
**Pattern**: Hold a dual objective when evaluating an edit: satisfy explicit low-level metrics and high-level global/local goals together; low-level metrics alone can yield a disjointed "hollow video".
**Source excerpt**: "Dual-objective rule: low-level metrics + high-level goals; trade-off warning ("hollow video"): low-level metrics alone produce disjointed shots"
**Source trace**: direct-paper.md
**Ontology concept(s)**: Intent-guided editing and validation (from the DIRECT project)
**Reliability**: no tag

---

### P004: Temporal retrieval as building block
**Pattern**: Make temporal retrieval the priority building block — locate the time ranges first, then edit — rather than attempting edits directly on unindexed long footage.
**Source excerpt**: "Temporal retrieval as priority building block: locate time ranges first, edit later"
**Source trace**: vidi-multimodal.md
**Ontology concept(s)**: The watch-before-working principle and the discover-shots capability
**Reliability**: no tag

---

### P005: Required-before-optional catalog metadata
**Pattern**: Prioritize required vs optional catalog elements within an elements + attributes + controlled-vocabularies model, and verify each schema name against the authoritative source before claiming it exists.
**Source excerpt**: "Required vs optional prioritization; Verify each schema name before claiming it exists"
**Source trace**: pbcore-cataloging-standard.md
**Ontology concept(s)**: Shot cataloging & timeline representation (from boundary lists to shot structures — Gap 7)
**Reliability**: no tag

---

### P006: Human judgment bookends the pipeline
**Pattern**: Keep human judgment as the bookend of the pipeline — reject single-tool magic — and calibrate source authority, treating the ~10 s shot-length cap as an industry-normal fact.
**Source excerpt**: "Human judgment bookends pipeline; Explicit rejection of single-tool magic"
**Source trace**: onwardsearch-ai-video-production-steps.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---

### P007: AI inclusion rule
**Pattern**: Apply an inclusion rule for AI: delegate tasks that are tedious + repeatable + easy to review; keep story intent or subtle performance judgment with humans, and require an isolation stage before generation with a finish stage as artist polish.
**Source excerpt**: "Inclusion rule for AI: tedious + repeatable + easy to review; Creative-vs-mechanical task decomposition"
**Source trace**: armox-ai-video-effects.md
**Ontology concept(s)**: Enforcement prior-art — industry patterns for a mechanical consultation gate (Gap 28 enforcement)
**Reliability**: no tag

---

### P008: Plan the dailies pipeline in pre-production
**Pattern**: Plan the dailies pipeline in pre-production because planning minimizes downstream error, and treat it as a checklist-shaped workflow with named phases and explicit cross-departmental hand-off surfaces.
**Source excerpt**: "Pre-production planning minimizes downstream error; Cross-departmental ownership with explicit hand-off surfaces"
**Source trace**: netflix-dailies-best-practices.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P009: Triage at the earliest point
**Pattern**: Triage at the earliest point — on-set good/NG marking — because the metadata capture point determines downstream efficiency, and share one editing vocabulary (insert/ripple/roll/slip/slide) between field and suite.
**Source excerpt**: "On-set good/NG marking as earliest triage point; Metadata capture point matters for downstream efficiency"
**Source trace**: qtake-on-set-post.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P010: Coverage provides options, not decisions
**Pattern**: Treat coverage as structural surplus that provides options, not decisions (most footage unused); hold shots per the clean-frame principle for edit flexibility, and map "saw fit to print" to "mark as good".
**Source excerpt**: "Coverage provides options, not decisions; "Saw fit to print" maps to "mark as good""
**Source trace**: wikipedia-camera-coverage.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P011: Role-based metadata responsibility
**Pattern**: Assign metadata responsibility by role and rely on the standard slate-to-scene-to-dailies link as shared vocabulary, reading crew structure as pipeline context.
**Source excerpt**: "Role-based metadata responsibility mapping; Slate-to-scene-to-dailies link is standard vocabulary"
**Source trace**: film-industry-terminology-california.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P012: Coverage as editing-freedom metric
**Pattern**: Treat coverage as an editing-freedom metric: the director/cinematographer plan it and the script supervisor records what was actually covered, so pre-production planning determines post-production options.
**Source excerpt**: "Coverage as editing-freedom metric; Pre-production planning determines post-production options"
**Source trace**: yamdu-camera-coverage.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P013: Coverage as prerequisite quality gate
**Pattern**: Treat coverage as a prerequisite quality gate for editing — the master shot plus matching coverage as the basic unit — while keeping capture limitation awareness.
**Source excerpt**: "Coverage as prerequisite for editing (quality gate); Master shot + matching coverage as basic unit"
**Source trace**: filmskills-basic-coverage.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P014: Metadata tagging as human role being automated
**Pattern**: Treat metadata tagging as a human role being automated, with high shooting ratio as the structural cause of workload, motivating multi-language tagging (16 languages).
**Source excerpt**: "Metadata taggers as human role being automated; Shooting ratio as structural cause of workload"
**Source trace**: autotag-springer.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P015: Canonical six-stage pipeline
**Pattern**: Work the canonical six-stage pipeline — Logging → Assembly → Rough → First → Fine → Final — preserving notes at Logging, allowing first assembly to run concurrently with shooting, and using EDL-to-conform as the finishing bridge.
**Source excerpt**: "Canonical six-stage pipeline: Logging → Assembly → Rough → First → Fine → Final; Logging as Stage 1 with notes preserved"
**Source trace**: raindance-6-stages-of-editing.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P016: Coverage gaps surfaced late cost the most
**Pattern**: Treat logging as the assistant-editor domain with dual duties, plan for footage several times longer than the final cut, and prioritize coverage gaps because gaps surfaced late cost the most.
**Source excerpt**: "Coverage gaps surfaced late cost the most; Four-task framing: Logging, Editor's Cut, Director's Cut, Final Cut"
**Source trace**: nyfa-rough-cut-to-final-cut.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P017: Circle as a filter, not a final verdict
**Pattern**: Treat circle/print/NG/HOLD as a triage taxonomy, not a final verdict — circled takes are a filter the editor overlaps with uncircled takes, and each terminal flag routes a different disposition (green = usable, red = stop, HOLD = conditional).
**Source excerpt**: "Circle is a filter, not final decision: editors mix circled/uncircled takes" / "Terminal flag taxonomy: circled/print = green, NG = red, HOLD = conditional"
**Source trace**: circle-takes-prodslate.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### P018: Classify the take's role before editing
**Pattern**: Treat the take as the atomic recording unit and classify its role before editing (Master / Coverage / Safety / Pick-up) — the role determines how a take is prioritized in the edit.
**Source excerpt**: "Take as atomic recording unit" / "Four-type taxonomy: Master, Coverage, Safety, Pick-up"
**Source trace**: studiobinder-takes.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### P019: Build the pipeline around frequent classes
**Pattern**: Encode the real-world priors revealed by class distribution — when Static/Handheld shots dominate in the wild, build the decision pipeline around the frequent classes and treat rare classes as edge cases, not the norm.
**Source excerpt**: "Class distribution reveals real-world priors: Static/Handheld dominate"
**Source trace**: movie-shot-classification-magcil.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### P020: Per-action value before overall quality
**Pattern**: Score per-action value separately from overall quality — because credit assignment across a sequence is the hard problem, isolate the per-action contribution instead of folding everything into one scalar.
**Source excerpt**: "Action Valuation: per-action value distinct from overall quality" / "Credit assignment is a hard problem"
**Source trace**: aqa-surveys-cvprw-action-valuation.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---

### P021: Dialogue as primary review axis
**Pattern**: Organize review around dialogue — the script/sync axis is the primary organizational structure, and comparing takes per line of dialogue is the atomic editorial operation to prioritize.
**Source excerpt**: "Dialogue as primary organizational axis for review" / "Per-line take comparison as atomic editorial operation"
**Source trace**: avid-scriptsync-top-editors.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---

### P025: Economy in keyframe extraction
**Pattern**: Optimize for economy — minimum frames that carry maximum semantics — and follow the ready-made decision map (4-class taxonomy) before reaching for a custom pipeline.
**Source excerpt**: "Economy is the goal: minimum frames for maximum semantics" / "Ready-made decision map: 4-class taxonomy"
**Source trace**: lm-ske-keyframe-extraction-taxonomy.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: MEDIUM

---

### P026: No-dependency baseline and documented-good defaults
**Pattern**: Prefer the no-dependency baseline and the documented-good defaults — default to the tool that needs no dependencies, use documented-good scene thresholds like [8.0, 14.0], and name cost trade-offs (e.g. thumbnail memory) explicitly.
**Source excerpt**: "No-dependency baseline priority" / "Documented-good defaults: scene threshold [8.0, 14.0]"
**Source trace**: ffmpeg-frame-extraction-filters.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH

---

### P027: Defend the sampling rate
**Pattern**: Defend the rate — rates at or below 2 fps cause critical information loss — and prefer compression over dropping frames; make the cost explicit and keep an escape hatch.
**Source excerpt**: "Rate must be defended: ≤2 fps causes critical information loss" / "Compression instead of dropping frames"
**Source trace**: f16-16fps-high-frame-rate-video-llm.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH

---

### P028: Curation beats brute-force context
**Pattern**: Curate beats brute-force context — 32K curated tokens beat 700K raw — and let the model request its own frames at inference time; curation is an inference-time-only priority, not a training investment.
**Source excerpt**: "Curate beats brute-force context: 32K curated > 700K raw" / "Inference-time-only priority"
**Source trace**: temporal-cot-frame-curation.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: MEDIUM

---

### P029: Loudness normalization over peak normalization
**Pattern**: Normalize loudness, not peaks — loudness normalization is the priority over peak normalization, and the validation is to measure the actual file against the target.
**Source excerpt**: "Priority: loudness normalisation over peak normalisation" / "Trust validation: measure on actual file, compare against target"
**Source trace**: ebu-r128-loudness-normalisation.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH

---

### P030: SIG/BAK/OVRL decomposition
**Pattern**: Decompose audio quality into SIG / BAK / OVRL — separating distortion from noise from overall lets the QC action target the actual defective dimension; the non-intrusive metric outperforms across domains.
**Source excerpt**: "SIG/BAK/OVRL decomposition: separate distortion from noise from overall"
**Source trace**: dnsmos-non-intrusive-speech-quality-metric.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH

---

### P031: Filler-word removal distinct from silence detection, reversible
**Pattern**: Treat filler-word removal as a distinct operation from silence detection, and require reversibility — the workflow must be auditable via cut lists, so every automated decision stays undoable.
**Source excerpt**: "Filler-word removal distinct from silence detection" / "Reversible, auditable workflow with cut lists"
**Source trace**: auphonic-automated-audio-post-production-service.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: MEDIUM

---

### P032: Layered output validation with named sign-off
**Pattern**: Layer the validation — automated compliance + measurements + human eyeball + report — and attach a named sign-off owner plus a report artifact to every delivery.
**Source excerpt**: "Layered output validation: automated compliance + measurements + human eyeball + report" / "Named sign-off owner"
**Source trace**: dpp-quality-control-guidelines.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH

---

### P033: Source plan as machine-readable artifact
**Pattern**: Treat the source plan as a machine-readable artifact (CPL) and validate a single version of the finished composition as the unit of validation — open implementations are what make independent validation tooling possible.
**Source excerpt**: "Source plan as machine-readable artifact (CPL)" / "Unit of validation: single version of finished composition"
**Source trace**: netflix-photon-imf-validation.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH

---

### P034: Programmatic probe as first validation filter
**Pattern**: Run a programmatic probe as the first validation filter — frame count is a first-class query and standard machine-readable output makes the probe the cheap, universal first gate.
**Source excerpt**: "Programmatic probe as first validation filter" / "Frame count as first-class query"
**Source trace**: ffprobe-stream-probing.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH

---

### P035: Mechanism attribution precedes the defect verdict
**Pattern**: Attribute runs of repeated frames to a mechanism (e.g., capture-time duplication vs raw drop) before labelling the run a defect — mechanism attribution precedes the defect verdict.
**Source excerpt**: extraction-E13.md:49 — "- Attribute repeated-frame runs to mechanism before calling defect"
**Source trace**: ntia-dropped-frame-nr-rr-metric.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH

---

### P036: Prove exactly, detect heuristically
**Pattern**: Split the verification goal the way the evidence allows: prove equality exactly where the signal supports it, and detect manipulation heuristically where it does not — never promise exact proof for a heuristic question.
**Source excerpt**: extraction-E13.md:64 — "- Prove equality exactly, detect manipulation heuristically"
**Source trace**: swgde-best-practices-digital-video-authentication.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH

---

### P037: Structural comparison over pixel difference
**Pattern**: Given a full reference, prioritise structural comparison over raw pixel difference when judging quality — pixel-distance metrics misjudge structure-preserving changes.
**Source excerpt**: extraction-E14.md:22 — "- Reference-choice priority: structural comparison over pixel difference"
**Source trace**: ssim-structural-similarity.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---

### P038: Economics of scale justify metrics
**Pattern**: Justify metric investment by the economics of scale (human review does not scale), then accept a de-facto standard even where it is known-wrong, as the price of comparability.
**Source excerpt**: extraction-E14.md:42 — "- Why metrics exist: economics (human review doesn't scale)"
**Source trace**: netflix-vmaf-techblog.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---

### P039: Standards-embedded credibility
**Pattern**: Anchor credibility in an external standard by embedding the metric's method in it and disclosing known limitations, so the metric carries the standard's authority rather than its own claims.
**Source excerpt**: extraction-E14.md:64 — "- Standards-embedding as credibility strategy"
**Source trace**: ntia-vqm.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH for the models themselves (federal standards-embedded measurement paradigm, ANSI/ITU-recognized), MEDIUM for the manual text quoted here (captured via indexed excerpts of the PDFs, which could not be downloaded cleanly at access time; the web-page quotes are verbatim)

---

### P040: Scenario-based model selection
**Pattern**: Select the quality model per scenario (1080p vs phone vs 4K) using a scenario-based matrix — no one model best fits every delivery target, so model choice is a real decision to make and record.
**Source excerpt**: extraction-E14.md:92 — "- Scenario-based model selection matrix"
**Source trace**: ffmpeg-quality-metrics-slhck.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH for the tool's own README (captured verbatim at access time); tool-level reliability is MEDIUM-HIGH

---

### P041: Never re-encode from an already-encoded file
**Pattern**: Model generation as a quality ceiling: treat the first encode of a master as best quality and prioritise never re-encoding from an already-encoded file, because each generation costs visible quality.
**Source excerpt**: extraction-E14.md:118 — "- Never re-encode from already-encoded file"
**Source trace**: hevc-transcoding-quality-loss.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---

### P042: Deliver from the highest-quality master
**Pattern**: Guard content quality at the source by prioritising delivery from the highest-quality master — QC can only protect what the master contains, so master quality is the first priority.
**Source excerpt**: extraction-E15.md:18 — "- Content-quality guard: deliver from highest quality master"
**Source trace**: google-movies-tv-qc-standards.md
**Ontology concept(s)**: Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: HIGH

---

### P043: QC as a catalogue of named, parameterized checks
**Pattern**: Standardise QC as a catalogue of named, parameterized checks and treat the report as a first-class artifact with a defined schema — unnamed ad-hoc checks cannot be compared across runs.
**Source excerpt**: extraction-E15.md:37 — "- Standardize QC as catalogue of named, parameterized checks"
**Source trace**: ebu-tech-3363-qc-test-definitions.md
**Ontology concept(s)**: Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: HIGH

---

### P045: Resource allocation follows the review signal
**Pattern**: Spend detection effort at cut/transition moments and relax it on static shots — the review signal concentrates at transitions, so resource allocation should follow the signal.
**Source excerpt**: extraction-E15.md:67 — "- Dense checking at transitions, lighter on static shots"
**Source trace**: learning-where-to-cut-huang.md
**Ontology concept(s)**: Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: HIGH

---

### P046: Conditioning materials over model size
**Pattern**: Privilege rubric conditioning over raw model size when building an evaluator — conditioning materials contribute more to verdict quality than swapping in a larger model.
**Source excerpt**: extraction-E15.md:96 — "- Conditioning materials matter more than model size"
**Source trace**: prometheus-rubric-evaluator.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---

### P047: Three-dimension rubric for edited video
**Pattern**: Judge edited video on a three-dimension rubric (quality, alignment, structural consistency) and integrate spatial with temporal features, so the verdict covers what an edit must preserve rather than a single aspect.
**Source excerpt**: extraction-E15.md:135 — "- Three-dimension rubric: quality, alignment, structural consistency"
**Source trace**: tdve-assessor-video-editing-qa.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---

### P048: Description sets the quality ceiling
**Pattern**: Treat the description stage as the ceiling for everything downstream: a specialist describer that feeds parsing means downstream judge quality cannot exceed what the description captured, so description quality is the priority.
**Source excerpt**: extraction-E15.md:150 — "- Description sets quality ceiling for downstream judge"
**Source trace**: tarsier2-video-description.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---

### P049: Structured diagnostic verdicts beat single scores
**Pattern**: Emit structured diagnostic verdicts (per-dimension findings) instead of a single score, so the evaluator reports what failed where — a lone number hides the diagnosable structure of the result.
**Source excerpt**: extraction-E15.md:170 — "- Structured diagnostic verdicts beat single scores"
**Source trace**: directorbench-multi-agent-eval.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH-MEDIUM

---

### P050: Validator as loop, not gate
**Pattern**: Treat the validator as a loop that wraps the editing process, not a one-shot gate, and document the failure mode of rigid constraints so later implementations do not repeat it.
**Source excerpt**: extraction-E15.md:177 — "- Validator is loop, not gate"
**Source trace**: direct-claw-implementation.md
**Ontology concept(s)**: Intent-guided editing and validation (from the DIRECT project)
**Reliability**: HIGH

---

### P053: Location before answer for long video
**Pattern**: For long video, get the location before the answer — ground "where" first, then answer — and expose it as a single "where + what" tool-call contract rather than two disconnected calls.
**Source excerpt**: extraction-E16.md:144 — "- Location-before-answer for long video"
**Source trace**: groundvqa-temporal-grounding.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM

---

### P059: Multi-level granularity matching the question
**Pattern**: Ask for analysis at multiple granularities — segment, shot, frame — so the level of answer matches the question, accepting managed-service constraints in exchange for the multi-level interface.
**Source excerpt**: extraction-E18.md:13 — "- Multi-level granularity: segment → shot → frame"
**Source trace**: google-video-intelligence-vision-api.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH

---

### P060: Subject-side engineering as first-class decision
**Pattern**: Engineer the subject side (viewers, instruction, task environment) as a first-class decision rather than an afterthought — the quality of subjective measurement depends on subject-side design.
**Source excerpt**: extraction-E18.md:28 — "- Subject-side engineering as first-class decision"
**Source trace**: itu-t-p910-subjective-assessment-multimedia.md
**Ontology concept(s)**: Subjective assessment & vision-tool candidates — the self-labeled orphan files (M-199..M-205)
**Reliability**: HIGH

---

### P061: Fresh-eyes review as structural necessity
**Pattern**: Prioritise fresh-eyes review as a structural necessity, weigh patterns over single incidents, and balance editorial authority so feedback informs but never overrules the edit decision.
**Source excerpt**: extraction-E18.md:41 — "- Fresh-eyes principle as structural necessity"
**Source trace**: test-screening-practice.md
**Ontology concept(s)**: Subjective assessment & vision-tool candidates — the self-labeled orphan files (M-199..M-205)
**Reliability**: MEDIUM
