# F15 — Semantic and Narrative Annotation

**Status:** Optional proposed v1 facet; human/model-assisted  
**Purpose:** Capture meaning-level annotations when a downstream task explicitly requires them. These annotations are not treated as objective signal measurements.

## Scope
Potential annotations include:
- people, objects, locations, and visible entities;
- actions and interactions;
- events and scene descriptions;
- narrative segments or topic changes;
- speaker identity labels where lawful and necessary;
- emotional or stylistic interpretation only when the task defines the label set and evidence protocol.

## Unitization and sampling

Choose units from the task: entity instance, action/event interval, utterance, shot/segment, scene, narrative beat or whole section. Units may be nested or overlapping. Declare boundary rules, inclusion/exclusion criteria, treatment of ambiguous and off-screen events, and whether the task requires exhaustive annotation or a documented sample. For sampled annotation, define the sampling frame and missed-event risk before coding; do not infer whole-video absence from sparse samples. Preserve native PTS/timebase and spatial selectors; categorical labels have no physical unit, while durations and geometry retain their declared units.

## Procedure
1. Declare the ontology or label vocabulary before annotation.
2. Define temporal/spatial scope for each label.
3. Record whether the annotation is model-generated, human-authored, or human-reviewed.
4. Preserve model name/version, prompt/configuration where relevant, confidence output, and exact evidence frames/audio intervals.
5. Separate literal visible/audible facts from interpretation.
6. Require human review for ambiguous, consequential, or identity-sensitive labels.
7. Preserve disagreement and alternative interpretations rather than forcing false certainty.

## Restrictions and limitations
- Do not infer a person's identity from appearance unless a lawful, explicit, appropriate source and task support it.
- Do not infer hidden intent, personality, relationship, or off-screen events from a short clip.
- A model-generated description is not ground truth.
- Narrative segmentation is ontology- and task-dependent; there is no universal objectively correct scene/story partition.
- Semantic labels must not be used to overwrite direct visual/audio observations.

## Evidence and uncertainty

Retain the codebook/version, unitization rules, annotator/model provenance, exact frame/audio evidence, temporal and spatial selectors, alternatives, confidence meaning (if calibrated), disagreement and adjudication history. Separate observed entities/actions from interpretive labels and record uncertainty for identity, event boundaries and semantic role.

## Verification
Use a declared annotation guide and reviewer protocol. Evaluate agreement with an independently annotated reference set where appropriate. Report label-level precision/recall or agreement statistics only when the reference set and annotation policy are documented.
