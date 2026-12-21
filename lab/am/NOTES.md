# Alight Motion project files: what we learned (lab notes)

Source project used: `full cr7 edit by. ROBO EDITS` from https://github.com/boiniArun2006/am-xml
(`others/robo-edits/full_cr7_edit_by._ROBO_EDITS.xml`). It is not copied here; fetch it from there.

## How the format resolves (checked against the file, not assumed)

| Thing | Rule | Evidence |
|---|---|---|
| Time | All times in ms. Layer visible for `startTime <= t < endTime`. | Layer ranges line up end to end (e.g. 6266-6900, 6900-8199). |
| Draw order | Document order: first child = bottom. | Adjustment ("lift") and mask layers come after the layers they affect. |
| Keyframe time | `kf t` is 0..1 across the layer's own start..end. | All t values are 0..1, and long and short layers both use them. |
| Easing | The `e` on a keyframe shapes the segment arriving at it. `cubicBezier x1 y1 x2 y2` as in CSS. | First keyframes never carry `e`; later ones do. |
| Transform | `T(location + pivot) · R(rotation) · S(scale) · T(-pivot)`. Location is where the layer centre sits; pivot is only the point it scales and rotates about. | With this rule the masked text copy and its outline copy coincide exactly (723 + 635 = 1358). The first guess, `T(location) R S T(-pivot)`, put them 635 px apart. |
| Parenting | `parent="id"`: the child lives in the parent's centred local space. Nulls (`nullobj`) carry transform only. | Children have small offsets like (26.9, 64.6) from the parent. |
| Shapes | `.rect` / `.circle`; `property size` is the half-width and half-height. | 1080x1350 scene with a full-frame shape of size 540,675. |
| Media | `fillVideo` / `fillImage`. Source time = `inTime + (t - start) * speed`; `outTime` is the source out point. | 734f0af5: 1265 ms on screen x 0.581 speed = 735 ms, against outTime 720. |
| Pre-comps | `embedScene` holds a full `scene` (its own size and time). Its content is centred on the layer. | Inner scenes of 2482x1446, 1440x1440, etc. |
| Text size | Pixel size = `size * min(scene w, h) / 270`. | "150 MILLIONS FANS" at size 40 then fills its 2383 px wrap box. Inferred, not confirmed. |
| Masks | `blending="mask"` multiplies everything below it in the same scene by its alpha. | Plasma video, then text mask: plasma shows through the text. |
| Adjustment layers | A shape with the `lift` effect (fill 0) shows the composite beneath it; its other effects then warp that. | Full-frame green rectangles with lift + optics compensation + pinch would otherwise cover the picture. |
| Audio | `gain` 0 on clips. The song was in a hidden reference video (`hidden="true"`), not in the file. | Layer 102410476. |

## This edit's structure (CR7)

- 22.7 s, 1440x1440, 60 fps. Cuts sit on a half-beat grid of a **~139.75 BPM** song (grid phase 240 ms).
- 0-6.27 s: intro. 5 picture slots, each with a 3D-null zoom-in (3.12x to 1x, bezier) and a "fans counter" pre-comp (plasma-filled text + outline text + 5 stacked glows + drop shadow).
- 6.27-20.6 s: main section. Clips of 0.4-1.3 s, speed 0.58x-2.65x, tile (mirrored edges) + motion blur on almost every clip, shake + glitch displacement on some, half-screen white flashes (wipe), lens-warp and pinch adjustment layers, rotating black bars. The 13.77-20.6 s half repeats the 6.9-13.7 s half.
- 20.6-22.7 s: outro. End-card clip, screen-blended light leak, ripple adjustment, fade from white.

## What our renderer does with each effect

Faithful: transforms, keyframes and easing, parenting, pre-comps, masks, screen/overlay blends, opacity, tile (mirror edges), motion blur (sub-frame samples), exposure, hue shift, gaussian blur, wipe.
Approximate (look matched by eye, not by Alight's maths): deepglow2 (bloom), dropshadow, shake2, randomdisplace, opticcompesation, pinchbulge2, bbmaker, circularripple2.
Not done: colorhot, layer shadows/borders, the PNG cut-out overlay (asset not available), the creator's fonts (substituted).

## Substitutions in the first render

- Footage: Blender open movies (Tears of Steel, Sintel trailer, CC-BY) in all 17 video and picture slots.
- Song: Kevin MacLeod "Volatile Reaction" (CC-BY), 152 BPM slowed to 139.75. Measured on the final render: beats sound +98 ms after the cut grid (+89 first half, +109 second), so the picture leads the beat. A comb-fit tempo estimate (154.95) was tested and rejected: it drifted -157 ms by the second half.
- "Texture plasma" and "Overlay 8" are generated. The creator's "ROBO" tag text is replaced with "CR7".

Render: Sanity project `gjyaqzhk` (Video Editing Rules), dataset `production`, files `cr7_template_cc_footage_v1.mp4` (beat +59 ms) and `cr7_template_cc_footage_v2_beatlead.mp4` (beat +98 ms, current).
Per-frame resolved values: `out/cr7_cc.mp4.resolved.jsonl` (one line per frame, every visible layer).
