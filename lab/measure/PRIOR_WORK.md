# Prior work: capturing an edit from one video to apply it to another

Notes only (2026-12-16). Use any of this if it helps; it isn't required.

| paper | what it does | useful for us | link |
|---|---|---|---|
| Google, "Automatic Non-Linear Video Editing Transfer" (Frey, Chi, Yang, Essa; CVPR 2021 workshop) | Finds the shots in an edited video, reads each shot's style (framing, content type, playback speed, lighting) and puts the same style on new footage. Also patented (US 12,437,782). | Closest to our idea. They measure motion across frames, as our zoom/rotation flow does. | https://arxiv.org/abs/2105.06988 |
| ByteDance, "AutoTransition" (ECCV 2022) | Recommends transitions between shots from picture and music. Dataset built from public editing-app templates. Code and data are public. | A list of transition classes, and a dataset of template edits. | https://github.com/acherstyx/AutoTransition |
| "V-Trans4Style" (NeurIPS 2025) | Recommends transitions to match a production style. AutoTransition++ dataset: 6,000 videos in 5 styles. | Style-labelled examples. | https://arxiv.org/abs/2501.07983 |
| "Edit3K" (2024) | Learns what editing components look like: effects, animation, transitions, filters, stickers, text. | A naming scheme for effect types. | https://arxiv.org/abs/2403.16048 |
| "RefVFX" (CMU + Snap, 2026) | Takes the effect in a reference video and generates it onto a new video. | AI generation, not measurement. Shows the target only. | https://arxiv.org/abs/2601.07833 |

What none of them does, and what this repo adds:
- writes the edit down as readable numbers and rules that do not depend on any editing app;
- measures sound design (voice lines, impacts, risers) next to the picture.
