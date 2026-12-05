# Shared Observation Model

**Status:** Proposed v1 conceptual model  
**Purpose:** Define the concepts that every facet uses so separate capture artifacts remain consistent.

## 1. Entity relationships

```text
Specification revision
  └─ Facet specification
       └─ Scenario definition
            └─ Scenario execution
                 ├─ Observation(s)
                 │    ├─ Evidence artifact(s)
                 │    └─ Derived value(s)
                 └─ Execution log(s)

Observation(s) + evidence + inference method
  └─ Candidate rule/constraint
       └─ Verification run
            ├─ New observations
            └─ Comparison result
```

The specification repository defines these structures and methods. A particular capture artifact instantiates them for a particular asset.

## 2. Core entities

### 2.1 Specification revision
Identifies the exact repository commit or released version used for a capture. Record repository URI, version/tag if any, commit SHA, and capture date. Never identify a method only as "latest".

### 2.2 Asset
A media file or other supplied evidence object. Required fields:
- stable asset ID;
- filename/label as supplied;
- media role (reference render, source footage, replica render, sidecar, project, evidence);
- byte size and cryptographic hash;
- media type/container;
- acquisition/source provenance, if known;
- integrity and availability status.

A derivative is a new asset with a transformation record pointing to its parent asset(s).

### 2.3 Stream
A video, audio, subtitle, timed-metadata, or other stream within an asset. Record stream index/ID, type, codec, language, dimensions or sample properties, time base, start time, duration, and relevant signal metadata where available. Preserve raw probe output.

### 2.4 Timeline
The time coordinate system used to locate an observation. Store original timestamp integer and rational time base wherever possible. A timestamp in seconds may be added as a derived convenience value. For video, retain frame index and PTS; for audio, retain sample index and sample rate. Record stream offsets, discontinuities, and alignment mapping.

### 2.5 Coordinate system
For spatial observations, define:
- origin (normally top-left of decoded display frame);
- x/y axis direction;
- units (pixels, normalized 0–1, degrees, or another declared unit);
- reference dimensions;
- whether coordinates refer to coded frame, displayed frame, crop, or transformed display;
- rotation and aspect-ratio handling.

Preserve source pixel geometry alongside normalized coordinates.

### 2.6 Scenario definition
A reusable inspection plan. Fields:
- scenario ID and version;
- purpose/question;
- selected facets and properties;
- required inputs;
- preconditions and media assumptions;
- sampling plan;
- methods and expected evidence;
- stopping and escalation criteria;
- known exclusions.

A scenario definition is not proof that it was executed.

### 2.7 Scenario execution
One actual attempt to run a scenario. Fields:
- execution ID and scenario reference;
- input asset IDs and hashes;
- toolchain, model, library, and version;
- exact parameters/configuration;
- environment where relevant;
- start/end time and execution status;
- logs and produced artifacts;
- deviations, errors, and manual interventions.

Repeated runs are distinct executions. Do not collapse stochastic outputs into one undocumented result.

### 2.8 Observation
A bounded finding about a property. Fields:
- observation ID;
- asset and stream references;
- facet/property identifiers and definition version;
- subject/object/track/region references where relevant;
- temporal interval or point (native frame/PTS/timebase or sample index/rate);
- spatial region and coordinate system where relevant;
- raw typed value(s), explicit value type, and unit where applicable;
- derived value(s), with derivation provenance;
- method and execution reference;
- evidence references;
- status, uncertainty, and limitations.

An observation should be atomic enough that its time, subject, method, and evidence are unambiguous.

### 2.9 Event and relation

An event is a bounded occurrence on a media timeline, attached to one or more entities/tracks and represented as an instant or interval. A relation links events/entities using a typed relation such as before, overlaps, synchronized_with, accompanies, depicts_or_references or illustrates. Causal and narrative relations require stronger evidence than temporal co-occurrence. Events may overlap and must not be forced into a single sequence.

### 2.10 Evidence artifact
A retained object that allows an observation or inference to be inspected. Examples: original frame, frame sequence, contact sheet, waveform, spectrogram, decoded sample, detector output, OCR crop, probe JSON, reviewer note, or source excerpt.

Record:
- evidence ID and media type;
- parent asset/execution/observation references;
- hash/integrity digest;
- source or derivation;
- capture/extraction method and version;
- exact frame/PTS/sample/interval/region;
- transformation and redaction history;
- storage URI and access/retention policy.

A screenshot of a tool result is weaker than the original machine-readable output plus the exact input and configuration; retain both where practical.

### 2.11 Inference
A documented interpretation derived from one or more observations. It must identify:
- inference ID and proposition;
- input observation/evidence IDs;
- inference method/model/human protocol;
- assumptions and applicability;
- supporting and contradicting evidence;
- uncertainty and alternative explanations;
- status (candidate, accepted, rejected, unresolved).

### 2.12 Rule or constraint
A reusable, scoped proposition that downstream systems may use. It is not a generation recipe. It states an observable property or relationship that a resulting video can be checked against.

Fields:
- rule ID and version;
- facet/property;
- proposition and scope;
- applicability conditions;
- target value/range/pattern and tolerance;
- supporting and contradicting evidence;
- inference reference and method;
- confidence/evidence assessment;
- exceptions, unknowns, and status.

A downstream agent decides how to satisfy a constraint. This repository does not prescribe the editing operation.

### 2.13 Verification run
An execution that applies equivalent capture methods to a new output and compares its observations with a selected rule/constraint. It records alignment, method compatibility, coverage, tolerances, results, and reasons for not-comparable outcomes.

## 3. Evidence and epistemic classes

Use separate fields for evidence class and capture status.

Evidence class:
- `direct_observation` — measured/detected from decoded output;
- `paired_observation` — source and output both available with correspondence established;
- `declared_source` — supplied project, edit list, brief, metadata, or human statement;
- `human_annotation` — a human-coded label or judgement made under a declared annotation protocol; retain annotator/reviewer provenance and disagreement separately;
- `inference` — explanation derived from other evidence;
- `unknown` — available evidence cannot establish the claim.

A declared project setting is evidence of declared configuration, not proof of the rendered result. A rendered appearance is evidence of appearance, not proof of the hidden operation that caused it.

## 4. Capture status vocabulary

- `captured` — adequate evidence covers the declared property and scope;
- `partial` — some evidence exists but coverage or quality is incomplete;
- `not_observed` — the property was not detected in inspected coverage;
- `unknown` — cannot be determined from available evidence;
- `unavailable` — required input, stream, tool, or access is absent;
- `conflicting` — relevant sources disagree;
- `inferred` — supported interpretation, not direct measurement;
- `not_applicable` — property does not apply under declared conditions;
- `excluded` — explicitly outside the declared scope.

Do not treat `not_observed`, `unknown`, `unavailable`, or `excluded` as zero or false.

## 5. Uncertainty dimensions

Do not force all uncertainty into a single opaque score. Where relevant, record:
- temporal precision and boundary uncertainty;
- spatial localization uncertainty;
- measurement error/precision;
- detector/model confidence and calibration status;
- sampling coverage and missed-event risk;
- identity/track association uncertainty;
- semantic ambiguity;
- source/provenance reliability;
- repeatability across executions;
- alternative explanations.

A facet may add a calibrated score only if its meaning and validation are specified.

## 6. Temporal and progressive representations

Store native timestamps and timebases. For cross-duration comparison, normalized progress may be added as a derived coordinate, never as a replacement for absolute time. Store interval relations and concurrency explicitly. A compact AI-facing summary must link to canonical observation/constraint IDs and preserve scope, units, tolerances, uncertainty, exceptions and unknown states.

## 7. Provenance requirements

Every derived value must identify the original input(s), method, version, parameters, units, and transformation. Every inference must point to its supporting and contrary observations. Every verification result must identify the exact rule revision and the capture specification revision used.

## 8. Separation from per-video data

This model belongs in the specification repository. Actual asset IDs, timestamps, measurements, evidence files, and inferred constraints for a particular reference video belong in that video's capture artifact. Examples in this repository must be synthetic, anonymized, or clearly non-normative.
