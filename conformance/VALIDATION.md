# Capture Validation and Conformance

**Status:** Proposed v1  
**Purpose:** Define how to decide whether a capture follows its specification and whether a measured output satisfies a declared constraint.

## 1. Three separate questions

1. **Capture conformance:** Did the agent follow the required capture method and preserve its evidence?
2. **Property result:** What did the measurement or annotation find?
3. **Constraint verification:** Does a new output satisfy a selected property constraint under a compatible method and tolerance?

A correct procedure can produce a negative property result. A positive result does not prove that the capture procedure was complete.

## 2. Validation layers

### A. Asset and stream integrity
- hashes and byte sizes present;
- derivative lineage documented;
- stream inventory complete for the declared task;
- tool output retained;
- selected streams mapped correctly.

### B. Timeline and coordinate integrity
- PTS/timebase retained;
- no silent CFR assumption;
- frame/sample references resolve;
- coordinate origin, dimensions, rotation, and display transform declared;
- stream offsets/discontinuities recorded.

### C. Method conformance
- method matches the facet contract;
- tool/model/version and parameters present;
- required sampling density achieved;
- deviations declared;
- raw outputs retained;
- escalation/review requirements followed.

### D. Observation integrity
- every observation has a property definition, asset/stream, interval/region, unit, method, and status;
- derived values point to raw values and transformations;
- evidence references resolve and integrity checks pass;
- unknown/unavailable/not-observed are not coerced to zero/false.

### E. Inference integrity
- every rule/constraint points to supporting observations;
- contrary evidence and alternative explanations are retained;
- applicability and tolerance are explicit;
- inference method is recorded;
- unsupported production-cause claims are rejected or downgraded.

### F. Coverage
- every in-scope property has a status;
- excluded properties have reasons;
- partial coverage is explicit;
- all required evidence is accounted for.

## 3. Verification result vocabulary

- `pass` — comparable measurement satisfies the declared tolerance;
- `fail` — comparable measurement violates the declared tolerance;
- `partial` — some required comparisons pass but coverage is incomplete;
- `not_comparable` — media, timeline, method, or coordinate mismatch prevents a valid comparison;
- `unknown` — evidence is insufficient to decide;
- `not_applicable` — constraint does not apply under the declared conditions.

Never report `pass` when required properties are unknown or not comparable.

## 4. Tolerances

Each property defines its own tolerance and comparison method. Examples:
- temporal boundary: frame or millisecond tolerance, respecting VFR PTS;
- geometry: pixel or normalized-coordinate distance;
- loudness: LU tolerance under the same measurement standard;
- colour: metric and colour space explicitly declared;
- text: exact/normalized string policy plus timing and geometry tolerance;
- motion: vector/trajectory distance under aligned coordinates and time;
- subjective quality: protocol-specific rating and agreement analysis.

Do not invent a tolerance at comparison time. If none exists, return descriptive difference or unknown rather than pass/fail.

## 5. Negative and adversarial tests

Every method should be tested against:
- missing stream or metadata;
- malformed or conflicting timestamps;
- variable frame rate;
- short one-frame events;
- fast camera movement;
- flashes/strobe/exposure shifts;
- compression artifacts;
- occlusion and scene changes;
- repeated frames/freeze;
- multilingual or low-contrast text;
- overlapping audio sources;
- silence and low-level noise;
- mismatched resolutions/colour spaces;
- partial input/corrupted media;
- tool failure and partial execution.

## 6. Repeatability and reproducibility

- Repeat deterministic procedures and compare outputs.
- For stochastic models, preserve each execution and assess variability.
- Pin tool/model versions and configurations.
- Record hardware/decoder/environment details when they can affect results.
- Maintain a reviewed reference set for threshold tuning and regression tests.
- Do not treat reproducibility as proof of accuracy; accuracy needs an appropriate reference or validation design.

## 7. Conformance report

A report should include specification revision, asset IDs/hashes, scope, facet coverage, scenario executions, deviations, evidence integrity, unresolved issues, verification results, and overall status. Overall status must not conceal a failed or unknown required facet.


## 8. Cross-content verification

When comparing different footage, declare the alignment objective and use the strongest valid correspondence available: source, event, semantic role, structural sequence or coarse normalized progress. Record unmatched intervals, insertions/deletions, warping and uncertainty. Compare only properties with compatible semantics and measurement conditions.

## 9. Overall decision

Use mandatory gates plus separately reported soft criteria, coverage, comparability and uncertainty. Outcomes include pass, fail, partial, blocked, not_comparable and inconclusive. Missing or unknown required properties cannot count as pass. Do not average away a mandatory failure.

## 10. Discrepancy diagnosis

If all current constraints pass but perceptual review finds a difference, verify the test setup, localize the residual, inspect unmatched events and source-record detail, identify missing properties/relations or invalid tolerances, then propose a registry change and validate it on held-out material. Do not patch the specification with a one-off rule.
