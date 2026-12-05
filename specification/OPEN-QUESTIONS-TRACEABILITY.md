# Open Questions — Requirements Traceability

**Source:** OPEN-QUESTIONS.md on the open-questions branch  
**Implementation branch:** methodology-expansion  
**Status:** Addressed by the proposed methodology expansion; maturity remains facet-specific.

| Q | Requirement | Repository response | Primary document(s) | Boundary |
|---:|---|---|---|---|
| 1 | Know whether captured properties are enough to make a video look like the reference | Purpose-relative completeness, multi-facet coverage, critical constraints and perceptual review. | CONSTRAINT-DERIVATION.md; ../conformance/CROSS-CONTENT-VERIFICATION.md | No finite capture guarantees identical appearance for every use. |
| 2 | Full list of properties for each facet | A stable-ID baseline v1 inventory now enumerates the currently declared properties across F01–F15, with operational capture targets and method families. | PROPERTY-REGISTRY.md; ../facets/README.md | This is the full declared baseline for the current v1 scope, not an exhaustive ontology of every possible video property; maturity and validation remain property/method-specific. |
| 3 | Find an unlisted property | Residual analysis, disagreements, failed verification, open coding, literature search and registry governance. | PROPERTY-REGISTRY.md | Candidate is not accepted until operationalized and validated. |
| 4 | Decide when capture is finished | Scope and completion gates defined before capture; required coverage, evidence and gap reporting. | CAPTURE-PROTOCOL.md; ../conformance/VALIDATION.md | Complete only for declared scope. |
| 5 | Capture meaning: what is said, shown and why together | Layered semantic annotation, dialogue-act concepts, event relations and audiovisual correspondence. | SEMANTIC-EVENT-GRAPH.md; ../facets/SEMANTIC-ANNOTATION.md | "Why" is a qualified interpretation, not raw observation. |
| 6 | Capture order | Ordered segments plus explicit temporal relations and parallel tracks. | SEMANTIC-EVENT-GRAPH.md; ../facets/TEMPORAL-STRUCTURE.md | Narrative order differs from media timeline order. |
| 7 | Describe material types | Separate material/source class, shot scale, subject and editorial role. | SEMANTIC-EVENT-GRAPH.md | Render alone rarely proves production provenance. |
| 8 | Capture music choice, mood, energy, changes and starts/stops | MIR analysis, structural segmentation, acoustic descriptors and controlled human affect annotation. | ../facets/MUSIC-VOICE-SOUND-EVENTS.md | Mood is interpretive, not an acoustic measurement. |
| 9 | Identify sound effects and link to picture | Sound-event ontology, interval annotation and evidence-backed audiovisual relations. | ../facets/MUSIC-VOICE-SOUND-EVENTS.md; SEMANTIC-EVENT-GRAPH.md | Coincidence does not prove causation. |
| 10 | Capture voice speed, pauses, emphasis and tone | Speech segmentation, word timing, prosodic measurements and declared paralinguistic labels. | ../facets/MUSIC-VOICE-SOUND-EVENTS.md | Acoustic measures do not establish emotion. |
| 11 | Capture text style | Separate timed-text metadata from rendered typography; measure geometry, colour, stroke, background and highlighting. | ../facets/TEXT-AND-GRAPHICS.md | Exact font identity may be unrecoverable from pixels. |
| 12 | Describe custom graphics/icons | Geometry, paths/masks, palette, typography, compositing, animation and provenance. | ../facets/TEXT-AND-GRAPHICS.md | Flattened pixels cannot guarantee source reconstruction. |
| 13 | Record continuous changes | Time-bounded parameter trajectories, sampled values, interpolation and derivatives. | PROPERTY-REGISTRY.md; ../facets/TEMPORAL-STRUCTURE.md | Easing identity is inferred without source data. |
| 14 | Record simultaneous activity | Concurrent event intervals/tracks and explicit interval relations. | SEMANTIC-EVENT-GRAPH.md | Never serialize concurrency as false sequence. |
| 15 | Define a moment | Task-dependent hierarchical units and predeclared unitization rules. | SEMANTIC-EVENT-GRAPH.md | No universal moment duration exists. |
| 16 | Capture energy rise/fall | Synchronized multi-channel profiles for audio, speech, motion, cuts and semantic emphasis. | ../facets/MUSIC-VOICE-SOUND-EVENTS.md; CONSTRAINT-DERIVATION.md | Composite energy needs declared weights and validation. |
| 17 | Rule triggers | Explicit predicates, preconditions, scope, thresholds, exceptions and evidence. | CONSTRAINT-DERIVATION.md | No trigger inferred from coincidence alone. |
| 18 | Number of observations for a pattern | Sampling design, independent units, uncertainty and held-out validation. | CONSTRAINT-DERIVATION.md | No universal minimum count. |
| 19 | Deliberate choice versus chance | Separate recurring observation from declared or inferred intent. | CONSTRAINT-DERIVATION.md | Intent is usually unknowable from render alone. |
| 20 | Whole-video or section-specific rules | Every constraint has explicit scope and applicability. | CONSTRAINT-DERIVATION.md | Global scope requires whole-scope evidence or justified sampling. |
| 21 | Essential versus optional rules | Task criticality is separate from evidence strength. | CONSTRAINT-DERIVATION.md | Confidence does not determine importance. |
| 22 | Conflicting rules | Scope analysis, hard/soft classification, precedence and unresolved-conflict state. | CONSTRAINT-DERIVATION.md | Never silently discard or average incompatible rules. |
| 23 | Required new footage/assets | Input-readiness contract with asset manifest, stream inventory and dependencies. | REFERENCE-TRANSFER.md | Missing input can block verification, not prove failure. |
| 24 | Match reference moments to new footage | Semantic-role correspondence, multi-cue matching and constrained sequence alignment. | REFERENCE-TRANSFER.md; ../conformance/CROSS-CONTENT-VERIFICATION.md | Timestamp or embedding similarity alone is insufficient. |
| 25 | Different duration/topic | Absolute and normalized time, event-role alignment, insertions/deletions and unmatched regions. | REFERENCE-TRANSFER.md | Duration normalization is not semantic matching. |
| 26 | Missing required item | Dependency state, permitted substitution policy and blocked/unverifiable result. | REFERENCE-TRANSFER.md | Never hallucinate missing content. |
| 27 | Separate editing from camera capture | Paired source/output comparison; render-only claims stay descriptive. | REFERENCE-TRANSFER.md; ../facets/VISUAL-MOTION-COMPOSITION.md | May be impossible without source footage. |
| 28 | Portrait versus landscape | Display-normalized and subject-relative coordinates, crop and safe-region analysis. | REFERENCE-TRANSFER.md; ../facets/TEXT-AND-GRAPHICS.md | Some rules require aspect-ratio variants. |
| 29 | Tool per property and accuracy | Tool capability register with benchmark domain, version, thresholds and failure modes. | ../research/TOOL-CAPABILITY-REGISTER.md | Accuracy is task- and dataset-specific. |
| 30 | Properties no tool captures | Known-limitations register and measurable/estimable/human/paired/unsupported classes. | ../research/TOOL-CAPABILITY-REGISTER.md | Unsupported is not impossible in principle. |
| 31 | Exact observation/rule format | Versioned JSON contracts and Draft 2020-12 schemas for capture artifacts, reusable scenarios, observations, constraints and optional semantic event graphs. | ../schemas/CAPTURE-AND-CONSTRAINT-DATA.md; ../schemas/*.schema.json | Pin schema versions per capture; schema validation does not establish factual correctness. |
| 32 | Compact data for AI | Hierarchical progressive disclosure with index, constraint brief, timeline/event map, facet summaries and evidence-on-demand linked to canonical IDs. | ../schemas/CAPTURE-AND-CONSTRAINT-DATA.md; ../specification/SEMANTIC-EVENT-GRAPH.md | Summaries never replace source records; concurrency, exceptions, uncertainty and provenance must survive compression. |
| 33 | How close is close enough | Property-specific metric, tolerance, conditions and uncertainty-aware decision zones. | ../conformance/CROSS-CONTENT-VERIFICATION.md | No universal tolerance. |
| 34 | Compare different content | Compare role-level structure, timing shape, presentation grammar and audiovisual relations separately from literal content. | ../conformance/CROSS-CONTENT-VERIFICATION.md | Only compare dimensions with valid correspondence. |
| 35 | Combine results into pass/fail | Gated multi-criteria logic with mandatory constraints, coverage and inconclusive states. | ../conformance/CROSS-CONTENT-VERIFICATION.md | Do not average away critical failure or missing data. |
| 36 | Everything passes but still looks different | Residual diagnosis, perceptual review, missing-facet discovery and held-out validation. | ../conformance/CROSS-CONTENT-VERIFICATION.md; PROPERTY-REGISTRY.md | Perceptual difference does not identify its cause by itself. |

## Acceptance rule

A question is methodologically addressed only when the operational meaning, source/method family, inputs, evidence, limitations, data representation and validation path are documented. These questions form one connected system, not 36 isolated answers.
