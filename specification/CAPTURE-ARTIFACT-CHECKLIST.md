# Capture Artifact Checklist

**Status:** Template for a separate per-video artifact. Do not fill this template with actual video findings inside the specification repository.

## Capture manifest
- [ ] Capture ID and creation date
- [ ] Specification repository URI and exact commit/version
- [ ] Declared purpose and downstream use
- [ ] Scope, selected facets, and exclusions
- [ ] Asset IDs, roles, hashes, sizes, and provenance
- [ ] Derivative/proxy lineage, if any

## Media inventory
- [ ] Container and stream inventory
- [ ] Video/audio/timed-text stream identifiers
- [ ] Codec and relevant signal properties
- [ ] PTS/timebase and stream offsets
- [ ] Frame/sample rate and VFR/CFR assessment
- [ ] Coordinate system and display transform
- [ ] Missing or conflicting metadata

## Scenarios and executions
- [ ] Scenario definitions and versions
- [ ] Semantic graph entities/events/relations and annotation provenance, when semantic capture is in scope
- [ ] Execution IDs and input hashes
- [ ] Tool/model/library versions
- [ ] Exact parameters and configuration
- [ ] Sampling plan and actual coverage
- [ ] Logs, errors, deviations, and manual interventions

## Observations
- [ ] Stable observation IDs
- [ ] Facet/property identifiers
- [ ] Asset/stream/subject/track/region references
- [ ] Native time/frame/sample coordinates
- [ ] Raw typed values and units
- [ ] Derived values and transformation provenance
- [ ] Evidence references
- [ ] Status, uncertainty, and limitations

## Evidence
- [ ] Evidence IDs and media types
- [ ] Hashes/integrity information
- [ ] Origin and extraction method
- [ ] Tool/version and parameters
- [ ] Temporal/spatial location
- [ ] Retention/access location
- [ ] Redactions and transformation history

## Inferences and constraints
- [ ] Inference IDs and propositions
- [ ] Supporting observations
- [ ] Contradictory evidence and alternatives
- [ ] Applicability conditions and scope
- [ ] Target values/ranges and tolerances
- [ ] Derivation method and uncertainty
- [ ] Status and unresolved issues

## Validation report
- [ ] Required facet coverage
- [ ] Capture-conformance checks
- [ ] Evidence integrity checks
- [ ] Not-observed/unknown/unavailable/conflicting items
- [ ] Verification results, if performed
- [ ] Not-comparable reasons
- [ ] Overall status and limitations

**Storage rule:** The completed checklist and its referenced measurements/evidence belong with the per-video capture artifact, not in this repository.
