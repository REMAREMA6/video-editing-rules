# F02–F04 — Temporal Structure, Transitions, and Pacing

**Status:** Proposed v1  
**Purpose:** Capture the temporal organization visible in a finished video without treating a detector's scene labels as unquestionable editorial truth.

## F02 — Temporal structure and segmentation

### Properties
- candidate and confirmed shot/segment boundaries;
- segment start/end frame index and PTS;
- segment duration in source timebase and derived seconds;
- ordered segment list and count;
- boundary type and review status;
- uncertainty interval or frame tolerance.

### Procedure
1. Decode in presentation order and preserve per-frame PTS.
2. Run one or more frame-difference methods (e.g. HSV/content difference, histogram difference, perceptual hash, threshold/fade detector).
3. Preserve per-frame scores and detector parameters.
4. Build candidate boundaries; do not automatically equate each candidate with an editorial cut.
5. Inspect a dense frame window around every candidate.
6. Confirm, reject, or mark uncertain; retain adjacent evidence frames.
7. For difficult cases, use an independent detector or human review.
8. Store boundary convention explicitly (e.g. first frame belonging to new segment).

### Sampling
Discovery may use a reduced frame rate only if missed-event risk is stated. Final boundaries must be checked at native frame/PTS resolution where the tolerance requires it. Short flashes and one-frame inserts require native-rate inspection.

### Failure modes
Fast camera motion, flashes, strobe, exposure changes, animated overlays, dissolves, fades, repeated frames, compression artifacts, and abrupt object movement can trigger false positives or hide real edits. A detector's minimum scene duration can suppress short shots; preserve that parameter.

## F03 — Transitions and temporal appearance

### Properties
- transition candidate type: hard change, fade to/from black, fade to/from non-black, dissolve-like blend, wipe-like spatial reveal, other/unknown;
- start/end PTS and duration;
- frame-by-frame change trajectory;
- spatial or luminance evolution where measurable;
- classification evidence and confidence.

### Procedure
1. Inspect a dense sequence around the boundary, including frames before and after.
2. Measure frame difference and luminance/colour change over time.
3. For dissolve candidates, examine whether both outgoing and incoming content coexist in intermediate frames; do not infer the exact blend operator if unavailable.
4. For wipes, track the spatial boundary/region progression.
5. For fades, measure signal trajectory under a known colour interpretation where possible.
6. Distinguish an editorial transition from a camera exposure/lighting event or content change if evidence permits; otherwise mark ambiguous.
7. Do not label a named software preset or exact parameter based only on appearance.

### F04 — Pacing and rhythm

### Properties
- ordered segment-duration series;
- cuts per declared time window;
- duration distribution (minimum, maximum, median, quantiles, spread);
- repeated/alternating duration patterns;
- event density;
- cut-to-audio-onset/beat offsets where audio evidence exists.

### Procedure
1. Derive pacing only from validated segmentation.
2. Declare time window, inclusion rules, and boundary convention for rate metrics.
3. Preserve the ordered duration sequence; do not publish only a mean.
4. If beat alignment is analysed, separately capture audio beat/onset candidates and record the event method.
5. Calculate signed offsets using a declared convention (positive means visual cut occurs after audio event, or another explicitly stated convention).
6. Avoid claiming intentional rhythm from coincidence or one event.

## Verification
- Boundary precision/recall may be computed only against a human-reviewed reference annotation with a declared tolerance.
- Compare transition intervals and trajectories, not merely labels.
- Compare pacing using the same segment definition, time window, and timebase; report distribution and sequence differences.
- Mark not-comparable when time alignment or segmentation definitions differ.

## Evidence
Retain decoded frames around each event, per-frame detector metrics, full detector configuration, tool/version, event annotation, reviewer decisions, and timing conversion.
