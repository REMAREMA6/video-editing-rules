# Property Registry and Discovery Method

**Status:** Proposed v1 governance method  
**Purpose:** Maintain an extensible inventory of video properties without pretending a static list can be exhaustive.

## 1. A registry is a controlled vocabulary

Every accepted property receives a stable identifier and versioned definition:
- identifier, preferred label, synonyms and facet;
- operational definition and scope;
- data type, unit, value domain and unknown states;
- evidence class: direct, derived, inferred, declared or human-annotated;
- required asset/stream and temporal/spatial granularity;
- applicable method contracts;
- evidence and provenance requirements;
- confounders, uncertainty and failure modes;
- validation procedure and maturity;
- relations to broader, narrower or dependent properties.

A property name without an operational definition is not a capture requirement.

## 2. Keep five registries distinct

1. Property concepts: what is described.
2. Method contracts: how it is captured.
3. Controlled vocabularies/ontologies: allowed labels and relations.
4. Tool implementations: software that implements a method.
5. Constraint types: how observations become verifiable requirements.

Do not bind a property permanently to one tool. Multiple implementations may satisfy the same method contract if validated.

## 3. Discovering missing properties

Use a recurring residual-analysis process:
1. Review in-scope phenomena that have no property definition.
2. Group systematic disagreements between annotators or methods.
3. Cluster false positives and false negatives by recurring cause.
4. Inspect verification residuals that remain after current constraints pass.
5. Use open coding to name recurring phenomena when vocabulary is unknown.
6. Search standards, technical literature and established taxonomies for terminology and methods.
7. Operationalize the candidate so trained annotators or implementations can apply it consistently.
8. Pilot it across representative material, edge cases and negative cases.
9. Approve, revise, merge, split or reject it with a recorded rationale.

This combines established content-analysis and annotation-development practice. It does not make the property universe enumerable once and for all.

## 4. Codebook stabilization and reliability

For qualitative or semantic properties:
- begin with exploratory open coding when categories are not yet known;
- preserve original annotator language and evidence;
- group labels only when definitions and boundaries are defensible;
- create a codebook with inclusion/exclusion criteria and ambiguity guidance;
- independently annotate a shared subset;
- select an agreement statistic appropriate to coder count, missingness, measurement level and prevalence;
- revise the codebook and retain its version history;
- preserve original disagreements and adjudicated labels separately.

Do not rely on percent agreement alone when chance agreement or prevalence imbalance matters. Cohen's kappa, Krippendorff's alpha, Gwet's AC or another statistic may be appropriate depending on the design. Record the rationale and assumptions.

## 5. Property maturity

- candidate: discovered, not operationalized;
- defined: operational meaning and scope exist;
- method_proposed: method and evidence contract exist;
- pilot_validated: tested on a documented pilot set;
- accepted: supported for the declared operational scope;
- restricted: usable only under stated preconditions;
- deprecated: retained for compatibility, not recommended for new captures.

Maturity belongs to the property-method pair when reliability depends on the method.

## 6. Completeness is scoped

A registry can be complete for a declared task profile, not for every conceivable video. Each capture profile declares:
- downstream purpose;
- mandatory and optional facets;
- required temporal/spatial coverage;
- semantic depth and annotation policy;
- acceptable uncertainty;
- exclusions and unsupported properties.

Agents must not claim that all video properties were captured. They may claim that all required properties in a named profile/version were captured to stated coverage and validation criteria.

## 7. Governance

Any new or changed property requires a change proposal, authoritative terminology review, definition, method contract, backward-compatibility analysis, tests, validation evidence, reviewer decision and version history.

A new property is not added merely to explain one unexplained output. First determine whether the discrepancy is a reusable construct, exception, data-quality issue or comparison mismatch.
