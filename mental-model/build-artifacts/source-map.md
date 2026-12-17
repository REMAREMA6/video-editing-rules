# Source Map — what the material set is, what it covers (P1 artifact)

Build: TASK-011 (PHASE 2B) — mental model over EVERY knowledge-base material.
This is the P1 **Source Map** model kind: the map of the task, the material set,
its domain coverage, how it was read, and the gaps the reading left. It is an
internal build artifact; the public mental-model files derive from the extraction
log (P2), not from this file.

---

## 1. The task this build serves

- TASK-011 extends the mental model at `methodology/intent/mental-model/` from the
  original editing-methodology set to the **full** knowledge base.
  (`openspec/tasks/TASK-011/task.md:16-25` — the intent layer is the agent's brain:
  knowledge-base as-is → ontology map → mental-model reasoning; navigation order
  mental model → ontology → knowledge base.)
- Scope: priorities, trade-offs, technique choice, validation thinking — "nothing
  the materials teach about reasoning is out of scope"; where a material records
  reasoning about tools and their signals (which detector to pick, what a threshold
  means, when a caveat bites), the mental model captures that reasoning.
  (`task.md:32-45`)
- Reliability tagging: for materials that carry a Reliability tag in their header
  (the Gap 21+ materials, M-206..M-278), derived patterns carry the same tag;
  materials without a tag are captured as-is, no invented ratings.
  (`task.md:47-52`)
- Out of bounds: knowledge base stays as-is; ontology folder is another agent's
  build (read-only here); no changes to code/tools/`.opencode/`. (`task.md:72-75`)

## 2. The physical structure of the source set

- The knowledge base lives at `methodology/intent/knowledge-base/`.
  (`index.md:1-5` — navigation-only index; "The materials themselves are the
  ground truth; read them before making a judgment.")
- The physical store counts **288 material files**; the index lists them as
  **M-1..M-278 plus the seven orphan files**. (`task.md:21-22`)
- Count check performed during the reading sweep: **290 `.md` entries** under
  `knowledge-base/` = 288 materials + `index.md` + `techniques/index.md`.
- The index records the set growing in gap-ordered steps: "The KB now holds
  M-1..M-254 (261 files) after this gap" at Gap 23 (`index.md:580`) and
  "M-1..M-278 (285 files)" at Gap 27 (`index.md:653`).
- The seven self-labeled orphan files are M-199..M-205 — subjective-test /
  vision-tool candidates "not included" in the gap-ordered numbering; the index
  records that "they await the user's KB redo". (`index.md:454-455`,
  `index.md:509-510`, `index.md:578-580`, `index.md:651-653`)
- A `techniques/` subfolder holds a pointer map plus the technique source files;
  the sub-index maps technique → when to use it → source file.
  (`techniques/index.md:1-45`)

## 3. Domain coverage (what the materials teach, grouped)

The index organizes the set into sections; the reasoning the materials teach
clusters as follows. Citations point at the index ranges that list each cluster
(ground truth = the materials themselves):

| # | Reasoning domain | Index range | Representative materials (file names) |
|---|---|---|---|
| D1 | Editing craft — rhythm, pacing, priorities, technique grammar | `index.md:7-30` | murch-rule-of-six, wikipedia-rhythm, palomar-editing-primer, studiobinder-rhythm, editmentor-rhythm-pacing, direct-paper, techniques/{filmdaft,miracamp,filmlifestyle,wacom}-techniques |
| D2 | Visual content perception — what is in the frames | `index.md:32-39` | vidi-multimodal, lemarchand-aesthetic-prediction, aurora-action-reasoning-editing, roughcut-dialogue-editing |
| D3 | Audio/speech perception — what is said, who speaks | `index.md:41-50` | whisper-speech-recognition, hive-dialogue-understanding, ai-video-editor-integration, funclip-speech-to-clip, vosk-speech-recognition, instacut-ai-video-editor |
| D4 | Audio timing/energy/prosody — silence, breath, emphasis | `index.md:52-58` | breath-detection-respiro, speech-emotion-recognition, prosodic-analysis-praat |
| D5 | Scene/cut-boundary detection — raw footage → shots | `index.md:60-71` | shot-boundary-detection-{survey,lienhart,gushchin-mixed-features,color-clustering-attention,windowed-cte-dataset}, autoshot-shot-boundary-detection, pyscenedetect-shot-detection, transnetv2-shot-detection |
| D6 | Shot cataloging & timeline representation | `index.md:73-85` | opentimelineio-editorial-interchange, edit-decision-list-cmx3600, azure-video-indexer-shot-detection, google-video-intelligence-shot-change, hecate-thumbnails-gifs-summaries, omnishotcut-relational-shot-boundary, mpeg7-multimedia-description-schemes, pbcore-cataloging-standard, ebu-core-tech3293 |
| D7 | Shot/take data model & editorial semantics | `index.md:87-100` | aaf-advanced-authoring-format, fcpxml-editorial-metadata, w3c-media-fragments-uri, shotcut-forum-ai-assisted-editing, shotstack-ai-video-agent, medium-building-ai-video-editing-application, invideo-ai-shot-generation, envato-edit-videos-with-ai, onwardsearch-ai-video-production-steps, armox-ai-video-effects |
| D8 | Dailies/coverage/selects/logging (Gap 9) | `index.md:102-131` | netflix-dailies-best-practices, pomfort-ale-files, flame-loading-ale-files, avid-scriptsync-option, avid-phrasefind-scriptsync-ai-faq, qtake-on-set-post, wikipedia-camera-coverage, film-industry-terminology-california, yamdu-camera-coverage, filmskills-basic-coverage, ryan-axe-assistant-editor, fsu-film-handbook-assistant-editing, aspect-stringouts-selects, umbc-action-quality, trecvid2007-bbc-rushes, trecvid2008-bbc-rushes, limecraft-ebu-script-collaboration, reisz-technique-of-film-editing, autotag-springer, multimodalsociety-dailies, eddie-ai-{scripted-mode,features}, redshark-eddie-ai-v3-nightshift, cinematography-forum-traditional-film-editing, raindance-6-stages-of-editing, nyfa-rough-cut-to-final-cut |
| D9 | Shot classification & take quality (Gap 10) | `index.md:133-156` | circle-takes-prodslate, ng-no-good-howtofilmschool, print-howtofilmschool, wikipedia-dailies, studiobinder-takes, nfi-clapperboard, nara-film-element-terminology, jnb-blur-ferzli-karam, clipping-detection-hansen, pesq-polqa-itu, colorfront-on-set-dailies, languagelog-fillers-switchboard, movie-shot-classification-magcil, editiq-acm-iui, aqa-surveys-{spie,sciencedirect,cvprw-action-valuation}, nima-neural-image-assessment, qvhighlights, dover-iccv2023 |
| D10 | Audio-vs-visual analysis ordering (Gap 4) | `index.md:158-165` | avid-scriptsync-top-editors, frameio-workflow-stringouts, avvp-cross-modal-learning-lamba, rethink-cross-modal-fusion-wacv2024 |
| D11 | Verification, proof-of-process & unfaithfulness (Gap 28) + enforcement | `index.md:167-207` | verification-verifiers-cobbe, verification-let-verify-step-by-step, ai-safety-via-debate-irving, doubly-efficient-debate-brown-cohen, constitutional-ai-bai, checkable-answers-prover-verifier-anil, prover-verifier-games-kirchner, llm-as-a-judge-zheng, scalable-oversight-bowman, factscore-min, selfcheckgpt-manakul, ai-control-greenblatt, tau-bench-yao, swe-bench-jimenez, mle-bench-chan, w3c-prov-o, ieee-xes-event-logs, llms-cannot-self-correct-huang, lm-dont-say-what-they-think-turpin, faithfulness-cot-lanham, reasoning-models-dont-say-chen, unreliable-explanations-ye-durrett, explain-own-classification-sherburn, sycophancy-sharma, in-context-scheming-meinke, alignment-faking-greenblatt, conformance-checking-appian, langgraph-checkpointers-docs, trustgate-policycheckpoint-agentmesh, separation-judge-jury-doug-liles, fresh-eyes-pattern-nikiforovall |
| D12 | Frame extraction (Gap 16) | `index.md:209-242` | truong-venkatesh-2007-video-abstraction, hanjalic-zhang-1999-keyframe-cluster-validity, lm-ske-keyframe-extraction-taxonomy, ffmpeg-frame-extraction-filters, qwen2-vl-two-fps-sampling, gemini-video-understanding-1fps, openai-gpt4o-video-frames-guidance, f16-16fps-high-frame-rate-video-llm, llava-video-1fps-annotation, temporal-cot-frame-curation, q-frame-query-aware-frame-selection, videoagent-memory-augmented-agent |
| D13 | Audio output QC (Gap 17) | `index.md:244-289` | ebu-r128-loudness-normalisation, itu-bs1770-loudness-true-peak-algorithm, ebu-tech-3341-3342-3343-loudness-metering-lra-production, clearcast-broadcast-audio-qc-spec, godsill-rayner-digital-audio-restoration-click-detection, ffmpeg-audio-analysis-filters, pyloudnorm-bs1770-loudness-library, nisqa-deep-cnn-self-attention-speech-quality, dnsmos-non-intrusive-speech-quality-metric, torchaudio-squim-reference-less-quality, mumtaz-ucg-nonintrusive-audio-quality-gru, wolff-ismir-audio-defect-detection-deep-networks, zaviska-audio-declipping-survey, mediqctool-automated-broadcast-qc, venera-pulsar-quasar-automated-qc, video-review-os-audio-silence-render-pipeline, remotion-skills-silence-detection, auphonic-automated-audio-post-production-service |
| D14 | Output-file validation (Gap 15) | `index.md:291-334` | ebu-qc-platform-0044b-video-freeze, dpp-quality-control-guidelines, telestream-vidchecker-file-based-qc, interra-baton-file-based-qc, tektronix-cerify-automated-qc, dcp-o-matic-verifying-dcps, dcpdoctor-dcp-validator, netflix-photon-imf-validation, rapidpipeline-qc-tools-pixel-comparison, ffprobe-stream-probing, ffmpeg-framemd5-framehash, swgde-ffmpeg-frame-md5-validation, qctools-bavc-audiovisual-analytics, qube-render-farm-verification, playpause-animation-internal-qc-pass |
| D15 | Glitch/freeze/black-frame defect detection (Gap 19) | `index.md:336-380` | ffmpeg-blackdetect-freezedetect-defect-detection-filters, ffmpeg-blackframe-signalstats-mpdecimate-frame-statistics-duplicate-detection, ebu-qc-0044b-video-freeze-parameterisation, ebu-qc-0016b-constant-colour-frames, ebu-qc-0272b-black-frames-report, ntia-dropped-frame-nr-rr-metric, wang-farid-double-compression-duplication, swgde-best-practices-digital-video-authentication, multimedia-forensics-chapter-frame-deletion-duplication, kitware-c3d-frame-drop-detection, rapique-ugc-vqa, brisque-nr-iqa, comskip-black-frame-commercial-detection, autoqc-brightness-black-freeze-thresholds |
| D16 | Technical quality metrics (Gap 18) | `index.md:382-432` | ssim-structural-similarity, msssim-multiscale-structural-similarity, vif-visual-information-fidelity, netflix-vmaf-techblog, msu-codec-metric-comparison, vqeg-frtv2, ntia-vqm, niqe, ffmpeg-quality-filters, video-dev-vmaf-psnr-tutorial, ffmpeg-quality-metrics-slhck, netflix-vmaf-github-libvmaf, piq-pytorch-image-quality, scikit-image-metrics, hevc-transcoding-quality-loss, aim2024-sr-qa-challenge, erqa-sr-quality, vmafba-banding |
| D17 | Perceptual review/QC stage (Gap 21) | `index.md:434-485` | tektronix-scott-qc-workflows, google-movies-tv-qc-standards, itu-t-p1203-integral-quality-modules, cover-comprehensive-video-quality-evaluator, ebu-tech-3363-qc-test-definitions, twelvelabs-qc-node, sonarqube-quality-gates, fast-vqa-fragment-sampling, learning-where-to-cut-huang, pinson-sequence-selection-vpqm2013 |
| D18 | MLLM content validator (Gap 22) | `index.md:487-552` | q-align-discrete-text-levels, g-eval-cot-form-filling, prometheus-rubric-evaluator, videojudge-video-understanding-judge, judgelm-judge-bias-mitigation, judging-the-judges-debiasing, llm-as-a-judge-survey, evaluation-agent-open-evaluator, tdve-assessor-video-editing-qa, vqascore-alignment-metric, tarsier2-video-description, audirector-critic-loop-audio, dream-agentic-evaluation, directorbench-multi-agent-eval, direct-claw-implementation, cutclaw-validate-before-render, video-llm-hallucination-survey |
| D19 | Vision tool wiring (Gap 23) | `index.md:554-622` | vmram95-mcp-video, kitdevua-video-vision-mcp, video-creator-ffmpeg-mcp, noahworkman-mcp-ffmpeg, gamhoi-mcp-ffmpeg-tools, mcp-ffmpeg-ecosystem, gemini-video-understanding-agentic-2026, deep-video-discovery-clip-database, agentic-video-intelligence-avi, avp-active-video-perception, egagent-entity-scene-graph, videodeepresearch-text-lrm-toolkit, mcp-tools-architecture, openai-agents-sdk-tools, langgraph-toolnode-shared-tools, crewai-tools-docs, videoagent2-uncertainty-cot, morevqa-modular-reasoning, vript-video-is-worth-thousands, lenswalk-reason-scheduled-observation, groundvqa-temporal-grounding, videowebarena-benchmark |
| D20 | Knowledge lookup trigger criteria (Gap 27) | `index.md:624-697` | self-rag-reflection, flare-active-retrieval, dragin-trigger-retrieval, seakr-self-aware-retrieval, crag-corrective-retrieval, toolformer-tool-calls, semantic-entropy-uncertainty, kadavath-self-evaluation, gruninger-fox-competency-questions, gruninger-fox-ontology-methodology, competency-questions-survey, squad20-abstention, migres-missing-information, yin-selfaware-unanswerable, evaluating-ontologies-competency-questions, adaptive-rag-complexity, mallen-parametric-nonparametric, skr-self-knowledge-retrieval, mba-rag-bandit, adaptive-retrieval-uncertainty-zoo, llms-do-not-know-unknowns, kalai-vempala-calibrated-hallucinate, slimplm-proxy-retrieval, mt-infoseek-information-seeking |

The clusters D1-D20 are the extraction log's organization; reasoning patterns in
P3/P4 will cite the material files directly (per the iron rule), with the cluster
as a navigation aid only.

## 4. How the material set was read (the sweep record)

The full set was read in in-context batches over the build sessions. Recorded
here for coverage honesty; the extraction log (P2) carries the per-material
citations.

- **B1-B7** — the original editing-methodology set and the a*-e* region
  (filenames a-l start), including the ten core craft materials (murch,
  wikipedia-rhythm, palomar, studiobinder, editmentor, direct-paper) and the
  techniques map.
- **B8-B18** — continued through the f*-t* region in letter-sequenced batches
  (f-g, h-i, k-l, etc.), including forensics, metrics, RAG, and verification
  families.
- **B19 (12)** — t*: temporal-cot-frame-curation, trecvid2007-bbc-rushes,
  truong-venkatesh-2007-video-abstraction, telestream-vidchecker-file-based-qc,
  tektronix-cerify-automated-qc, unreliable-explanations-ye-durrett,
  umbc-action-quality, vosk-speech-recognition, vqascore-alignment-metric,
  video-llava-unified-vision-language, videoagent-memory-augmented-agent,
  videoagent2-uncertainty-cot.
- **B20 (12)** — v*: venera-pulsar-quasar-automated-qc,
  videodeepresearch-text-lrm-toolkit, video-review-os-audio-silence-render-pipeline,
  vmram95-mcp-video, videojudge-video-understanding-judge,
  videowebarena-benchmark, vqeg-frtv2, vript-video-is-worth-thousands,
  video-llm-hallucination-survey, video-dev-vmaf-psnr-tutorial, vidi-multimodal,
  video-creator-ffmpeg-mcp.
- **B21 (9)** — w/y/techniques: w3c-prov-o, w3c-media-fragments-uri,
  wikipedia-camera-coverage, whisper-speech-recognition, wikipedia-dailies,
  wang-farid-double-compression-duplication, yamdu-camera-coverage,
  techniques/miracamp-techniques, techniques/wacom-techniques → the m-z +
  techniques sweep completed.
- **A-L1 (14)** — a* reconciliation insurance: cinematography-forum-traditional-film-editing,
  film-industry-terminology-california, autotag-springer, ai-video-editor-integration,
  autoqc-brightness-black-freeze-thresholds, adaptive-retrieval-uncertainty-zoo,
  adaptive-rag-complexity, aim2024-sr-qa-challenge, avp-active-video-perception,
  agentic-video-intelligence-avi, azure-video-indexer-shot-detection,
  aurora-action-reasoning-editing, armox-ai-video-effects, aspect-stringouts-selects.
- **A-L2 (12)** — a-d reconciliation: aaf-advanced-authoring-format,
  autoshot-shot-boundary-detection, aqa-surveys-cvprw-action-valuation,
  aqa-surveys-sciencedirect, avid-phrasefind-scriptsync-ai-faq,
  breath-detection-respiro, constitutional-ai-bai,
  checkable-answers-prover-verifier-anil, colorfront-on-set-dailies,
  cover-comprehensive-video-quality-evaluator, clipping-detection-hansen,
  dover-iccv2023.
- **A-L3 (9)** — final a-l candidates: dnsmos-non-intrusive-speech-quality-metric,
  deep-video-discovery-clip-database, directorbench-multi-agent-eval,
  direct-claw-implementation, dcpdoctor-dcp-validator, dcp-o-matic-verifying-dcps,
  dragin-trigger-retrieval, doubly-efficient-debate-brown-cohen,
  aqa-surveys-spie.

Coverage conclusion: with B1-B18 (original + early letters), B19-B21 (t-z +
techniques), and A-L1/A-L3 (reconciliation of remaining a-l candidates), every one
of the 288 material files was read at least once. Run counts exceed the unique
total because a small number of files were double-read across batches (e.g. the
core craft materials); the extraction log dedupes by filename.

## 5. Gaps and notes recorded at the P1 stage

- **M-number collision flagged (report, not fix):** `video-llava-unified-vision-language.md`
  carries a cross-check that assigns M-129/130/131/132 to Qwen2-VL/Gemini/GPT-4o/
  LLaVA-Video while the actual file tags are temporal-cot = M-131, q-frame = M-132.
  Filename traceability (BM1) is unaffected; the collision is recorded for the
  build report.
- **Orphan files M-199..M-205** are not in the gap-ordered numbering and "await the
  user's KB redo" (`index.md:454-455`, `index.md:509-510`, `index.md:578-580`,
  `index.md:651-653`); they are still part of the 288 physical files and so of
  BM1's set.
- **Reliability tags:** verified present on Gap 21+ materials (M-206..M-278) per
  the index headers (`index.md:209-215`, `index.md:244-251`, `index.md:291-299`,
  `index.md:336-346`, `index.md:382-394`, `index.md:434-455`, `index.md:487-510`,
  `index.md:554-580`, `index.md:624-653`); tag values are read from each material's
  actual header during extraction, never invented (task reliability rule,
  `task.md:47-52`).
- **P1→P2 boundary:** the extraction log (P2) will carry each material's reasoning
  content with its source citation; where a precise line range was captured in a
  read session, it is cited; where only the file-level anchor was retained, the
  citation is file-level and that is recorded rather than hidden.