# F07 — Colour and Image Appearance

**Status:** Proposed v1  
**Purpose:** Capture measurable appearance of decoded video while preserving signal interpretation and avoiding unsupported claims about grading tools or settings.

## Properties
- luma/luminance distribution and percentiles;
- black/white levels and clipping indicators;
- contrast descriptors and local contrast;
- chroma/saturation distribution;
- colour histograms and selected colour statistics;
- colour cast/neutral-region estimates when a suitable reference exists;
- shot-to-shot consistency and temporal changes;
- visible image artifacts such as banding, blocking, ringing, noise, blur, and sharpening halos when detectable.

## Preconditions
Capture the F01 signal metadata first: pixel format, bit depth, range, primaries, transfer function, matrix coefficients, HDR metadata, and display transform assumptions. If these are missing or contradictory, preserve raw code-value measurements and explicitly qualify any perceptual/display-referred conversion.

## Procedure
1. Decode frames without unrecorded scaling, tone mapping, or colour conversion.
2. Record decoder and colour-management path.
3. Select frames per shot using a declared strategy; use denser sampling for changing light, animated grading, flashes, or effects.
4. Calculate raw channel/code-value and declared colour-space statistics.
5. If converting to a perceptual space or display-referred luminance, record the transform, white point, viewing assumptions, and version.
6. Preserve distributions and spatial maps where possible; a single mean is insufficient for many appearance properties.
7. Compare within-shot and between-shot values using the same signal interpretation.
8. Review clipping, gradients, skin/neutral regions, and artifacts with representative evidence.

## Standards context
- ITU-R BT.709-6: HDTV signal parameters.
- ITU-R BT.2020-2: UHDTV system parameters.
- ITU-R BT.2100-3: HDR-TV image parameter values, including PQ and HLG.
These recommendations are not interchangeable. Choose the relevant one from signal evidence, not image dimensions alone.

## Limitations
A flattened render does not reveal LUT identity, grading controls, camera white balance, lighting, or source capture profile. Similar output appearance can result from different pipelines. Metrics may be affected by compression, chroma subsampling, bit depth, transfer functions, tone mapping, display transform, and sampling.

## Evidence and verification
Retain source frames, signal metadata, raw and transformed statistics, transform details, per-shot sample list, tool/version, and review notes. Verify only in compatible colour spaces and under declared viewing/display assumptions. Mark comparisons not-comparable when transfer/range/primaries are unknown or incompatible.
