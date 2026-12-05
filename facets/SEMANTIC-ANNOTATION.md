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

## Verification
Use a declared annotation guide and reviewer protocol. Evaluate agreement with an independently annotated reference set where appropriate. Report label-level precision/recall or agreement statistics only when the reference set and annotation policy are documented.
