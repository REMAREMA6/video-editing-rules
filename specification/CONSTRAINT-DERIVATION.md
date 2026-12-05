# Constraint Derivation and Rule Governance

**Status:** Proposed v1 methodology  
**Purpose:** Convert observations into reusable, scoped, verifiable constraints without overfitting one reference or claiming hidden creative intent.

## 1. Keep the levels separate

1. Observation: measured, detected, parsed or human-annotated fact tied to a bounded asset/time/region.
2. Pattern: regularity across observations or repeated units.
3. Inference: interpretation organizing or explaining a pattern.
4. Constraint: scoped proposition selected for downstream verification.
5. Priority: whether the constraint is essential or optional for a declared task.

Do not skip from one observation to a general rule. Do not equate recurrence with intention.

## 2. Operational constraint contract

Every constraint declares:
- stable ID and revision;
- property/facet IDs;
- predicate or relation;
- trigger/precondition;
- target value, interval, sequence pattern or relation;
- scope: whole asset, segment class, event class, track or condition;
- applicability conditions and exclusions;
- hard/soft status and task criticality;
- tolerance and comparison method;
- supporting observations and evidence;
- counter-observations and exceptions;
- derivation method and provenance;
- confidence/uncertainty dimensions;
- conflict/precedence policy;
- verification procedure and status.

A trigger is an explicit predicate over observable conditions, not an informal phrase such as "when it feels right".

## 3. Establishing patterns

### Within-asset description
Capture the complete in-scope sequence and identify recurring structures and exceptions. This supports descriptive claims about that asset only.

### Across-unit replication
Test recurrence across independent units of the same declared class. Units may be shots, sections, speaker turns, graphic instances, music phrases or assets. Define unitization before counting.

### Across-asset replication
For rules intended to generalize, inspect independent reference assets from the target population. Adjacent frames or repeated crops from one shot are not independent samples.

### Held-out verification
Freeze the candidate definition and test it on material not used to discover it. Record coverage, false positives, false negatives, uncertainty and domain shift.

### Sample-size policy
There is no defensible universal repetition count. Required sample size depends on variability, expected effect/acceptable error, independence, prevalence, desired confidence or power, false-positive/negative costs and domain heterogeneity. Use a declared sampling design and power/precision rationale when statistical inference is appropriate. For qualitative work, document coding coverage and saturation reasoning. Never invent a magic minimum such as three repetitions.

## 4. Deliberate choice versus chance

A finished render usually supports the claim that a pattern is present, not that an editor deliberately chose it.

Use distinct statuses:
- observed_regular: recurrence in inspected material;
- supported_constraint: sufficiently stable and useful for the declared task;
- declared_intent: authoritative brief, project data or creator statement explicitly declares intention;
- inferred_intent: interpretation supported by converging evidence but not directly declared;
- intent_unknown: available evidence cannot establish intention.

Do not promote recurrence to declared intent. Repetition, symmetry, beat alignment and visual consistency can arise from convention, coincidence, automation or production constraints.

## 5. Scope and applicability

Each constraint has one or more scope types:
- global: applies across the whole output;
- conditional: applies only when a specified event/material/role occurs;
- segment-local: applies to a defined segment or segment class;
- relational: applies between events or tracks;
- asset-specific: applies only to a named asset or source lineage.

Global claims require whole-scope coverage or a justified sampling design with known missed-event risk. If only a subset was inspected, scope the constraint to that subset or condition.

## 6. Essential versus optional

Keep evidence strength separate from task criticality.

Evidence strength may be direct measurement, repeated observation, inference, declared source or uncertain. Task criticality may be:
- mandatory: failure blocks the declared task;
- important: materially affects the outcome but may be waived;
- optional: desirable, not required;
- diagnostic: useful for review, not a requirement.

Criticality comes from the downstream task brief or authorized governance decision, not model confidence. A high-confidence property can be optional; a low-confidence mandatory property should trigger review or a blocked state.

## 7. Conflict resolution

When constraints conflict:
1. verify they apply to the same subject, interval, track and condition;
2. check for incompatible units, coordinates, alignment or definitions;
3. apply declared hard constraints before soft preferences;
4. apply task-authorized precedence and narrower scope only where policy permits;
5. preserve unresolved conflict if neither has legitimate precedence;
6. never silently average incompatible values or discard a constraint.

Record both constraints, overlapping scope, reason, resolution policy, authority and residual uncertainty.

## 8. Capture completion gates

A capture is complete for a profile only when every mandatory property has a status; required inputs/streams were inspected; sampling and coverage requirements were met; mandatory candidates were resolved or marked unresolved; evidence/provenance are present; uncertainty/limitations are recorded; constraints pass derivation checks; and validation/discrepancy review is complete.

Use complete_with_gaps only when the profile permits it and all gaps are visible. Otherwise return blocked or incomplete.

## 9. Multi-dimensional energy and emphasis

Do not collapse energy into one unqualified scalar. Preserve synchronized channels:
- audio loudness/dynamics and onset density;
- speech activity and prosodic prominence;
- music beat/onset density and structural changes;
- visual motion magnitude/activity;
- cut/transition/event density;
- semantic event salience where annotated.

A composite index requires declared normalization, weights, missing-channel policy, smoothing, calibration set and validation against human ratings. Preserve all component series. Loudness is not narrative intensity; motion is not emotional energy.

## 10. Methodological basis

This combines measurement-system discipline, content-analysis unitization/coding, independent annotation and reliability assessment, replication/held-out validation, and requirements engineering. No single discipline supplies a universal rule-mining algorithm for creative editing patterns; claims remain scoped.
