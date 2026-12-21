# Tools

One line per script. Each line comes from the script's own header. Nothing was moved: the workflows depend on these paths.

The workflows (`.github/workflows/`) trigger on pushes to branch `edit-lab`. On other branches they run only when started by hand.

## Measuring a finished video (`lab/measure/`)

| Script | What it does |
|---|---|
| `measure_video.py` | Visual measurement of a finished edit. Reads only the decoded frames; does not care which editor made the video. |
| `measure_audio.py` | Sound measurement of a finished edit, independent of any tool. |
| `residual.py` | Finds which sounds the editor added on top of the song. |
| `compare.py` | Compares two measured edits (reference and ours) and writes a plain-language report. |
| `run.py` | Runs the measurements for a job file. Used by the `measure-edit` workflow. |
| `sheets.py` | Makes frame sheets for checking edits by eye. Used by the `frame-sheets` workflow. |

## Asking Gemini and checking it (`lab/gemini/`)

| Script | What it does |
|---|---|
| `gemini_ask.py` | Asks Gemini on the web a question through the Codespace browser. |
| `gemini_upload_ask.py` | Starts a new Gemini chat, uploads a local file, then asks a question about it. |
| `measure_ref.py` | Direct measurements of a finished edit (cuts, flashes, beats, tempo) to check Gemini's answers against. |
| `motion_ref.py` | Motion measurements: camera shake and apparent speed changes. |
| `cmp/run.sh` | Uploads our v4 edit and asks the comparison questions Q1 to Q4. |
| `cmp/diag.sh` | Checks that the browser's debug port answers. |

## Browser (`lab/browser/`)

| Script | What it does |
|---|---|
| `start_browser.sh` | Starts a persistent Chromium with a saved profile and a debug port. |
| `cdp.py` | Attaches to that browser, does one thing, detaches. |
| `remote_browser.sh` | Shows the Codespace's Chromium on a web page so Victor can sign in from his phone. |
| `paste.html` | A web page used with the remote browser. Its header gives no description. |

## Sound effects (`lab/sfx/`)

| Script | What it does |
|---|---|
| `collect.py` | Collects real sound effects from Mixkit (free licence) on GitHub Actions. Used by the `collect-sfx` workflow. |
| `grab.py` | Opens a soundboard page in the real browser, presses play and saves the audio it loads. |

## Building and rendering (`lab/`)

| Script | What it does |
|---|---|
| `analyze.py` | Analyses the song (beats, energy) and the footage (shots, motion). |
| `build_project.py` | Builds an edit project file from the analysis. |
| `render.py` | Renders `lab/work/project.json` to an mp4 and writes every property value at every frame. |
| `am/am_render.py` | Renders an Alight Motion XML project with substitute media. |
| `am/build_slots.py` | Fills every media slot of an Alight Motion project with footage we have, and fits a song. |
| `am/run_parts.sh` | Runs the Alight Motion render in parts. |

## Versions of our Ronaldo edit (`lab/v3`, `lab/v4`, `lab/v8`)

| Script | What it does |
|---|---|
| `v3/aura_edit.py` | Beat-first edit: one player, one song. |
| `v3/an3.py`, `v3/measure.py`, `v3/stills.sh`, `v3/xfer.sh` | Version 3 analysis, measuring (cuts from pixels, beats from the edit's own audio), stills, and pushing files to a branch. |
| `v4/v4_edit.py`, `v4/v5_edit.py` | Our versions 4 and 5 of the "Montagem Tomada" Ronaldo edit. |
| `v4/v5run.sh`, `v4/fin5.sh`, `v4/fine.sh` | Run and check version 5; extract fine frames around a moment. |
| `v4/v6_mix.sh` | Version 6: version 5 picture with the real commentator call added. |
| `v4/v7_edit.py` | Version 7, changed after the measured comparison. Built by the `render-edit` workflow. |
| `v4/v8_edit.py` | Version 8: built from our clips and our story through the mental model. Built by the `render-v8` workflow. |
| `v4/v9_sound.py` | Makes version 9 from version 8; only the sound changes. Built by the `render-v9` workflow. |
| `v4/hit_strips.py`, `v4/song_an.py`, `v4/src_shots.py` | Frame strips around key moments; song analysis; splitting source clips into shots. |
| `v8/mkreel.sh` | Makes a raw reel of our clips with no effects, so Gemini can watch our footage. |
