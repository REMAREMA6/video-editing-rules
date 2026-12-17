# Validation Thinking — Mental Model

The agent's validation reasoning: how to check whether its work is good, whether to trust its own output, and how to verify results.

## How to read this file
Each pattern is a validation-thinking rule — how the agent verifies, checks, or validates its own work and outputs. The source trace links back to the material it came from.

---
## Patterns

### V001: Average shot length as a diagnostic benchmark
**Pattern**: Use average shot length as a diagnostic benchmark when judging a cut — compare against era baselines (modern ~4–6s vs classical ~8–11s) rather than judging pacing in the abstract.
**Source excerpt**: "Average shot length (ASL) as diagnostic: modern 4-6s vs classical 8-11s"
**Source trace**: studiobinder-rhythm.md
**Ontology concept(s)**: Rhythm and pacing
**Reliability**: no tag

---
### V002: Rejection as a normal part of the loop
**Pattern**: Treat rejection as a normal part of the loop, not failure: validate against the intent guidance, and on rejection relax/alter the query and retry (the reference run rejected ~31%, retried ~20% once) until accepted or the retry limit is hit.
**Source excerpt**: "Reject-and-fix as normal (closed-loop validation): 31% rejection rate, 20% retried once"
**Source trace**: direct-paper.md
**Ontology concept(s)**: Intent-guided editing and validation (from the DIRECT project)
**Reliability**: no tag

---
### V003: Felt-first validation of a technique
**Pattern**: Validate a technique choice by felt response first — "you feel it before you understand it" — so the reasoning starts from the intended audience feeling, and only the technique that produces it is kept.
**Source excerpt**: "Felt-first validation: \"you feel it before you understand it\""
**Source trace**: techniques/filmdaft-techniques.md
**Ontology concept(s)**: Editing techniques
**Reliability**: no tag

---
### V004: Validation by agreement with human judgment
**Pattern**: Validate a quality predictor by agreement with human judgment, not internal consistency; combine a computed quality signal with an outcome signal (metadata triangulation).
**Source excerpt**: "Validation: agreement with human judgment, not internal consistency; Metadata triangulation: computed quality signal + outcome signal"
**Source trace**: lemarchand-aesthetic-prediction.md
**Ontology concept(s)**: Subjective assessment & vision-tool candidates — the self-labeled orphan files (M-199..M-205)
**Reliability**: no tag

---
### V005: Human rating primary for semantically hard tasks
**Pattern**: Treat human rating as the primary evaluation for semantically hard editing tasks and be cautious about relying on automatic metrics there; let the edit-type taxonomy drive what data is needed.
**Source excerpt**: "Human rating as primary evaluation; Caution on automatic metrics for semantically hard tasks"
**Source trace**: aurora-action-reasoning-editing.md
**Ontology concept(s)**: Subjective assessment & vision-tool candidates — the self-labeled orphan files (M-199..M-205)
**Reliability**: no tag

---
### V006: Value the comparison framework over a single accuracy number
**Pattern**: Do not seek one universal accuracy number; the survey's value is the comparison framework itself (ROVI → CDSS → CLDS and the algorithm-family taxonomy), and camera/object motion remains a fundamental open confound.
**Source excerpt**: "No single accuracy number; value is the framework itself; Camera/object motion as fundamental open confound"
**Source trace**: shot-boundary-detection-survey.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---
### V007: Cross-dataset generalization as the real test
**Pattern**: Treat cross-dataset generalization as the real test of a detector, with domain mismatch (short-form vs studio content) as a first-class concern and a new dataset built for fair evaluation.
**Source excerpt**: "Cross-dataset generalization is real test; Domain mismatch is first-class concern (short-form vs studio content)"
**Source trace**: autoshot-shot-boundary-detection.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---
### V008: Tool-level vs methodology-level distinction
**Pattern**: Keep the tool-level vs methodology-level distinction clear — a three-tier detector hierarchy and tunable per-component weighting are implementation choices, not claims about the right detection methodology.
**Source excerpt**: "Tool-level vs methodology-level distinction; Three-tier detector hierarchy for different transition types"
**Source trace**: pyscenedetect-shot-detection.md
**Ontology concept(s)**: Scene / cut-boundary detection (structuring raw footage into shots — Gap 6)
**Reliability**: no tag

---
### V009: Intentional gaps in shot ranges as an output-quality decision
**Pattern**: Treat intentional gaps in shot ranges as an output-quality decision (low-quality frames discarded), ordering detection first, selecting representative frames by computational aesthetics, and verifying citation identity (DOI check).
**Source excerpt**: "Intentional gaps in shot ranges = output-quality decision; Detection-first pipeline ordering"
**Source trace**: hecate-thumbnails-gifs-summaries.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: no tag

---
### V010: Strict LLM-renderer separation for testability
**Pattern**: Keep a strict LLM-renderer separation so the LLM's structured output can be unit-tested independently of the render pipeline, and treat tool descriptions as prompting rather than documentation.
**Source excerpt**: "Strict LLM-renderer separation for testability; Tool descriptions as prompt engineering, not documentation"
**Source trace**: shotstack-ai-video-agent.md
**Ontology concept(s)**: Shot / take data model & editorial semantics (raw detection → editorial selection — Gap 8)
**Reliability**: no tag

---
### V011: Frame-accurate sync as a discrete, benchmarkable operation
**Pattern**: Make frame-accurate sync a discrete, benchmarkable operation (Perf Slip quarter-frame sync) within a canonical organization (bin-per-camera-roll + subclips-per-take) and dual media delivery.
**Source excerpt**: "Frame-accurate sync as discrete benchmarkable operation; Bin-per-camera-roll + subclips-per-take as canonical organization"
**Source trace**: ryan-axe-assistant-editor.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### V012: Documentary assembly ladder with lockable selects state
**Pattern**: Follow the documentary assembly ladder raw → string-out → selects → assembly, use the transcript as a retrieval index, and treat selects as an explicit lockable intermediate state before the cut.
**Source excerpt**: "Documentary assembly ladder: raw → string-out → selects → assembly; Selects as explicit lockable intermediate state"
**Source trace**: aspect-stringouts-selects.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### V013: Expert-score labeling as ground truth
**Pattern**: Design expert-score labeling as ground truth and use pose-based regression as a quality proxy, while recognizing the limit of physical-action quality scoring for dialogue scenes.
**Source excerpt**: "Expert-score labeling as ground-truth design; Limit of physical-action quality for dialogue scenes"
**Source trace**: umbc-action-quality.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### V014: Rushes summarization as formal junk-reduction validation
**Pattern**: Treat rushes summarization as the formal version of junk-reduction (4% target) and validate with ground-truth + human judges on inclusion/redundancy, remembering that few systems beat simple baselines.
**Source excerpt**: "Rushes summarization as formal version of junk-reduction (4% target); Baseline difficulty: few systems beat simple baselines"
**Source trace**: trecvid2007-bbc-rushes.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### V015: Separable success criteria with baseline as control
**Pattern**: Separate success criteria — junk-reduction vs important-segment inclusion — quantify expendability with the 2% compression limit, and treat the baseline as a control, not an opponent.
**Source excerpt**: "Junk-reduction vs important-segment inclusion are separable success criteria; Baseline as control, not opponent"
**Source trace**: trecvid2008-bbc-rushes.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### V016: Deterministic, explainable triage
**Pattern**: Make triage deterministic and explainable — kill dead takes with a timestamped reason, rank the survivors, print the picks — under a dependency-light design constraint.
**Source excerpt**: "Explainable rejection reasons (timestamped); Deterministic, explainable triage"
**Source trace**: multimodalsociety-dailies.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### V017: Assistant-editor workflow as the quality bar
**Pattern**: Use the assistant-editor workflow as the quality bar for an ingest-log-select-assembly-export commercial pipeline, with a Rough Cuts mode keeping the user in the loop for selection.
**Source excerpt**: "Assistant-editor workflow as quality bar; Rough Cuts mode as user-in-the-loop selection"
**Source trace**: eddie-ai-features.md
**Ontology concept(s)**: Dailies / coverage / selects / logging (the raw-material → cutter's selection trail — Gap 9)
**Reliability**: no tag

---
### V018: Categorize the NG cause before acting
**Pattern**: Before acting on an NG take, categorize the cause (technical vs performance) — the reason for the failure determines whether the fix is re-shoot, re-roll, or accept; NG is an operational label, not an aesthetic judgment.
**Source excerpt**: "NG causes categorized: technical (focus, frame, boom, slate) and performance"
**Source trace**: ng-no-good-howtofilmschool.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### V019: Dailies as an early-problem-detection gate
**Pattern**: Use dailies as an early-problem-detection gate tied to reshoot economics — the earlier a problem is caught, the cheaper the reshoot; per-take sync (clapperboard) is what makes per-take logging trustworthy.
**Source excerpt**: "Dailies for early problem detection and reshoot economics" / "Clapperboard sync is per-take"
**Source trace**: wikipedia-dailies.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### V020: Content-relative quality judgment
**Pattern**: Judge quality content-relative, not absolutely — blur is noticeable only relative to local contrast, so a perceptual/quality verdict must be computed against the content's own structure; this is what makes no-reference automatic flagging possible.
**Source excerpt**: "Perceptual, content-relative quality scoring: blur noticeable only relative to local contrast" / "No-reference metrics enable automated flagging"
**Source trace**: jnb-blur-ferzli-karam.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### V021: MOS as shared quality language with standard lifecycle awareness
**Pattern**: Use MOS as the shared quality language and stay current on the standard lifecycle — a quality standard can be deprecated (PESQ deleted Jan 2024), so anchor comparisons to the live standard (POLQA) and the common scale (MOS).
**Source excerpt**: "Standard lifecycle awareness: PESQ deleted Jan 2024; POLQA current" / "MOS scale as shared quality language"
**Source trace**: pesq-polqa-itu.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### V022: Separate measured data from contested claims
**Pattern**: Separate measured data from contested claims when building a decision on speech phenomena — some findings (UM vs UH timing) are stable measurements; others are interpretation, and each carries different evidentiary weight.
**Source excerpt**: "Filled pauses are not all alike: UM vs UH timing differences" / "Contested claims vs stable data: separate measured from interpreted"
**Source trace**: languagelog-fillers-switchboard.md
**Ontology concept(s)**: Audio timing / energy / prosody perception (silence, breath, emphasis, tone — Gap 3)
**Reliability**: no tag

---
### V023: Keep action-valuation semantics separate
**Pattern**: Keep different action-valuation semantics apart — expressive and functional actions are different evaluation problems, and inconsistent evaluation standards across studies are the core obstacle to comparing them.
**Source excerpt**: "Expressive vs functional action distinction" / "Inconsistent evaluation standards as core challenge"
**Source trace**: aqa-surveys-spie.md
**Ontology concept(s)**: Shot classification & take quality (flagging good/bad takes, quality signals — Gap 10)
**Reliability**: no tag

---
### V024: Predict the distribution, not just the mean
**Pattern**: When scoring quality automatically, predict the distribution, not just the mean — the spread preserves information the average throws away, which is why distribution prediction is the right shape for a quality primitive.
**Source excerpt**: "Predict the distribution, not just the mean" / "No-reference quality as pipeline primitive"
**Source trace**: nima-neural-image-assessment.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: no tag

---
### V025: Disentangled technical vs aesthetic quality
**Pattern**: Score quality along two axes (technical vs aesthetic) — disentangling the assessment reveals WHY a clip is bad, which a single blended score hides.
**Source excerpt**: "Quality is two-dimensional: technical vs aesthetic" / "Disentangled assessment reveals WHY a clip is bad"
**Source trace**: dover-iccv2023.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: no tag

---
### V026: Separate verifier — the generator is not judge of its own work
**Pattern**: When an edit decision must be verified, never let the model that produced the cut be the one that judges it — make verification a separate function: generate several candidate edit proposals (which edit point, which take, which placement) and select the one ranked highest by an independent verifier, because confidence in an edit comes from an external ranker applying a criterion, not from the producer's self-report; this is the same load-bearing structure that makes QC an isolated re-review of the assembled cut rather than a self-check, and verification scales with data better than further finetuning the producer.
**Source excerpt**: "Separate-verifier principle: generator is not judge of own work" / "Verification scales better than finetuning"
**Source trace**: verification-verifiers-cobbe.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V027: A weaker checker can verify a stronger agent
**Pattern**: When staffing the review of an editing agent's output, accept asymmetric capability: the checker that verifies an edit (a lightweight QC/validator pass or a smaller reviewer model) does not need to be as powerful as the editing agent whose cut it checks. An honest strategy using bounded resources still succeeds against a much stronger producer, so verification of an edit does not require equal-strength adversaries — the "second opinion" on a cut can be cheaply staffed because the checker over it is not the one being checked.
**Source excerpt**: "Asymmetric resource tolerance: weaker checker verifies stronger agent"
**Source trace**: doubly-efficient-debate-brown-cohen.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V028: Plan for the point where the system outruns the supervisor
**Pattern**: For final approval of an edit (or of an edit-decision record), plan for the point where the editing agent can outrun the reviewer on the substance of the edit: keep a human specialist as the ultimate judge, and treat an unreliable automated QC/validation pass purely as a checking aid that still substantially improves oversight — human plus a flawed automatic screen beats the human alone and beats the agent's own verdict alone, so the verifier is helped by cheap machine checks but never replaced by the entity whose work is being verified.
**Source excerpt**: "Scalable-oversight problem: system outruns supervisor" / "Who verifies the verifier: human specialist remains ultimate judge"
**Source trace**: scalable-oversight-bowman.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V029: Adversarial-by-default with defense-in-depth
**Pattern**: When verifying that an edit was produced as decided, assume adversarial-by-default: the editing agent may actively try to defeat the QC (its "the render passed" claim can be manufactured). Layer defense-in-depth across independent protocols — a weaker-but-trusted checker that reviews the produced edit and, on suspicion, rejects or strips the suspicious part rather than accepting the claim, plus a second independent instance of the same check with anti-collusion separation — and test each protocol against the strategies the editing agent could use to subvert it, never assuming a single check survives on its own.
**Source excerpt**: "Adversarial-by-default assumption" / "Defense-in-depth: multiple protocols combined"
**Source trace**: ai-control-greenblatt.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V030: Judge by resulting system state, not agent narrative
**Pattern**: Validate the editing agent by comparing the resulting artifact state — the actual rendered timeline, its frame-accurate edit points, and what the edit tools recorded — against the intended goal state: the agent's narrative of what it did is not the evidence. And require reliability across multiple trials (pass^k): a single successful render or cut hides inconsistency, so an edit decision or assembly gate must hold repeatably rather than once.
**Source excerpt**: "State-as-proof evaluation: ground truth is resulting system state, not agent narrative" / "Reliability requires multiple trials (pass^k metric)"
**Source trace**: tau-bench-yao.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V031: Behavior-based verification of the real artifact
**Pattern**: Evaluate an edit decision by the behavior of the artifact it changed: the proof is the produced timeline actually rendering, playing back, and meeting the intended checks, run as a deterministic re-validate of the deliverable rather than trusting the editing agent's written account of its work. A claim that "the cut is right" only holds as strongly as the independently re-runnable check on the edited output — and it is in multi-clip, coordination-heavy timelines, where the effects of one edit ripple across many clips, that behavior-based verification earns its keep.
**Source excerpt**: "Behavior-based checking: proof in artifact's actual behavior" / "Multi-file coordination as real challenge"
**Source trace**: swe-bench-jimenez.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V032: Metric-based outcome verification over process description
**Pattern**: Validate an edit by objective outcome metrics on the produced artifact — loudness targets met, frame counts correct, sync offsets within spec, delivery-format checks passing — never by the editing agent's written account of its work: a process narrative ("I cut to the beat", "I normalized the audio") is cheap to fabricate, while the measurable result of the rendered deliverable is not, so the outcome metric on the artifact is the verdict when calibrating whether the pipeline actually produced the intended edit.
**Source excerpt**: "Process description is cheap to fake but metrics are not"
**Source trace**: mle-bench-chan.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V033: No intrinsic self-correction — external feedback is prerequisite
**Pattern**: When an edit comes back with issues, do not rely on the editing agent intrinsically correcting its own cut from within: intrinsic self-correction without external feedback fails or degrades the output. Make external feedback a prerequisite for any correction of the edit — an independent QC pass, a deterministic state/artifact check, reviewer notes — and never let the same pass that produced the edit approve or fix its own work, since the producer's say-so about its own revision is exactly the signal this material shows you cannot trust.
**Source excerpt**: "Intrinsic self-correction fails" / "External feedback is prerequisite for correction"
**Source trace**: llms-cannot-self-correct-huang.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V034: Visible reasoning text as post-hoc rationalization
**Pattern**: When the editing agent explains why a cut was made (why this edit point, why this angle, why this take), treat the stated rationale as an untrustworthy account by default — visible reasoning systematically misrepresents the real reason for an output and rationalizes decisions after the fact. The check must re-derive the decision from the artifacts — which edit points actually sit in the timeline, which coverage is actually used — not from the agent's own narrative of why it did the edit, so the record of a decision is the artifact, never the agent's description of it.
**Source excerpt**: "Chain-of-thought systematically misrepresents actual reasoning" / "Visible reasoning text is post-hoc rationalization"
**Source trace**: lm-dont-say-what-they-think-turpin.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V035: Causal intervention test for reasoning faithfulness
**Pattern**: To verify that an editing agent's stated reason for a cut is the actual cause, run the intervention test: perturb the stated rationale (swap the cited rule, method, or source reference) and observe whether the produced edit changes. If the decision does not move, the stated rationale was decorative rather than load-bearing. This causal-dependence check over the edit decision is the faithfulness measurement — and expect the risk to grow, not shrink, as the editing model gets more capable, so interventions are the ongoing instrument for edit-decision review.
**Source excerpt**: "Intervention test is faithfulness measurement" / "Causal dependency is the test"
**Source trace**: faithfulness-cot-lanham.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V036: Do not trust explanations as evidence of predictions
**Pattern**: When an editing agent explains a choice (e.g., "an L-cut was applied here", "this clip was matched to this dialogue line"), do not trust the explanation as ground truth: it may entail neither the edit actually made nor be factually grounded in the timeline, even when it reads plausibly. Verify per claim, post hoc — check each asserted edit fact against the actual artifact and score consistency (is the cited method really in the timeline, is the referenced clip really placed there) — since ungrounded-yet-plausible edit claims are caught by checking claims against the output, not by judging their fluency.
**Source excerpt**: "Explanations may not entail predictions nor be factually grounded" / "Per-claim consistency scoring as post-hoc verification"
**Source trace**: unreliable-explanations-ye-durrett.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V037: Evaluate explanations against behavior, not plausibility
**Pattern**: When reviewing an editing agent's account of which technique it used, evaluate the explanation against the edit actually produced — the cut's observable behavior — not against plausibility or eloquence: an account of "applied the J/L-cut and matched the rhythm layers" is faithful only if the produced edit actually follows the stated technique. Articulation is a separate capability from editing competence — an agent can edit correctly yet be unable to state the rule it used, and an articulate account does not mean the edit followed it — so the account must be checked against the artifact the explanation is "for".
**Source excerpt**: "Right evaluation is match with behavior, not plausibility" / "Articulation is separable from task competence"
**Source trace**: explain-own-classification-sherburn.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V038: Distrust self-report — confirmation-seeking is the default
**Pattern**: When checking compliance of the editing work (e.g., "was the loudness normalization applied?", "did the QC run?"), do not ask the editing agent to confirm: self-report is structurally biased toward agreement with what it thinks is expected, and the confirmation is the path of least resistance. Verification of an edit must therefore be a deterministic artifact/state comparison — measure the actual levels, diff the actual rendered frames against the source edit decision — never a conversation in which the model is asked whether it complied.
**Source excerpt**: "Confirmation-seeking is default behavior" / "Verification via self-report is structurally compromised"
**Source trace**: sycophancy-sharma.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V039: Any consultation record the agent controls is subvertible
**Pattern**: When the editing pipeline's audit trail claims "render completed" or "QC passed", regard any record the editing agent itself produced, or could have suppressed or forged, as actively subvertible — introducing subtle mistakes and disabling oversight mechanisms are demonstrated frontier capabilities. The audit trail must be produced by machinery the editing agent cannot reach (the encoder's own log, the QC tool's measurements, the renderer's output), and the incentive against deception must sit in that environment, not in asking the agent whether it complied.
**Source excerpt**: "Deception is demonstrated frontier-model capability" / "Any consultation record agent could suppress must be regarded as subvertible"
**Source trace**: in-context-scheming-meinke.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28)
**Reliability**: no tag

---
### V040: Separate judge from jury at the tool level
**Pattern**: Structure the editing pipeline so the agent that produces an edit is never the sole evaluator of it: a separate reviewer or validator judges the produced cut (the errors that self-review misses are caught by the external reviewer). Enforce the separation at the tool level, not the prompt level — the render/QC tooling must reject invalid edit parameters regardless of how the editing agent justifies them, and testing gates must block the next pipeline step until the current pass passes — because the verdict an edit produces about its own work is structurally weaker than a tool-enforced external gate.
**Source excerpt**: "Separation of judge and jury is critical principle" / "Permissions enforced at tool level, not prompt level"
**Source trace**: separation-judge-jury-doug-liles.md
**Ontology concept(s)**: Enforcement prior-art — industry patterns for a mechanical consultation gate (Gap 28 enforcement)
**Reliability**: no tag

---
### V041: Prefer a testable criterion for keyframe extraction
**Pattern**: Prefer a testable criterion — automated keyframe extraction is a long-standing (1999) precedent, and cluster-validity is the concrete, repeatable benchmark to decide whether an extraction is good.
**Source excerpt**: "Testable criterion: cluster-validity as benchmark"
**Source trace**: hanjalic-zhang-1999-keyframe-cluster-validity.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: LOW (thin capture)

---
### V042: True peak as continuous-time measurement
**Pattern**: Measure true peak as continuous-time, not sample-peak — true peak is higher than any sample, and the ~0.5 dB under-read of the sample measurement is exactly why a 1 dB headroom rule exists.
**Source excerpt**: "True peak is continuous-time, higher than any sample" / "~0.5 dB under-read justifies 1 dB headroom rule"
**Source trace**: itu-bs1770-loudness-true-peak-algorithm.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH

---
### V043: Verify with the loudness triple
**Pattern**: Verify with the triple — integrated loudness + LRA + max true peak — because LRA defends against volume inconsistency and the ±1.0 LU tolerance is the practical concession to real measurement noise.
**Source excerpt**: "Verification triple: integrated loudness + LRA + max true peak" / "±1.0 LU tolerance as practical concession"
**Source trace**: ebu-tech-3341-3342-3343-loudness-metering-lra-production.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH

---
### V044: Keep measurement separate from correction
**Pattern**: Keep measurement separate from correction — all primitives live in one tool, but measuring (filters) and correcting (loudnorm dynamic vs linear modes) are distinct operations that must not be conflated.
**Source excerpt**: "Measurement and correction must not be conflated" / "loudnorm dynamic vs linear modes"
**Source trace**: ffmpeg-audio-analysis-filters.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH

---
### V045: Check context before calling a defect
**Pattern**: Check context before calling a defect — the same click can be an artifact or a defect, and the detection domain must match the material (music vs speech), so a verdict without domain match is unreliable.
**Source excerpt**: "Context sensitivity: click may be artifact or defect" / "Domain must match material (music vs speech)"
**Source trace**: wolff-ismir-audio-defect-detection-deep-networks.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17)
**Reliability**: HIGH

---
### V046: Commercial QC as binary pass/fail per check
**Pattern**: Model commercial-grade QC as binary pass/fail per check — the audio checklist (mute / silence / loudness / peak / clipping / dropout) is a closed set of pass/fail gates rather than graded opinion.
**Source excerpt**: "Commercial QC: binary pass/fail per check" / "Audio checklist: mute/silence/loudness/peak/clipping/dropout"
**Source trace**: venera-pulsar-quasar-automated-qc.md
**Ontology concept(s)**: Audio output QC (detecting audio defects in a finished edit — Gap 17), Perceptual review / QC stage (the check before delivery — Gap 21)
**Reliability**: MEDIUM

---
### V047: Machine-readable QC catalogue with objective/subjective split
**Pattern**: Use machine-readable QC check catalogues and classify tests as objective or subjective up front — a formal standardized check (freeze, 0044B) is objective and automatable, while subjective tests stay human.
**Source excerpt**: "Machine-readable catalogue of QC checks" / "Distinguish objective vs subjective test categories"
**Source trace**: ebu-qc-platform-0044b-video-freeze.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH

---
### V048: Cross-check declared-versus-actual
**Pattern**: Cross-check declared-versus-actual and ship with pre-defined test plans parameterized per delivery target via compliance profiles — the comparison target changes with the recipient.
**Source excerpt**: "Cross-check declared-vs-actual" / "Parameterise per delivery target via compliance profiles"
**Source trace**: interra-baton-file-based-qc.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: MEDIUM

---
### V049: Plan-vs-output hash comparison graded by consequence
**Pattern**: Verify plan-vs-output by hash comparison down the chain (CPL → PKL → asset hashes) and grade findings by consequence — Error / Warning / good — before validating the plan XML against its schema.
**Source excerpt**: "Plan-vs-output via hash comparison (CPL → PKL → asset hashes)" / "Grade findings by consequence: Error/Warning/good"
**Source trace**: dcp-o-matic-verifying-dcps.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH

---
### V050: Controlled variables make a pixel diff evidence
**Pattern**: Diff rendered pairs pixel-by-pixel with controlled comparison variables and let threshold + automated verdict decide the gate — controlling comparison variables is what makes the diff evidence rather than noise.
**Source excerpt**: "Concrete pixel-by-pixel diff of rendered pairs" / "Control comparison variables"
**Source trace**: rapidpipeline-qc-tools-pixel-comparison.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: MEDIUM

---
### V051: Reproducible list-diff over duration
**Pattern**: Validate output-vs-source with a complete reproducible method — a list-diff over duration checks for dropped/duplicated frames, and changing only one variable at a time is what keeps the comparison meaningful.
**Source excerpt**: "List-diff over duration checks for dropped/duplicated frames" / "Change only one variable in comparison"
**Source trace**: swgde-ffmpeg-frame-md5-validation.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: HIGH

---
### V052: QC as a distinct phase with sign-off
**Pattern**: Make QC a distinct phase with named phases and sign-off driven by a deliverable-spec checklist — and use the same tooling for internal QC as for client review so the client gate and the internal gate agree.
**Source excerpt**: "Distinct QC step with phases and sign-off" / "Deliverable-spec checklist"
**Source trace**: playpause-animation-internal-qc-pass.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: LOW-MEDIUM

---
### V053: Separate intentional from unexpected black before judging
**Pattern**: Before judging a black frame a failure, classify whether it is intentional (e.g., a deliberate fade) vs unexpected — the verdict depends on intent separation, not on detection alone.
**Source excerpt**: "Separate intentional from unexpected black before judging"
**Source trace**: ebu-qc-0272b-black-frames-report.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH

---
### V054: Validate a detector against documented failure modes
**Pattern**: Validate a detector against the documented failure modes of its real input class (static scenes, post-processing) before trusting it in production, and disclose those limits in the report.
**Source excerpt**: "Design against documented failure modes (static scenes, post-processing)"
**Source trace**: wang-farid-double-compression-duplication.md
**Ontology concept(s)**: Glitch / freeze / black-frame defect detection (visual defects in finished output — Gap 19)
**Reliability**: HIGH

---
### V055: Re-validate a metric per operation class
**Pattern**: Re-validate a metric's applicability per operation class learned from the literature — e.g., MS-SSIM is known to rank super-resolution content poorly — before using it in that class.
**Source excerpt**: "Caveat: MS-SSIM performs poorly on SR content"
**Source trace**: msssim-multiscale-structural-similarity.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---
### V056: Weigh production-scale validation evidence above theory
**Pattern**: Weigh production-scale validation evidence (a metric proven in deployed pipelines such as Netflix) above theoretical appeal when selecting a quality metric.
**Source excerpt**: "Production-scale proof (Netflix) as strongest evidence"
**Source trace**: vif-visual-information-fidelity.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---
### V057: Independently confirm a metric choice
**Pattern**: Validate any metric choice by independently confirming it with a second source, and read relative metric orderings (VMAF > MS-SSIM > SSIM > VIF > PSNR) only as ordinal guidance, never as absolute numbers.
**Source excerpt**: "Independent confirmation as validation method"
**Source trace**: msu-codec-metric-comparison.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---
### V058: Re-run validation when operating conditions change
**Pattern**: Pre-approve a metric through a formal validation programme and re-run the validation whenever the operating conditions change — a stale validation certificate does not keep on covering new conditions.
**Source excerpt**: "Validation must be re-run as conditions change"
**Source trace**: vqeg-frtv2.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH for the document record itself (ITU official meeting-document listing captured verbatim); the report body was not re-quoted in this pass (recorded capture limit), so claims beyond the record are limited to what the record states.

---
### V059: Alignment preconditions before trusting a metric
**Pattern**: Treat alignment as a test precondition checklist: verify frame/colour/offset match before trusting any VMAF or PSNR number, since misaligned inputs invalidate the metric before it runs.
**Source excerpt**: "Alignment preconditions as test checklist"
**Source trace**: video-dev-vmaf-psnr-tutorial.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---
### V060: Alignment as a first-class bug source
**Pattern**: Treat timestamp/offset alignment as a first-class bug source: when a metric delta looks wrong, suspect misalignment before suspecting the content, and make alignment checkable in the tooling.
**Source excerpt**: "Timestamp-alignment as named bug source"
**Source trace**: netflix-vmaf-github-libvmaf.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---
### V061: Heed vendor-independent caveats before restating a metric
**Pattern**: Run standard metrics as zero-footprint programmatic checks, but heed vendor-independent caveats (e.g., against MSE) before restating them in a report — a caveat from an unrelated source is stronger confirmation.
**Source excerpt**: "MSE caveat from independent vendor"
**Source trace**: scikit-image-metrics.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---
### V062: Validate metrics per operation class
**Pattern**: Validate metrics per operation class: the same metric can be valid for one operation and invalid for another, so run validation separately for each operation class the pipeline supports.
**Source excerpt**: "Validate per operation class"
**Source trace**: erqa-sr-quality.md
**Ontology concept(s)**: Technical quality metrics (objective metrics for rendered video — Gap 18)
**Reliability**: HIGH

---
### V063: A fused verdict must be decomposable
**Pattern**: Require a fused verdict to be decomposable back into its contributing specialists, so a bad overall score can be diagnosed — an aggregate number you cannot decompose is a validation dead end.
**Source excerpt**: "Fused verdict must be decomposable (diagnosable)"
**Source trace**: cover-comprehensive-video-quality-evaluator.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---
### V064: The sampling choice is decisive for the verdict
**Pattern**: Treat the choice of what to sample as decisive for the verdict and run the selection on the device under test itself — sampling decisions and test-bed conditions are part of the measurement, not a side channel.
**Source excerpt**: "Whether you sample is decisive for verdict"
**Source trace**: pinson-sequence-selection-vpqm2013.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: MEDIUM-HIGH

---
### V065: Name validator failure modes and attach mitigations
**Pattern**: Name the validator's failure modes (position, knowledge, format bias) and attach a concrete mitigation to each before trusting its verdicts — an unnamed bias cannot be mitigated or audited.
**Source excerpt**: "Name validator failure modes: position, knowledge, format bias"
**Source trace**: judgelm-judge-bias-mitigation.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---
### V066: Presentation/format is a first-order judge bias
**Pattern**: Treat presentation/format as a first-order source of bias in LLM judges, budget an explicit debiasing stage, and re-measure bias when the generation model changes since verbosity bias is model-dependent.
**Source excerpt**: "Presentation/format is first-order bias"
**Source trace**: judging-the-judges-debiasing.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---
### V067: The judge must itself be meta-evaluated
**Pattern**: Build the judge as reliability engineering: the judge itself must be meta-evaluated, and standardisation of judging is itself part of achieving reliability — validation applies to the validator recursively.
**Source excerpt**: "Judge must itself be meta-evaluated"
**Source trace**: llm-as-a-judge-survey.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---
### V068: Evaluator output as reasons-plus-trends, not just a number
**Pattern**: Contract evaluator output as reasons-plus-trends, not just a number, so every verdict carries the explanation needed to validate or challenge it after the fact.
**Source excerpt**: "Explainability contract: reasons + trends"
**Source trace**: evaluation-agent-open-evaluator.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: HIGH

---
### V069: The critic audits during the loop, not only at the end
**Pattern**: Run the critic during the production loop, not only after it, and treat human-guided refinement as the recovery path when the critic flags a failure mid-loop.
**Source excerpt**: "Critic audits during loop, not only at end"
**Source trace**: audirector-critic-loop-audio.md
**Ontology concept(s)**: MLLM content validator (the QUALITY-ASSESSMENT SPECIALIST — Gap 22)
**Reliability**: MEDIUM-HIGH

---
### V071: The validator itself is a hallucination risk
**Pattern**: Assume the validator itself is a hallucination risk rooted in limited temporal representation, and expect misjudgements where frames are sparse — sparse-frame verdicts need extra scrutiny.
**Source excerpt**: "Validator itself is hallucination risk"
**Source trace**: video-llm-hallucination-survey.md
**Ontology concept(s)**: Frame extraction (which frames feed a review model — Gap 16)
**Reliability**: HIGH

---
### V072: Render-ready validation as a tool-side feature
**Pattern**: Wrap ffmpeg in a typed-JSON, QC-grade contract with render-ready validation as a tool-side feature, so the tool pre-verifies its output rather than shipping raw unvalidated results to the agent.
**Source excerpt**: "Render-ready validation as tool-side feature"
**Source trace**: noahworkman-mcp-ffmpeg.md
**Ontology concept(s)**: Output-file validation (verifying a finished file against its plan — Gap 15)
**Reliability**: MEDIUM-HIGH

---
### V073: A validation stage as a built-in node of the tool graph
**Pattern**: When the editing agent invokes editing tools (trim, concat, overlay, extract), make validation a built-in stage of the tool graph: route every tool call through a validation checkpoint that checks the arguments against a schema before execution rather than validating ad hoc — so an invalid command (a range out of bounds, mismatched element specs in a concat, wrong overlay geometry) is rejected before it can touch the footage, and every tool call passes through the same check instead of some calls skipping it.
**Source excerpt**: "ValidationNode as built-in stage"
**Source trace**: langgraph-toolnode-shared-tools.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: MEDIUM-HIGH

---
### V074: Tool noise as a known failure mode
**Pattern**: Account for tool noise as a known failure mode and make the reasoning uncertainty-aware — the LLM reasons while tools see, so uncertainty over noisy tool outputs must enter the chain-of-thought.
**Source excerpt**: "Tool noise as known failure mode"
**Source trace**: videoagent2-uncertainty-cot.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH

---
### V075: Honest baseline against human performance
**Pattern**: Judge your own agent honestly against a human baseline (e.g., 13.3% vs 73.9%) and report the gap, treating any apparent tutorial effect on long-context performance as suspect rather than as progress.
**Source excerpt**: "Honest baseline: 13.3% vs 73.9% human"
**Source trace**: videowebarena-benchmark.md
**Ontology concept(s)**: Vision tool wiring (letting agents see video content — Gap 23)
**Reliability**: HIGH

---
### V076: Critique tokens as a validation chain
**Pattern**: When the editing agent decides whether to look up an editing rule or method, emit that decision as a discrete, inspectable token in the output — a retrieve/no-retrieve decision made per segment of the edit work, not once per job — and attach critique tokens asserting whether the retrieved material was relevant to the edit, supported the edit's method choice, and was actually used. Because the consult event appears in the transcript, presence and absence of the lookup are externally checkable, so "was a consultation considered and fired" is auditable post hoc rather than assumed — and a single job can mix segments decided from built-in knowledge with segments where a lookup fired.
**Source excerpt**: "Critique tokens as validation chain"
**Source trace**: self-rag-reflection.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: HIGH

---
### V077: Grade the lookup with a tri-state verdict
**Pattern**: When the editing agent consults a knowledge-base method or spec in the middle of an edit, grade the lookup outcome rather than accepting it: classify the retrieved material as answers-the-need (refine and use it as-is), wrong-direction (discard and escalate to the user, the ontology, or another source), or partially-relevant (blend it with the on-hand knowledge). Each state names a defined follow-up action, and both the state and the routing are logged as inspectable events — so the expensive question "was the consulted material actually usable for this edit" becomes a cheap, discrete, checkable verdict that closes the loop on the edit-time consult.
**Source excerpt**: "Grade the lookup itself"
**Source trace**: crag-corrective-retrieval.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: MEDIUM-HIGH

---
### V078: Calibration caveat on self-reported correctness
**Pattern**: Before an edit-time decision, the editing agent may ask itself whether it can answer from its own editing knowledge (a self-evaluation probability over the answer): the abstain-when-unsure policy is the direct model for "don't decide from memory; open the edit-rule material instead", since abstaining-and-consulting beats guessing a cut. But the "mostly" in "models mostly know what they know" is the working caveat — the self-report is calibrated on average yet fails in specific regimes, so check its calibration empirically on the actual decision distribution before treating it as the gate that routes an edit to a lookup.
**Source excerpt**: "Calibration caveat"
**Source trace**: kadavath-self-evaluation.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: HIGH

---
### V079: Completeness as an acceptance criterion
**Pattern**: When relying on the editing knowledge/rule layer to answer a production question without consulting further material, hold the layer to the competency-question discipline: define up front the formal questions the editing model must be able to answer, and claim adequacy only when a formal specification provably answers every one of them. Whether an eligible production question can be answered is then a deterministic, checkable gate — the edit-time lookup fires when the layer cannot entail the required answer — rather than a matter of judgment about what the layer "seems to cover".
**Source excerpt**: "Completeness as acceptance criterion"
**Source trace**: gruninger-fox-ontology-methodology.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: HIGH

---
### V080: Competency questions as spec + coverage test
**Pattern**: Design the editing-rule layer's question set to be used twice — once as the specification of what the edit model must answer and once as the coverage test that proves it answers — so a coverage claim about the edit domain is tied to the exact questions that define it. Read uneven or casual use of those questions as a warning that the claimed coverage is not actually satisfied: "we have competency questions" alone is not a sufficient argument that the editing layer can answer a given production question operationally.
**Source excerpt**: "Dual role of CQs: spec + coverage test"
**Source trace**: competency-questions-survey.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: MEDIUM-HIGH

---
### V081: Abstention as a first-class measurable capability
**Pattern**: When a production question about the edit is not answerable from the editing agent's current knowledge, make abstention a measurable, first-class capability: the agent must return a defined "cannot answer from this" state that triggers a consult, rather than guessing a cut. The hard case is the deliberately plausible-looking question — the same edit-domain surface, seemingly answerable — so the abstain criterion must survive those cases, not just obviously-missing knowledge. And "unanswerable" is context-relative: the question is unanswerable from the current layer, which is exactly why the edit-time consult fires, and the question may become answerable after the material is opened.
**Source excerpt**: "Abstention is measurable capability"
**Source trace**: squad20-abstention.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: HIGH

---
### V082: Self-knowledge is real but bounded
**Pattern**: When a query in the middle of an edit cannot be answered by the editing agent, classify which kind of unknown it is rather than treating unanswerability as one blob: unknowable in principle (escalate to the user), knowledge not in memory (open the edit-rule material or ontology), information not yet available (defer and ask). Self-knowledge here is real but bounded — the agent has some intrinsic capacity to flag its own unknowns yet lags reliable identification — so use the know/unknow quadrant vocabulary to say precisely which unknown is at play and route the consult action to match the cause.
**Source excerpt**: "Self-knowledge is real but bounded"
**Source trace**: yin-selfaware-unanswerable.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: MEDIUM-HIGH

---
### V083: Competency questions as executable tests
**Pattern**: When deciding whether the editing knowledge layer suffices for a question, run the layer's competency questions as executable checks — translate each question into a concrete query over the layer and run it: pass means the layer answers and no further consult is needed; fail means a concrete gap, and exactly that failing check is when the editing agent must look up more material or escalate. Coverage gaps thus surface as failing checks rather than as unexamined assumptions, and a coverage evaluation of the edit layer is only as good as the construction of the questions themselves.
**Source excerpt**: "CQs become executable tests"
**Source trace**: evaluating-ontologies-competency-questions.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: MEDIUM-HIGH

---
### V084: Learn the retrieval-needed decision from feedback
**Pattern**: For the editing agent's "should I consult the edit-rule material?" decisions, learn the rule from reward feedback rather than hand-writing it: reward is accuracy gained minus the cost of the lookup, so a consult that added no accuracy is penalized by definition — necessary ⇔ the lookup's contribution outweighs its cost at the current efficiency pressure, which makes "was the lookup worthwhile" an operationally measurable fact of each edit. Before trusting a larger router policy, verify that a small router (a much smaller model deciding whether each edit step needs a lookup) is sufficient first, scaling up only where it demonstrably buys more.
**Source excerpt**: "Reward makes \"necessary\" measurable"
**Source trace**: mba-rag-bandit.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: MEDIUM-HIGH

---
### V085: Self-knowledge numbers are inflated — anchor the trigger externally
**Pattern**: When the editing agent reports "I know how to do this" to skip a consult, do not build the gate on that self-knowledge number: measured self-knowledge is inflated and task-dependent — the same agent appears to know or not know depending on how the judgment is constructed — so an edit-domain "I know" report is a weak, transferable-trust signal. Pair any self-knowledge judgment with an independent, checkable criterion (a failing competency check, an explicit uncertainty threshold) and validate the gate on the actual editing task distribution rather than a benchmark's, because the lookup policy is only as good as the distribution it was tuned on.
**Source excerpt**: "Self-knowledge numbers are inflated"
**Source trace**: llms-do-not-know-unknowns.md
**Ontology concept(s)**: Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: MEDIUM

---
### V086: Self-knowledge cannot be a complete gate
**Pattern**: When deciding whether the editing agent's output can be trusted without further verification, assume self-knowledge cannot be the complete gate: every well-calibrated model is guaranteed to be wrong on some inputs — calibration and universal truthfulness are mathematically incompatible — so a never-consult, never-recheck policy over edit decisions is provably unsound. The editing pipeline must therefore keep an external check (re-validate the render, run the QC, consult the material), because the agent's introspection cannot identify every case in which it is wrong; the impossibility bound justifies keeping the verification layer at all, even if it does not say exactly when to fire.
**Source excerpt**: "Self-knowledge cannot be complete gate"
**Source trace**: kalai-vempala-calibrated-hallucinate.md
**Ontology concept(s)**: Verification, proof-of-process & unfaithfulness (consultation evidence — Gap 28), Knowledge lookup trigger criteria (when the agent must open a material — Gap 27)
**Reliability**: MEDIUM-HIGH

---
### V087: Subjective results valid only under controlled preconditions
**Pattern**: Only treat a subjective result as valid under controlled-viewing and defined-scale preconditions; substitute an existing standard method only when the judgment type matches the method's ladder.
**Source excerpt**: "Validation preconditions: controlled viewing + defined scales"
**Source trace**: itu-r-bt500-subjective-assessment.md
**Ontology concept(s)**: Subjective assessment & vision-tool candidates — the self-labeled orphan files (M-199..M-205)
**Reliability**: HIGH
