# Measured comparison: ref vs v8

All numbers come from the finished files only (frames and sound).

## Picture

| measure | ref | v8 |
|---|---|---|
| duration_s | 32.67 | 33.3 |
| shots | 38 | 64 |
| transitions | 36 | 31 |
| flashes | 67 | 55 |
| shake_windows | 29 | 25 |
| mean_transition_frames | 17.8 | 18.6 |
| colour.sat_median | 0.435 | 0.266 |
| colour.hue_median | 218.6 | 234.5 |
| colour.vignette_median | 0.381 | 0.241 |
| colour.bright_median | 78.7 | 66.6 |
| colour.letterbox_share | 0.479 | 0.58 |
| transition kinds | {'flash': 7, 'glitch': 1, 'soft': 4, 'spin_blur': 5, 'zoom_blur': 7, 'zoom_move': 12} | {'soft': 9, 'spin_blur': 3, 'zoom_blur': 5, 'zoom_move': 14} |

### Zoom-type transitions (zoom blur + zoom move), medians

| measure | ref | v8 |
|---|---|---|
| count | 19 | 19 |
| frames | 14 | 4 |
| strength | 0.984 | 0.336 |
| radial_bias | 0.073 | 0.083 |
| zoom | 0.074 | 0.075 |
| rotation_deg | 1.65 | 1.22 |
| colour_split_px | 2.2 | 0.6 |

ref: a run of 12 transitions starting at 10.4 s repeats at 20.233 s.

## Sound

| measure | ref | v8 |
|---|---|---|
| tempo_bpm | 99.4 | 99.4 |
| sound events found | 15 | 16 |
| speech segments | 1 | 1 |

Non-music sounds in ref: {'Speech': 4}

Non-music sounds in v8: {'Speech': 6, 'Male speech, man speaking': 1}

### Speech in ref
- 5.37–7.46 s: Someones, they don't like me, but...

### Speech in v8
- 4.46–10.04 s: Maybe it's someone who doesn't like me, but because I'm maybe having too good.
