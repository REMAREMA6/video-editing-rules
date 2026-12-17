# mental-model/ — how an expert reasons on the map

**This file is the entry point of the `mental-model/` folder.** Everything about the reasoning
layer of the intent brain — what it covers, how to navigate it, what each file holds, and what
every file in the folder commits to — starts from this page.

This is the **mental model** part of the intent brain: a **derived** reasoning guide to how a
video-editing expert thinks while making an edit. Where the knowledge base holds *what* the
knowledge contains, and the ontology maps the concepts and relations, this folder holds
**how an expert reasons on that map** — the priorities it weighs, the trade-offs it makes,
how it chooses one technique over another, and how it treats a failed edit. The editing agent
gets its **reasoning** here; it gets its **facts** from the knowledge base.

---

## Scope: the full knowledge base

This mental model covers the **full knowledge base** — all **288 materials** (the 284 root
materials under `methodology/intent/knowledge-base/` plus the 4 materials under
`methodology/intent/knowledge-base/techniques/`), **plus the CBR material
`case-based-reasoning-methodology.md` added under TASK-030**. It is **not** limited to the original
editing-methodology set; patterns are derived across the whole 288-material set, and every one
of those materials is traceable into the patterns in this folder.

## Purpose

The purpose of this guide is to let an editing agent reason like an expert does — not to hand
it a list of instructions. The materials teach that editing is not deterministic and that its
judgments are felt as much as seen, so what an expert carries is a set of **reasoning habits**:
an ordering of what matters, a way of resolving conflicts, a sense of which tool serves which
goal, and an orientation toward rejected work. This folder records those habits as reasoning
patterns, each traced to the source material it comes from.

## How to navigate

Start here when you need to *reason* about an edit. Work through the pattern files in this order —
**priorities → tradeoffs → technique choice → validation thinking** — and each pattern carries
the passage it was drawn from, so the authority you need is already in front of you and there is
nothing further to open. The `Source trace` field on each pattern records where the material
came from when this model was built; it is a record of origin, not a place to go at runtime.

## What each file holds

| File | The reasoning it captures | Patterns |
| --- | --- | --- |
| `priorities.md` | How an expert orders what matters in an edit, and how it weighs one criterion against another when the cut cannot satisfy everything. | 50 |
| `tradeoffs.md` | How an expert weighs competing considerations — external vs internal rhythm, micro vs macro pacing, expansion vs compression of time, continuity vs creative intent. | 42 |
| `technique-choice.md` | The reasoning that selects one technique over another for a narrative goal (which source teaches the technique and what the source says it is **for**). | 81 |
| `validation-thinking.md` | The expert's orientation toward rejected or failed edits — reject-and-fix, error adaptation, diversity — as a habit of reasoning, not a pipeline spec. | 86 |
| `implementation-report.md` | How this guide was built (the TASK-011 build, the TASK-011-RECON fix, and the TASK-030 CBR addition): what exists, how each benchmark was met, and anything left undone. | — |

## CBR reasoning patterns — moved to CBR (TASK-030 added, TASK-006 moved)

The CBR (case-based reasoning) material — `knowledge-base/case-based-reasoning-methodology.md`
(2026-09-23; navigated from the CBR section of the knowledge-base `index.md`) — is the
reasoning brain for the error case bank: how the reasoner **stores solved errors as cases and
reuses them**. TASK-030 derived **27 patterns** from it and added them here: **priorities +5**
(P062–P066), **tradeoffs +7** (T054–T060), **technique-choice +8** (TC091–TC098),
**validation-thinking +7** (V089–V095).

Under **TASK-006** those 27 patterns became **CBR's own mental model** and were **removed from
this folder**, because a case bank's reasoning belongs to the agent that owns the bank, not to
whichever framework happens to be reading. They now live, faithful and with their `Source
trace`, `Inference` and `Gate note` values intact, at
`agentic-frameworks/cbr/mental-model/`, alongside the TASK-030 build record
(`source-map.md`, `extraction-log.md`, `analysis-models.md`, `build-report.md`).

Nothing about the CBR derivation was lost: the 16 `Inference` flags and the 16 `Gate note`
dissent records admitted by user ruling on 2026-09-24 travel with the patterns to CBR's copy
(see `implementation-report.md`). This folder's shipped set is **259 patterns** (was 286 while
the CBR patterns were still held here).

## Reliability tags

Reliability tags in the pattern entries are taken **verbatim from the material headers** in
`methodology/intent/knowledge-base/` — never invented, never re-rated by this folder. A material
whose header carries no reliability tag is recorded as **"no tag"** in the patterns derived from
it. The tag on a pattern therefore says no more and no less than what the underlying material's
own header says.

---

## The contract this guide holds to

These are the standing commitments every file in this folder obeys:

1. **DERIVED.** Everything here is derived from the source materials under
   `methodology/intent/knowledge-base/`. Nothing is invented from outside those files. A
   reasoning pattern that cannot be traced to one of them does not belong here.
2. **Describes reasoning, never commands.** This is the key difference from a rule set. The
   guide says how an expert **thinks** — how it weighs, prioritizes, and trades off — and it
   never becomes "do X, do Y" editing commands. Read every pattern as *how an expert reasons*,
   not as an instruction to follow.
3. **Traceable.** Every reasoning pattern links to the source material(s) it comes from (a
   file under `knowledge-base/`). **A reasoning pattern with no source link is a defect.**
4. **Reliability tags verbatim.** Every pattern's Reliability line is the tag its material
   header carries, verbatim, or "no tag". See the tag policy above.
5. **No tool syntax.** No engine commands, no flags, no tool names, no consumer-project names.
6. **Never enforced.** The mental model informs reasoning only. Validation sees only the
   framework's mechanical invariants and never gates on the mental model.

## Construction method and judge gates

This guide was built over the full 288-material knowledge base with an
**extraction → review → judge** pipeline. **Extract** a candidate reasoning pattern from every
area of reasoning the materials teach (candidates **C001–C291**, one per pattern slot); **review**
the candidates into the four category files; **judge** each candidate through three independent
read-only checks — **traceability** (does it trace to a source line), **cognitive content** (is
it real reasoning, not a restated fact), and **domain relevance** (is it about the expert's
task). The judges apply the refined rule: *craft* is reasoning that transforms footage into
video; **tool reasoning is in scope** (which tool or method to use, how to weigh a signal or
threshold, what a caveat means); **restatements are out**.

The final gate outcome: **291 reviewed — 254 KEEP / 35 REWORK / 2 DROP (P051, P052 dropped at
the final gate)**. After the TASK-011-RECON re-gate and the TASK-011-RECON-V2 user decisions,
the shipped set is **259 patterns** — the 27 CBR reasoning patterns that TASK-030 had
added here were moved to CBR's own mental model under TASK-006, so this folder's set is
back to the 259 editing patterns — and the recorded coverage exceptions are **32 materials**
(dropped by user decision: P051, P052, P054, T019–T024, T047–T051, and the 18 failed-rework
family patterns — TC041, TC043–TC046, TC086–TC089, P022–P024, P044, P055–P058, V070; the family
reworks TC040 and TC042 passed all three judges and were kept). The 32 exception materials —
sources with no derived pattern — are:
`mcp-tools-architecture.md`, `crewai-tools-docs.md`, `flare-active-retrieval.md`,
`ai-safety-via-debate-irving.md`, `prover-verifier-games-kirchner.md`, `llm-as-a-judge-zheng.md`,
`selfcheckgpt-manakul.md`, `reasoning-models-dont-say-chen.md`, `alignment-faking-greenblatt.md`,
`openai-agents-sdk-tools.md`, `dragin-trigger-retrieval.md`, `adaptive-rag-complexity.md`,
`mallen-parametric-nonparametric.md`, `slimplm-proxy-retrieval.md`,
`checkable-answers-prover-verifier-anil.md`, `w3c-prov-o.md`, `conformance-checking-appian.md`,
`trustgate-policycheckpoint-agentmesh.md`, `fresh-eyes-pattern-nikiforovall.md`,
`toolformer-tool-calls.md`, `semantic-entropy-uncertainty.md`, `migres-missing-information.md`,
`adaptive-retrieval-uncertainty-zoo.md`, `constitutional-ai-bai.md`, `ieee-xes-event-logs.md`,
`langgraph-checkpointers-docs.md`, `sonarqube-quality-gates.md`, `seakr-self-aware-retrieval.md`,
`gruninger-fox-competency-questions.md`, `skr-self-knowledge-retrieval.md`,
`mt-infoseek-information-seeking.md`, `dream-agentic-evaluation.md`.
The build and the fix, with per-benchmark evidence, are documented in
`implementation-report.md`.