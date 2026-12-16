# Measured comparison: ref vs v5

All numbers come from the finished files only (frames and sound).

## Picture

| measure | ref | v5 |
|---|---|---|
| duration_s | 32.67 | 30.0 |
| shots | 38 | 53 |
| transitions | 36 | 28 |
| flashes | 67 | 45 |
| shake_windows | 29 | 21 |
| mean_transition_frames | 17.8 | 15.7 |
| colour.sat_median | 0.435 | 0.522 |
| colour.hue_median | 218.6 | 96.7 |
| colour.vignette_median | 0.381 | 0.669 |
| colour.bright_median | 78.7 | 74.4 |
| colour.letterbox_share | 0.479 | 0.081 |
| transition kinds | {'flash': 7, 'glitch': 1, 'soft': 4, 'spin_blur': 5, 'zoom_blur': 7, 'zoom_move': 12} | {'flash': 1, 'soft': 8, 'spin_blur': 5, 'zoom_blur': 5, 'zoom_move': 9} |

### Zoom-type transitions (zoom blur + zoom move), medians

| measure | ref | v5 |
|---|---|---|
| count | 19 | 14 |
| frames | 14 | 6.0 |
| strength | 0.984 | 0.945 |
| radial_bias | 0.073 | 0.09 |
| zoom | 0.074 | 0.06 |
| rotation_deg | 1.65 | 0.885 |
| colour_split_px | 2.2 | 26.5 |

ref: a run of 12 transitions starting at 10.4 s repeats at 20.233 s.

## Sound

| measure | ref | v5 |
|---|---|---|
| tempo_bpm | 99.4 | 129.2 |
| sound events found | 0 | 0 |
| speech segments | 2 | 1 |

Non-music sounds in ref: {}

Non-music sounds in v5: {}

### Speech in ref
- 5.25–7.39 s: Someones they don't like me but
- 30.43–30.67 s: I

(errors: ['panns'])

### Speech in v5
- 2.8–6.78 s: Maybe someone don't like me, but because maybe I'm too good.

(errors: ['panns'])
