# Capture and Constraint Data Contracts

**Status:** Proposed v1 logical contract; JSON Schemas accompany this document  
**Purpose:** Define a versioned representation for capture observations and downstream constraints.

## 1. Serialization

Use UTF-8 JSON. Each capture artifact conforms to the capture schema; constraints may be embedded or exported as separate documents. Every document declares schema ID/version, stable capture or constraint ID, specification revision and creation timestamp.

Use stable identifiers, explicit enums, typed values and references. Free-form prose cannot be the only representation of a machine-checkable property.

## 2. Capture artifact sections

The top-level capture document contains:
- manifest: purpose, scope, specification commit and asset hashes;
- assets: media and derivative inventory;
- streams: stream IDs, formats, clocks and signal metadata;
- scenarios: reusable scenario definitions;
- semantic_graph (when semantic capture is in scope): entities, events, relations and qualified interpretations;
- executions: actual method runs, tool versions, parameters and deviations;
- observations: atomic findings;
- evidence: retained source/derived evidence;
- inferences: interpretations linked to supporting and contrary evidence;
- constraints: reusable scoped requirements;
- coverage: property-level status and sampling coverage;
- validation: conformance and unresolved issues.

## 3. Observation contract

Each observation includes stable observation ID, property ID/revision, asset/stream, subject/track/region references, temporal selector with native PTS/timebase or sample index/rate, spatial selector and coordinate system when relevant, typed value with explicit value_type and unit where applicable, derived values with source IDs and transformation, evidence references, method/execution, evidence class, status, uncertainty and limitations.

Represent intervals consistently as half-open [start,end) for machine comparisons while retaining source-native boundary semantics. Store native coordinates and convenience seconds. Never replace integer PTS and rational timebase with floating-point seconds alone.

## 4. Constraint contract

Each constraint includes stable ID/revision, property IDs, predicate/operator and target, trigger/precondition, scope/applicability, hard/soft and task criticality, tolerance/metric, evidence/inference references, supporting/contrary observations, conflict policy/precedence, verification method and status.

The schema separates evidence strength from criticality. Do not infer mandatory status from model confidence.

## 5. Progressive disclosure for AI consumption

The canonical artifact remains the source of truth. Generate smaller views:
1. Index view: asset identity, duration, facets, coverage and unresolved items.
2. Constraint brief: mandatory constraints, scope, applicability, tolerances and conflicts.
3. Timeline map: ordered segments and parallel event tracks with compact IDs.
4. Facet summary: key distributions/trajectories and references to full observations.
5. Evidence-on-demand: retrieve exact records and media fragments only when needed.

Every summary field links to source observation/constraint IDs. Compression preserves mandatory constraints, exclusions, ordering/concurrency, units, coordinates, tolerances, evidence strength, uncertainty, conflicts, exceptions, unknown/unavailable/partial statuses and provenance.

Do not use an LLM summary as the only persistent artifact. Do not discard rare but critical events. Use lossless source records and task-aware views.

## 6. Versioning

Schema versions are independent from repository commits. Each capture pins both schema and specification revision. Breaking definition changes require a new property revision and migration policy. Preserve extension fields under namespaced extension objects; do not redefine core semantics. Validate every emitted artifact against the exact schema version and preserve originals during migration.

## 7. JSON Schema limits

JSON Schema validates structure, types, required fields and enumerations. It cannot establish that an annotation is true, alignment correct, inference justified or threshold empirically valid. Those remain method and conformance obligations.
