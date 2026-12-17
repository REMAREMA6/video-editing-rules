# Measured comparison: ref vs v6

All numbers come from the finished files only (frames and sound).

## Picture

| measure | ref | v6 |
|---|---|---|
| duration_s | 32.67 | 30.0 |
| shots | 38 | 53 |
| transitions | 36 | 28 |
| flashes | 67 | 45 |
| shake_windows | 29 | 21 |
| mean_transition_frames | 17.8 | 15.4 |
| colour.sat_median | 0.435 | 0.506 |
| colour.hue_median | 218.6 | 96.4 |
| colour.vignette_median | 0.381 | 0.669 |
| colour.bright_median | 78.7 | 75.3 |
| colour.letterbox_share | 0.479 | 0.08 |
| transition kinds | {'flash': 7, 'glitch': 1, 'soft': 4, 'spin_blur': 5, 'zoom_blur': 7, 'zoom_move': 12} | {'flash': 1, 'soft': 8, 'spin_blur': 5, 'zoom_blur': 5, 'zoom_move': 9} |

### Zoom-type transitions (zoom blur + zoom move), medians

| measure | ref | v6 |
|---|---|---|
| count | 19 | 14 |
| frames | 14 | 6.0 |
| strength | 0.984 | 0.96 |
| radial_bias | 0.073 | 0.091 |
| zoom | 0.074 | 0.06 |
| rotation_deg | 1.65 | 0.845 |
| colour_split_px | 2.2 | 8.1 |

ref: a run of 12 transitions starting at 10.4 s repeats at 20.233 s.

## Sound

| measure | ref | v6 |
|---|---|---|
| tempo_bpm | 99.4 | 129.2 |
| sound events found | 15 | 16 |
| speech segments | 1 | 1 |

Non-music sounds in ref: {'Speech': 4}

Non-music sounds in v6: {'Speech': 5}

### Speech in ref
- 5.37–7.46 s: Someones, they don't like me, but...

### Speech in v6
- 2.72–6.82 s: Maybe someone who don't like me, but because maybe I'm too good.
