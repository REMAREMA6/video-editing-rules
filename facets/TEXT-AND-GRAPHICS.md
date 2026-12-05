# F08–F09 — Text, Captions, and Graphic Overlays

**Status:** Proposed v1  
**Purpose:** Capture text and visible graphic regions from both stream-level timed-text data and decoded images. These are related but distinct sources.

## F08 — Text and captions

### Sources
1. Embedded subtitle/caption/timed-text streams.
2. External sidecar timed-text files.
3. Burned-in text visible in decoded frames.
4. OCR-derived text from titles, labels, credits, and other graphics.

### Properties
- exact text string as extracted, preserving original and normalized form separately;
- language/script if established;
- cue/visibility start and end times;
- cue identifier and stream reference;
- line count, reading order, and segmentation;
- position, size, alignment, and bounding box;
- style attributes where detectable (font-like category, weight, colour, outline, background);
- OCR confidence and review status.

### Procedure
1. Inventory timed-text streams and sidecar files separately from video pixels.
2. Parse standard timed-text formats with a conforming parser; preserve original file and parse output.
3. Run OCR on sampled frames and track text regions across time.
4. Inspect appearance/disappearance and animated changes at denser temporal resolution.
5. Match OCR observations to timed-text cues only when text and timing correspondence support the link.
6. Preserve original OCR string, corrected string, and correction provenance separately.
7. Distinguish "no text detected" from "text not present".

### WebVTT note
W3C WebVTT defines timed cues, timestamps, cue settings, regions, and cue payloads. It is useful for parsing and representing timed text. It does not cover every animated title or arbitrary composited graphic.

## F09 — Graphic overlays and compositing appearance

### Properties
- visible region bounding boxes and masks;
- appearance/disappearance intervals;
- geometry and relative position;
- picture-in-picture region dimensions and placement;
- overlap/occlusion relationships;
- alpha/opacity estimate only where the compositing model and background evidence support it;
- visible animation trajectory.

### Procedure
1. Detect persistent or changing graphic regions.
2. Track geometry and appearance across frames.
3. Record occlusion ordering only where visible evidence supports it.
4. Estimate opacity only with a defensible model/background estimate; otherwise record apparent transparency as qualitative/unknown.
5. Do not claim hidden layer count, editable masks, blend mode, source asset, or editor-specific effect from a flattened image.
6. For source/output pairs, use correspondence and difference analysis as additional evidence, preserving uncertainty.

## Evidence and verification
Retain original timed-text files, parsed cues, OCR crops, full frames, bounding boxes, model/tool versions, tracking data, and review corrections. Verify cue timing and text separately from rendered appearance. Compare graphics by text/content, geometry, timing, and visible style under compatible display conditions.


## Typography and graphic-style capture

For timed text, preserve the source document's styling metadata when a sidecar/embedded track exists. W3C TTML/IMSC and WebVTT define supported timed-text structures and presentation attributes. Netflix's public timed-text guides document professional delivery conventions for subtitle timing and language-specific formatting. These guides are platform/language-specific and must not be generalized as universal video design rules.

For burned-in text and custom graphics, inspect decoded pixels and capture:
- text region geometry and temporal visibility;
- font-family resemblance/classification only where validated;
- measured font size relative to frame dimensions;
- weight, slant, alignment, line spacing and letter spacing where estimable;
- foreground/fill colour and opacity under declared colour interpretation;
- stroke/outline width, colour and join appearance;
- shadow/glow offset, blur and opacity where separable;
- background plate/box geometry, fill, opacity, radius and padding;
- per-word/per-syllable highlighting state and timing;
- icon/graphic path or mask geometry, aspect ratio, palette, semantic parts and animation trajectory.

Exact font identity, vector paths, original alpha, layer stack and source asset are not guaranteed recoverable from a flattened render. Use source files/project data when available; otherwise label raster-derived reconstruction as an estimate. Record separate evidence for OCR text content and visual style.
