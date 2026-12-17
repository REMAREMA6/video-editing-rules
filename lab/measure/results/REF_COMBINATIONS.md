# Edit combinations in the reference (YouTube P1Gh6u0MUzo)

Built from `ref_video.json` and `ref_audio.json`: every transition, with the flashes, shakes,
rotation, colour split and black bars measured inside it. Times are seconds in the reference.

| # | Combination | Length | Times | Count |
|---|---|---|---|---|
| 1 | Flash hit: white flash (1-6 frames) + rotation ~2 deg + shake + brightness jump | 9-26 frames | 4.3, 10.4, 11.1, 18.4, 20.2, 20.9, 28.2 | 7 |
| 2 | Spin-zoom punch: zoom blur + big rotation (7-8 deg) + 4 flashes + shake | 14 frames | 11.6, 21.5 | 2 |
| 3 | Zoom-blur hit: zoom blur + rotation ~3 deg + 3 flashes + shake (+ colour split) | 11 frames | 12.2, 22.1 | 2 |
| 4 | Long zoom move: slow zoom + rotation 2-3 deg + colour split + 1-4 flashes + shake | 31-46 frames (1-1.5 s) | 13.5, 15.3, 23.4, 25.2 | 4 |
| 5 | Short zoom move: zoom + rotation 0-2 deg + colour split + 1-3 flashes + shake | 12-15 frames | 16.6, 17.1, 17.7, 19.6, 26.4, 27.0, 27.5 | 7 |
| 6 | Quick spin: spin blur + shake | 4 frames | 15.1, 25.0 | 2 |
| 7 | Soft change: dissolve + small rotation + 1-2 flashes | 10-17 frames | 8.4, 9.6, 12.9, 22.7 | 4 |
| 8 | Intro changes: zoom blur, spin blur, glitch, with colour split; no flashes, no shake, no bars | 1-32 frames | 0.0-4.2 | 7 |
| 9 | Outro: one long zoom move + colour split | 97 frames (3.2 s) | 29.4-32.6 | 1 |

**Repeated block:** the 12 changes from 11.6 to 20.0 s come back at 21.5 to 29.9 s (9.85 s later) with the
same kinds, lengths and rotations. So the drop is one block of effects played twice.

**Shake** only happens inside changes (29 windows, none on their own). **Flashes:** 65 of 67 are inside changes.

**Black bars** come and go from change to change (48% of frames), not as one fixed section.

**Sound on top of the song:** the quote at 5.7-6.4 s, then a shout at 9.0-9.9 s and at 13.7-14.6 s.

Note: many changes sit 100-300 ms from the nearest detected beat. The beat tracker may be off on the
slowed song, so this is not proof that the reference cuts off the beat.
