# Measured comparison: ref vs v7

All numbers come from the finished files only (frames and sound).

## Picture

| measure | ref | v7 |
|---|---|---|
| duration_s | 32.67 | 39.47 |
| shots | 38 | 62 |
| transitions | 36 | 35 |
| flashes | 67 | 44 |
| shake_windows | 29 | 16 |
| mean_transition_frames | 17.8 | 15.4 |
| colour.sat_median | 0.435 | 0.303 |
| colour.hue_median | 218.6 | 225.4 |
| colour.vignette_median | 0.381 | 0.101 |
| colour.bright_median | 78.7 | 39.3 |
| colour.letterbox_share | 0.479 | 0.754 |
| transition kinds | {'flash': 7, 'glitch': 1, 'soft': 4, 'spin_blur': 5, 'zoom_blur': 7, 'zoom_move': 12} | {'soft': 12, 'spin_blur': 5, 'zoom_blur': 12, 'zoom_move': 6} |

### Zoom-type transitions (zoom blur + zoom move), medians

| measure | ref | v7 |
|---|---|---|
| count | 19 | 18 |
| frames | 14 | 6.0 |
| strength | 0.984 | 0.565 |
| radial_bias | 0.073 | 0.18 |
| zoom | 0.074 | 0.065 |
| rotation_deg | 1.65 | 0.605 |
| colour_split_px | 2.2 | 3.25 |

ref: a run of 12 transitions starting at 10.4 s repeats at 20.233 s.

v7: a run of 4 transitions starting at 17.767 s repeats at 34.433 s.

## Sound

| measure | ref | v7 |
|---|---|---|
| tempo_bpm | 99.4 | 99.4 |
| sound events found | 15 | 17 |
| speech segments | 1 | 12 |

Non-music sounds in ref: {'Speech': 4}

Non-music sounds in v7: {'Speech': 6}

### Speech in ref
- 5.37–7.46 s: Someones, they don't like me, but...

### Speech in v7
- 0.0–2.4 s: La vida, la vida son para ser
- 3.32–4.8 s: Vamos a disfrutar la vida
- 4.8–6.9 s: Maybe someone don't like me, but
- 6.9–8.54 s: Because maybe I'm too good
- 8.54–12.3 s: Vamos a disfrutar la vida, la vida son para ser
- 12.3–18.36 s: Para ser, para ser, para ser, para ser
- 18.36–20.86 s: La vida, la vida son para ser
- 21.88–23.44 s: Para ser
- 24.41–28.86 s: La vida son para ser
- 33.5–34.62 s: La vida son para ser
- 34.62–35.32 s: Para ser
- 36.32–38.12 s: Para ser
