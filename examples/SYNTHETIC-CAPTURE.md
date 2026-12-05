# Synthetic Capture Example (Non-normative)

**Purpose:** Demonstrate how to record a finding without storing a real video's measurements in this repository. All values below are invented solely to illustrate structure.

## Asset
- asset_id: `asset-example-001`
- role: `reference_render`
- sha256: `0000000000000000000000000000000000000000000000000000000000000000` (placeholder; not a real digest)
- specification_revision: `example-only`

## Scenario
- scenario_id: `scenario-shot-boundary-review`
- facet: `F02`
- question: identify and review candidate shot boundaries
- method: frame-difference discovery followed by dense native-frame inspection
- tool/version: `example-detector 1.0`
- sampling: every decoded frame around each candidate
- required evidence: preceding frame, candidate boundary frame, following frame, detector score trace

## Observation
- observation_id: `obs-example-001`
- property: `shot_boundary`
- status: `captured`
- evidence_class: `direct_observation`
- interval: frame index 149 / source PTS 149 / time_base 1/30
- derived_time_seconds: 4.9667 (derived; retain rational source time)
- classification: `hard_change_candidate_confirmed_by_review`
- uncertainty: boundary localized to the transition between frames 149 and 150
- evidence: `evidence-example-frames-148-151`, `evidence-example-detector-trace`

## Inference (separate from observation)
- inference_id: `inference-example-001`
- proposition: the sequence contains a cut at the reviewed boundary
- basis: adjacent-frame evidence and human review
- alternative explanation: none identified in the inspected frames; this does not establish the original editing software or operation
- status: `accepted_for_this_capture_scope`

## Machine-readable companion

The JSON examples are [synthetic capture artifact](SYNTHETIC-CAPTURE.json) and [standalone synthetic constraint](SYNTHETIC-CONSTRAINT.json). They are illustrative fixtures, not real video findings or a validated benchmark dataset.

## Why this example matters

The observation records what was found and how it was supported. The inference interprets the observation. Neither record claims to know the hidden editor operation, and the example does not become a real capture dataset.
