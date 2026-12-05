# F12–F14 — Temporal Effects, Visible Effects, and Quality

**Status:** Proposed v1  
**Purpose:** Capture temporal transformations, visible effect outcomes, and quality under declared methods.

## F12 — Speed and temporal effects

### Observable properties
- repeated/duplicated frame sequences;
- freeze/hold intervals;
- irregular presentation intervals;
- apparent motion-rate changes;
- cadence patterns and frame interpolation artifacts;
- reverse-like temporal ordering where observable;
- source-to-output speed ratio when paired footage and correspondence exist.

### Procedure
1. Inspect frame hashes, decoded frame similarity, and per-frame PTS.
2. Distinguish repeated source content from repeated frames caused by encoding/cadence conversion where possible.
3. Detect freeze candidates and inspect native frames around start/end.
4. Estimate apparent motion-rate change from tracked features only with a stable track and known PTS intervals.
5. If source footage is available, establish source/output correspondence before estimating speed transformation.
6. Without paired source, do not assert an exact speed multiplier or editing operation from apparent motion alone.

## F13 — Visible effects

### Candidate properties
- blur/sharpness and edge spread;
- glow/halo and bloom-like appearance;
- vignette and spatial luminance falloff;
- geometric distortion;
- noise/grain and compression artifacts;
- visible stabilization/crop changes;
- overlay/particle effects and other tracked regions.

### Procedure
1. Define each effect property operationally; avoid vague labels without measurable criteria.
2. Use task-specific signal descriptors and representative frames.
3. Record spatial and temporal extent, measurement parameters, and preprocessing. Record source effect parameters only when supplied by project/source metadata; never invent them from the rendered appearance.
4. Distinguish measured appearance from causal attribution.
5. If multiple causes can produce the same appearance, preserve alternatives or mark cause unknown.

A detector for blur, glow, or distortion is not accepted solely because it returns a score. Its test data, calibration, failure modes, and human-review procedure must be documented.

## F14 — Perceptual quality and comparison

### Technical quality properties
- resolution and scaling artifacts;
- compression/blocking/ringing;
- blur/noise/banding;
- clipping and colour errors;
- audio clipping, distortion, noise, and dropout;
- sync errors and playback discontinuities.

### Objective vs subjective
Objective signal metrics are useful only for their intended comparison conditions. Reference-based metrics require compatible alignment and assumptions. No-reference metrics estimate quality and may not correspond to viewer preference. Subjective assessment requires controlled viewing/listening conditions and a documented protocol.

ITU-R BT.500 provides methodologies for subjective assessment of television image quality, including test requirements, grading scales, and viewing conditions. It is not a universal measure of editing-style similarity.

### Procedure
1. Define the question: technical impairment, perceptual quality, or reference similarity.
2. Align reference and test material where the chosen method requires it.
3. Record display/audio conditions, scaling, colour management, and test protocol.
4. Select objective measures only for the intended signal class and task.
5. Conduct human assessment when semantic or perceptual judgement is required.
6. Preserve individual ratings and aggregation method; do not publish only a mean when disagreement is material.
7. Report not-comparable if alignment or viewing conditions invalidate the comparison.

## Verification
Use facet-specific tolerances. A freeze-frame detector, blur score, and subjective quality rating cannot be collapsed into one universal equivalence score. Report technical conformance, perceptual assessment, and capture coverage separately.
