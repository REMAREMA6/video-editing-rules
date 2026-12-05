# F05–F06 — Composition, Framing, and Motion

**Status:** Proposed v1  
**Purpose:** Capture spatial arrangement and image motion as observable properties. Do not infer hidden camera or editing operations without paired evidence.

## F05 — Composition and framing

### Properties
- subject/object/region bounding box and centroid;
- width, height, area, frame occupancy, and normalized geometry;
- subject scale and apparent position over time;
- headroom/look-room or other declared spatial relationships, if defined operationally;
- visible crop boundaries and aspect ratio;
- picture-in-picture/region geometry;
- tracking continuity and identity uncertainty.

### Procedure
1. Define the display-frame coordinate system and account for rotation, crop, pixel aspect ratio, and display aspect ratio.
2. Identify the subject/object class or region of interest; record detector/model and version.
3. Store bounding boxes in source pixels and normalized coordinates.
4. Track across frames; preserve track IDs and association uncertainty.
5. Separate detected location from interpretation such as "centered for emphasis".
6. If source footage is available, compare source and output geometry to investigate crop/reframe transformations. Without source footage, record only visible framing.
7. Human-review identity switches, occlusion, partial visibility, and low-confidence regions.

### Units
- pixels in decoded display frame;
- normalized coordinates in [0,1];
- area ratio as fraction or percentage;
- angles only when a defined geometry supports them.

## F06 — Motion

### Observable properties
- sparse feature tracks or dense optical-flow vectors;
- local motion magnitude/direction;
- global image-motion estimate;
- object/region trajectory;
- motion activity over time;
- motion discontinuity or apparent temporal-rate change.

### Procedure
1. Select frame pairs and record their actual PTS separation.
2. Apply an identified optical-flow or feature-tracking method.
3. Record algorithm, implementation/version, parameters, preprocessing, coordinate units, and vector interval.
4. Separate local motion from a robust global motion model only when the method supports that separation.
5. Preserve vector fields or sampled tracks and confidence/error indicators.
6. Review scene cuts, occlusion, motion blur, textureless regions, rolling shutter, parallax, and camera shake as failure conditions.
7. Label "camera pan", "tilt", "zoom", "dolly", or similar only as a qualified inference supported by global geometry and contextual evidence. A global flow field alone may not uniquely identify a physical camera operation.

### Sampling
Fast action requires short PTS intervals. A fixed low frame sample may alias motion or miss reversals. Record frame interval and any interpolation/smoothing.

## Evidence
Retain source frames, coordinate transforms, detections, tracks/flow fields or reproducible summaries, method configuration, model version, and manual corrections.

## Verification
Compare the same subject/region and coordinate conventions over aligned time. Report track loss and unmatched regions. For motion, compare time-series descriptors and trajectories under a declared alignment and tolerance; do not compare only average motion magnitude.
