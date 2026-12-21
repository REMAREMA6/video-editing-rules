# Measured comparison: ref vs v7

All numbers come from the finished files only (frames and sound).

## Picture

| measure | ref | v7 |
|---|---|---|
| duration_s | 32.67 | 39.47 |
| shots | 38 | 73 |
| transitions | 36 | 43 |
| flashes | 67 | 67 |
| shake_windows | 29 | 17 |
| mean_transition_frames | 17.8 | 13.5 |
| colour.sat_median | 0.435 | 0.269 |
| colour.hue_median | 218.6 | 223.0 |
| colour.vignette_median | 0.381 | 0.258 |
| colour.bright_median | 78.7 | 60.3 |
| colour.letterbox_share | 0.479 | 0.584 |
| transition kinds | {'flash': 7, 'glitch': 1, 'soft': 4, 'spin_blur': 5, 'zoom_blur': 7, 'zoom_move': 12} | {'soft': 24, 'spin_blur': 3, 'zoom_blur': 4, 'zoom_move': 12} |

### Zoom-type transitions (zoom blur + zoom move), medians

| measure | ref | v7 |
|---|---|---|
| count | 19 | 16 |
| frames | 14 | 11.5 |
| strength | 0.984 | 0.796 |
| radial_bias | 0.073 | 0.035 |
| zoom | 0.074 | 0.074 |
| rotation_deg | 1.65 | 1.975 |
| colour_split_px | 2.2 | 3.0 |

ref: a run of 12 transitions starting at 10.4 s repeats at 20.233 s.

## Sound

| measure | ref | v7 |
|---|---|---|
| tempo_bpm | 99.4 | 99.4 |
| sound events found | 15 | 18 |
| speech segments | 1 | 6 |

Non-music sounds in ref: {'Speech': 4}

Non-music sounds in v7: {'Speech': 6, 'Male speech, man speaking': 1}

### Speech in ref
- 5.37–7.46 s: Someones, they don't like me, but...

### Speech in v7
- 0.0–2.38 s: La vida, la vida es un paro ser
- 4.14–8.56 s: Maybe someone don't like me, because maybe I'm too good
- 8.56–14.36 s: La vida, la vida es un paro ser
- 14.36–28.0 s: La vida, la vida es un paro ser
- 34.61–35.35 s: Paro ser
- 36.61–37.87 s: Paro ser
