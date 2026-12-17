# Mental Model — Video Editing Reasoning

**Entry point:** `index.md`. This README is a quick orientation; `index.md` is the authoritative
entry point of the folder (scope, navigation, tag policy, pipeline).

This is the agent's reasoning brain: the patterns of thought that guide transforming raw footage into finished video. It captures not what tools exist or how to invoke them, but how an expert decides what to do and when — the craft of editing reasoning.

The mental model is one layer of the intent stack: **mental model** (how to think) → **ontology** (what exists and how things relate) → **knowledge base** (the source materials). Navigation order flows from reasoning to structure to source.

## Structure

The model is organized into four categories, each capturing a different dimension of editorial reasoning:

| Category | File | Count | What it holds |
|---|---|---|---|
| **Priorities** | `priorities.md` | 50 | What comes first, what matters most, what to do before something else |
| **Tradeoffs** | `tradeoffs.md` | 42 | What to give up to get something else, where the balance lies |
| **Technique Choice** | `technique-choice.md` | 81 | Which tool, method, or approach to pick for a given situation |
| **Validation Thinking** | `validation-thinking.md` | 86 | How to check whether the work is good, whether to trust an output |

**259 reasoning patterns** total, derived from the knowledge-base material set — all 288 materials (284 root materials plus the 4 under `knowledge-base/techniques/`) — with **32 recorded coverage exceptions** (256 of 288 materials traceable, R-BM5). This is a full-set scope, not the original editing-methodology set only. The CBR material `case-based-reasoning-methodology.md` is **fully traced**, but its 27 derived patterns are no longer held here: TASK-030 added them to this folder and TASK-006 moved them to CBR's own mental model at `agentic-frameworks/cbr/mental-model/`, where the agent that owns the case bank consults them. This folder held 286 patterns while they were here.

## How the Categories Relate

The four categories form a decision sequence:

1. **Priorities** tell you what comes first — which criterion outranks another, which action precedes another, what must be established before moving on.
2. **Tradeoffs** tell you what to give up — when two valid goals conflict, which one yields, at what cost, and how to make that cost explicit.
3. **Technique Choice** tells you which method to use — which detector, which metric, which tool, which pipeline shape matches the current situation.
4. **Validation Thinking** tells you how to check your work — what evidence to trust, what caveats to watch for, how to verify the output is actually good.

In practice, these interleave. A priority ("normalize loudness, not peaks") implies a tradeoff ("loudness measurement costs more than peak measurement but buys accuracy"), which drives a technique choice ("use the integrated loudness + LRA + true-peak triple"), which demands validation thinking ("measure the actual file against the target, not the source file"). But as a consultation order, starting with priorities and ending with validation thinking gives the most grounded path.

## Key Patterns by Category

### Priorities (55 patterns)

- **P001 — Rule of Six hierarchy**: When a cut must satisfy several criteria, rank them — emotion first, story second, rhythm third — and never trade a higher criterion for a lower one.
- **P002 — Watch before working**: Before cutting, build a mental model of the footage by studiously watching the coverage; perceiving what was shot is the prerequisite to deciding how to cut it.
- **P015 — Canonical six-stage pipeline**: Work the canonical pipeline — Logging → Assembly → Rough → First → Fine → Final — preserving notes at Logging and using EDL-to-conform as the finishing bridge.

### Tradeoffs (49 patterns)

- **T001 — Sacrifice from the bottom of the hierarchy**: When competing criteria cannot all be met, sacrifice from the bottom upward — give up 3-D continuity before planarity, never give up emotion before story.
- **T007 — Universal vs specialized detectors**: Accept the coverage-vs-accuracy trade-off — general detectors buy coverage at the cost of accuracy — and match the algorithm to the edit type.
- **T039 — Automated exhaustive pass, human verdict**: Split QC so automated tools do the exhaustive pass and the human reserves effort for the verdict.

### Technique Choice (89 patterns)

- **TC001 — Rhythm two-layer decomposition**: Analyse rhythm on two layers — external (cutting) vs internal (in-shot movement) — and choose which layer to manipulate for the effect wanted.
- **TC012 — Feature combination beats single features**: Combine features rather than picking one — color-histogram plus object-boundary features beat single-feature methods.
- **TC046 — Fresh context window for checker**: Give the checker a fresh context window — separate context blocks assumption inheritance and reduces hallucination inheritance from the producer.

### Validation Thinking (93 patterns)

- **V026 — Separate verifier**: Never let the generator judge its own work — a separate verifier is the load-bearing principle; verification scales better than fine-tuning.
- **V033 — No intrinsic self-correction**: Do not rely on intrinsic self-correction — it fails; external feedback is a prerequisite for any correction to work.
- **V059 — Alignment preconditions before trusting a metric**: Verify frame/colour/offset match before trusting any VMAF or PSNR number — misaligned inputs invalidate the metric before it runs.

## Craft vs Tool Skill

This model captures **reasoning patterns**, not tool manuals. A tool manual says "ffmpeg can detect black frames with the blackdetect filter." This mental model says "black detection is a four-way conjunction of conditions — luma, chroma, duration, and structure — not a single darkness threshold" (TC063). The manual tells you what the tool does; the model tells you how to think about when and why to use it.

The distinction matters because the knowledge base already contains factual descriptions of tools and techniques. The mental model extracts the decision-making layer that sits above those facts: how to prioritize when criteria conflict, which tradeoff is acceptable in which context, why one technique fits a situation better than another, and what validation will actually catch errors versus what will miss them.

Every pattern in this model was derived from the knowledge-base materials by reading the reasoning the materials contain — not restating their facts, but capturing the thinking behind how experts choose, weigh, and verify.

## Benchmark Compliance

The following benchmarks from TASK-011 (finalized by TASK-011-RECON) are satisfied:

| Benchmark | Status |
|---|---|
| **BM1** — Coverage: every knowledge-base material has at least one derived pattern | Satisfied with **32 recorded coverage exceptions** (R-BM5). All 288 knowledge-base materials (284 root + 4 under `knowledge-base/techniques/`) are represented across the four category files (extraction over the full set produced candidates C001–C291); **256 of 288 materials are traceable**, and 32 are recorded as coverage exceptions: `mcp-tools-architecture.md`, `crewai-tools-docs.md`, `flare-active-retrieval.md`, `ai-safety-via-debate-irving.md`, `prover-verifier-games-kirchner.md`, `llm-as-a-judge-zheng.md`, `selfcheckgpt-manakul.md`, `reasoning-models-dont-say-chen.md`, `alignment-faking-greenblatt.md`, `openai-agents-sdk-tools.md`, `dragin-trigger-retrieval.md`, `adaptive-rag-complexity.md`, `mallen-parametric-nonparametric.md`, `slimplm-proxy-retrieval.md`, `checkable-answers-prover-verifier-anil.md`, `w3c-prov-o.md`, `conformance-checking-appian.md`, `trustgate-policycheckpoint-agentmesh.md`, `fresh-eyes-pattern-nikiforovall.md`, `toolformer-tool-calls.md`, `semantic-entropy-uncertainty.md`, `migres-missing-information.md`, `adaptive-retrieval-uncertainty-zoo.md`, `constitutional-ai-bai.md`, `ieee-xes-event-logs.md`, `langgraph-checkpointers-docs.md`, `sonarqube-quality-gates.md`, `seakr-self-aware-retrieval.md`, `gruninger-fox-competency-questions.md`, `skr-self-knowledge-retrieval.md`, `mt-infoseek-information-seeking.md`, `dream-agentic-evaluation.md`. |
| **BM2** — Reasoning: patterns are craft reasoning, not restated facts | Satisfied. Every candidate passed the three-judge gate (traceability, cognitive-content, domain-relevance) under the refined rule — craft = reasoning that transforms footage into video; tool reasoning is in scope; restatements are out. Final gate: 291 reviewed — 254 KEEP / 35 REWORK / 2 DROP (P051, P052 dropped). Further drops by user decision in TASK-011-RECON-V2 — P054, T019–T024, T047–T051, and the 18 failed-rework family patterns (TC041, TC043–TC046, TC086–TC089, P022–P024, P044, P055–P058, V070); the kept family reworks TC040 and TC042 passed all three judges — bring the shipped set to **259 patterns** with **32 recorded coverage exceptions**. |
| **BM3** — Reliability tags preserved verbatim from material headers | Satisfied. Every pattern carries a `Reliability` line: **139 patterns carry the tag verbatim** from their material's header; **120 read `no tag`** where the material header has none. No invented ratings. |
| **BM4** — Full-set scope: the model covers the whole knowledge base | Satisfied. Patterns are derived from all 288 materials (including the 4 under `knowledge-base/techniques/`), not only the original editing-methodology set. |
| **BM5** — Gap 5 wiring: watch-before-working wired to perception/shot-discovery | Satisfied. Pattern P002 captures the watch-before-working priority, traces to `wikipedia-rhythm.md`, and is connected to the perception/shot-discovery materials (`vidi-multimodal.md`, `azure-video-indexer-shot-detection.md`, `google-video-intelligence-shot-change.md`, `shot-boundary-detection-survey.md`) that support the discover-shots capability. |
| **BM6** — Navigation + pipeline | Satisfied. `index.md` is the entry point, states the mental model → ontology → knowledge base navigation (ontology at `methodology/intent/ontology/`), and documents the extraction → review → judge pipeline this build ran. |

*TASK-030 (2026-09-24) extended the model with the CBR reasoning patterns — 27 entries (P062–P066, T054–T060, TC091–TC098, V089–V095) derived from `knowledge-base/case-based-reasoning-methodology.md` — bringing the shipped set to **286 patterns**. Inferences are flagged per the folder's convention, and 16 of the CBR entries carry a `Gate note` recording the cognitive-content judge's dissent, admitted by user ruling (see `implementation-report.md`).*

*TASK-006 (2026-09-26) moved those 27 CBR patterns out of this folder and into **CBR's own mental model** at `agentic-frameworks/cbr/mental-model/`, where the CBR agent — the owner of the case bank — consults them. The move was faithful: every pattern kept its text, `Source trace`, `Inference` flag, and `Gate note`, and the folder's shipped set returned to **259 patterns**. The CBR material remains in the knowledge base and is still fully traced; only its derived patterns changed hands.*

## How to Use This Model

When facing a reasoning decision in video editing, consult the categories in order:

1. **Start with Priorities** — What matters most in this situation? Which criterion outranks the others? What must happen before something else can proceed?
2. **Move to Tradeoffs** — Where is the tension? What am I giving up to get what I want? Is that cost acceptable for this delivery target?
3. **Select a Technique** — Which method, tool, or approach fits? What does the situation-specific evidence say about which detector, metric, or pipeline shape to use?
4. **Apply Validation Thinking** — How will I check this is good? What are the known failure modes? What caveats apply to the metric or tool I chose? Am I trusting a signal I should verify?

This sequence — priorities, tradeoffs, technique choice, validation — mirrors how an experienced editor reasons through a problem. The model does not replace judgment; it structures it.
