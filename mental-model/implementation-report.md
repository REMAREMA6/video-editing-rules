# Implementation Report — mental model (TASK-011 + TASK-011-RECON)

This report documents the current build of `methodology/intent/mental-model/`: the **TASK-011**
mental-model build over the full 288-material knowledge base (extraction → candidates C001–C291
→ review → judge gates), and the **TASK-011-RECON** fixing pass that reworked the flagged
patterns, re-gated the set, corrected the reliability tags from the material headers, and
refreshed `index.md`. It states what was built, how each benchmark (in the task's own numbering)
is met, and what evidence the files themselves carry.

---

## What was built

Six files in this folder:

| File | Purpose | Patterns |
| --- | --- | --- |
| `index.md` | The folder's entry point: full-set scope, navigation (mental model → ontology → knowledge base), the reliability-tag policy, the contract, and the construction pipeline. | — |
| `priorities.md` | How an expert orders what matters and weighs one criterion against another. | 50 |
| `tradeoffs.md` | How an expert resolves competing considerations (external/internal rhythm, micro/macro pacing, expansion/compression, continuity/creative intent). | 42 |
| `technique-choice.md` | The reasoning that selects one technique over another for a goal. | 81 |
| `validation-thinking.md` | Reject-and-fix, error adaptation, diversity — reasoning habits about failed or untrusted work. | 86 |
| `implementation-report.md` | This report. | — |

**259 reasoning patterns** total. Every pattern entry carries four fields: **Pattern** (the
reasoning, phrased as how an expert thinks), **Source excerpt** (the passage it derives from),
**Source trace** (which knowledge-base material and line), and **Reliability** (the tag from
that material's header, verbatim, or "no tag").

## TASK-011 — the first full-set build

The mental-model build over the full knowledge base followed an **extraction → review → judge**
pipeline:

1. **Extraction** — read all **288** knowledge-base materials (the 284 root materials plus the 4
   under `knowledge-base/techniques/`) and extracted a candidate reasoning pattern for each area
   of reasoning the materials teach, producing candidates **C001–C291** (291 candidates spanning
   the full set).
2. **Review** — candidates were trimmed, folded, repositioned, and written into the four category
   files under one consistent entry format (Pattern / Source excerpt / Source trace / Reliability).
3. **Judge gates** — every candidate passed through three independent read-only checks:
   **traceability** (does it trace to a source line), **cognitive content** (is it real reasoning,
   not a restated fact), and **domain relevance** (is it about the expert's task). The judges
   applied the refined rule: *craft* is reasoning that transforms footage into video; **tool
   reasoning is in scope** (which tool or method to use, how to weigh a signal or threshold, what
   a caveat means); **restatements are out**.
4. **Final gate outcome — every candidate was reviewed.** The flagged patterns were carried as
   pass-with-rework rather than silently admitted; **P054 was dropped at the final gate**. The
   3 original coverage exceptions — `mcp-tools-architecture.md`, `crewai-tools-docs.md`,
   `flare-active-retrieval.md` — have no shipped pattern.

## TASK-011-RECON — the fix

The fixing pass addressed the flagged rework items and the build's packaging:

- **Reworked the flagged patterns** (primarily on cognitive content) so each reads as reasoning
  under the refined rule rather than as restated fact. **TC040 and TC042 were reworked and kept
  after passing all three judge gates.**
- **Re-gated the full set.** Every reworked pattern passed the judge gates; every shipped
  pattern carries traceability, cognitive content, and domain relevance.
- **Corrected the reliability tags.** Tags were re-derived from the material headers, and the
  **21 promoted tag values** (tags not matching the material's own header wording) were
  **removed** — the final set carries **139 valued / 120 `no tag`** entries.
- **Refreshed `index.md`** (entry point, full-set scope, navigation, tag policy, pipeline) and
  corrected `README.md` and this report to describe the actual build rather than the TASK-004-era
  or pre-recon state.

**User decisions (recorded, R-BM5):**

- **P054 dropped** at the final gate.
- **The 21 promoted tag values removed** (see reliability correction above).
- **The 11 family drops** and **the 18 failed-rework drops** — patterns dropped by user order;
  their 29 family materials are recorded as coverage exceptions (see BM1).
- **TC040 / TC042 reworked and kept** after passing all three judges.

The shipped set is therefore **259 patterns**; coverage records **256 / 288 materials
traceable**, with **32 recorded coverage exceptions** (3 original + 29 family).

## Benchmark status (task's own numbering)

| Benchmark | Status | Evidence from the fix |
| --- | --- | --- |
| **BM1 — coverage: every knowledge-base material has at least one derived pattern** | Satisfied with 32 recorded exceptions (R-BM5). | **256 / 288 materials are traceable into the 259 shipped patterns**; extraction produced candidates C001–C291 across the full set. The **32 recorded coverage exceptions** are the 3 original — `mcp-tools-architecture.md`, `crewai-tools-docs.md`, `flare-active-retrieval.md` — plus 29 family materials: `ai-safety-via-debate-irving.md`, `prover-verifier-games-kirchner.md`, `llm-as-a-judge-zheng.md`, `selfcheckgpt-manakul.md`, `reasoning-models-dont-say-chen.md`, `alignment-faking-greenblatt.md`, `openai-agents-sdk-tools.md`, `dragin-trigger-retrieval.md`, `adaptive-rag-complexity.md`, `mallen-parametric-nonparametric.md`, `slimplm-proxy-retrieval.md`, `checkable-answers-prover-verifier-anil.md`, `w3c-prov-o.md`, `conformance-checking-appian.md`, `trustgate-policycheckpoint-agentmesh.md`, `fresh-eyes-pattern-nikiforovall.md`, `toolformer-tool-calls.md`, `semantic-entropy-uncertainty.md`, `migres-missing-information.md`, `adaptive-retrieval-uncertainty-zoo.md`, `constitutional-ai-bai.md`, `ieee-xes-event-logs.md`, `langgraph-checkpointers-docs.md`, `sonarqube-quality-gates.md`, `seakr-self-aware-retrieval.md`, `gruninger-fox-competency-questions.md`, `skr-self-knowledge-retrieval.md`, `mt-infoseek-information-seeking.md`, `dream-agentic-evaluation.md`. |
| **BM2 — reasoning: patterns are craft reasoning, not restated facts** | Satisfied. | The three-judge gate applied the refined rule to all candidates; flagged cognitive-content items — TC040 and TC042 among them — were **reworked under that rule and kept after passing all three judges**, not silently admitted. Tool reasoning (which tool/method, how to weigh a signal/threshold, what a caveat means) is carried as in-scope craft where the sources teach it. |
| **BM3 — reliability tags: verbatim from material headers, no invented ratings** | Satisfied. | All **259** shipped entries carry a **Reliability** line. **139 carry a valued tag** taken verbatim from their material's header (e.g. `HIGH`, `MEDIUM`, `MEDIUM-HIGH`, `peer-reviewed (ICLR 2024)`, `arXiv preprint`); **120 read exactly `no tag`** for materials whose header has none. The **21 promoted tag values** were **removed**, so no rating was invented anywhere. |
| **BM4 — full-set scope: the model covers the full knowledge base, not only the original editing-methodology set** | Satisfied. | Extraction read all 288 materials, including the 4 under `knowledge-base/techniques/`; `index.md` states the full-set scope explicitly; pattern IDs trace across the whole set rather than a partial one. |
| **BM5 — Gap 5 wiring: the wikipedia-rhythm watch-before-working priority is wired to the perception/shot-discovery materials** | Satisfied. | `P002` (priorities) captures watch-before-working, traces to `wikipedia-rhythm.md`, and links the perception/shot-discovery materials that support the discover-shots capability: `vidi-multimodal.md`, `azure-video-indexer-shot-detection.md`, `google-video-intelligence-shot-change.md`, `shot-boundary-detection-survey.md`. |
| **BM6 — navigation + pipeline: mental model → ontology → knowledge base, with the extraction-to-judge pipeline documented** | Satisfied. | `index.md` is the folder's entry point, states the navigation order, and points at the ontology by path (`methodology/intent/ontology/`); the same file documents the extraction → review → judge pipeline this build ran. |

## Verification performed

- Recount of the shipped files: 50 + 42 + 81 + 86 = **259** pattern entries across the four
  category files.
- Reliability-field scan: every entry in all four files carries a **Reliability** line —
  **139 valued header tags and 120 `no tag`** entries; the 21 promoted tag values were removed
  (BM3).
- Source-trace presence: every entry carries Pattern / Source excerpt / Source trace /
  Reliability; entries were re-read during the re-gate (see the final-gate outcome).
- Re-proofread `index.md`, `README.md`, and this report against the current build; removed
  TASK-004-era wording and any claim of a partial (editing-methodology-only) set.

## Left undone / notes

- Reliability is not re-rated by this folder: a material with no header tag shows `no tag`, and
  the caveat phrasing some tags carry (e.g. "re-verify on first build use") is the material's
  own wording, kept verbatim.
- The mental model intentionally does not restate full technique definitions or full criterion
  lists as fact; it points at the knowledge base for that detail and stays a reasoning guide.
- After TASK-011-RECON the shipped set is **259 patterns**. The 30 patterns dropped by user
  decision (P054 at the final gate, the 11 family drops, and the 18 failed-rework drops) carry
  no shipped entry; their 32 materials are recorded as coverage exceptions. The rework items
  that were kept (e.g. TC040, TC042) carry no residual status beyond having been passed by all
  three judges.

## TASK-030 addendum — the CBR mental model (2026-09-24)

**What was built.** The CBR (case-based reasoning) reasoning patterns joined the four category
files — 27 entries total: priorities **+5** (P062–P066), tradeoffs **+7** (T054–T060),
technique-choice **+8** (TC091–TC098), validation-thinking **+7** (V089–V095). The folder's
index and README were updated so the CBR material is reachable through the entry point, and
this report records the addition. Nothing else changed: no code, no skill file, no agent file,
no bank, no consumer workspace. The CBR section of `knowledge-base/index.md` (which already
navigated the material) was not modified.

**Source.** Every entry traces to a line/section of
`methodology/intent/knowledge-base/case-based-reasoning-methodology.md` (2026-09-23) via its
`Source trace` field; the CBR navigation section of `knowledge-base/index.md` (lines 737-748)
anchors the ontology-concept field. The material's header carries no Reliability tag, so all 27
entries read `Reliability: no tag` per the verbatim tag policy.

**Traced vs inferred.** 11 entries are fully paper-traced (P062, P064, T057, T058, T059,
TC095, TC096, TC097, TC098, V092, V093). 16 entries carry an `Inference` flag where the
framework's §10 synthesis, the material's own implication lines, or a connective reading
carries the decisive formulation (P063, P065, P066, T054, T055, T056, T060, TC091, TC092,
TC093, TC094, V089, V090, V091, V094, V095). Nothing is admitted un-traced.

**Judge gate and user ruling.** Each of the 27 candidates ran the three independent judges
(traceability, cognitive-content, domain-relevance), each judge receiving only the item and its
source pointer. 11 passed all three. 16 drew disagreement — in all of them traceability and
domain-relevance passed, the cognitive-content judge ruled FAIL for restating the source
definition rather than capturing a decision ("restated fact"); T060 additionally drew a
domain-relevance dissent (survey-level table comparison). Per the gate rule no item was
admitted on a majority; the disagreements went to the user, who ruled (2026-09-24): **admit all
16, each marked with the dissenting judge's caveat** in a `Gate note` field on the entry. The
16 gate-noted entries are P062, P065, T056, T057, T058, T059, T060, TC092, TC093, TC095, TC096,
TC097, TC098, V092, V094, V095.

**Verification performed.** Recount of the shipped files: 55 + 49 + 89 + 93 = 286 pattern
entries. Per-entry source-trace scan of all 27 CBR entries against the material's lines.
Inference/flag check against the folder's convention. Git status scan confirming the only
changed files are the four category files, `index.md`, `README.md`, and this report (plus the
framework's own build memory under `mental-models/cbr/`, which is not part of the product
surface).

**Left undone / notes.** The mental-model index's historical 288-material claim is retained
with the CBR material called out explicitly (289 materials in scope after TASK-030); the
knowledge-base index's own counts are the knowledge-base's business and were not touched. The
error-case-bank workflow rules (1st/2nd/3rd occurrence, 3+ failures, per-workspace banks, the
default threshold value) were deliberately **not** imported — they are the owner's operating
rules recorded in the change, not paper-derived reasoning, so they appear nowhere in this
folder.
