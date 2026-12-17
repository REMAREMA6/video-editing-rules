"""Makes lab/v4/v9_edit.py from v8_edit.py. Same picture as v8; only the sound pass changes.

Why: Gemini's sound study of the reference and of v8 (lab/gemini/out/ref_S2.txt, v8_S2.txt, v8_vs_ref_V1.txt) and the measured
residual of the reference (lab/measure/SOUND_FINDINGS.md) agree on three things v8 lacks:
  1. in the reference the sweeps/whooshes lead the cut and the hits land on it; v8 put everything on the cut
  2. the reference keeps heavy low hits going through the whole second half; v8 thins out to a plain beat after ~24 s
  3. the reference ends on a final bass/whoosh hit; v8 just lets the song run out
Not copied: the reference's channel outro card, its clip choices, or its exact timings (story first, issue #4).
Each replacement must match exactly once, so a change to v8_edit.py cannot slip through unnoticed.
"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "v8_edit.py").read_text()

def sub(old, new):
    global src
    assert src.count(old) == 1, "not found exactly once: " + old
    src = src.replace(old, new)

sub('out_path = HERE / "v8_edit.mp4"', 'out_path = HERE / "v9_edit.mp4"')
sub('HERE / "v8_plan.json"', 'HERE / "v9_plan.json"')
sub('SFX_GAIN = 0.55', 'SFX_GAIN = 0.7')
# 1. sweeps lead the cut by 0.25 s (hits stay on the cut)
sub('ev("whoosh_B", t0, 1.3, 0.8, center=True)', 'ev("whoosh_B", t0 - 0.25, 1.3, 0.8, center=True)')
sub('ev("whoosh_B", t0, 1.3, 0.5, center=True)', 'ev("whoosh_B", t0 - 0.25, 1.3, 0.5, center=True)')
sub('ev("fastwhoosh_F", t0, 1.7, 0.85, center=True)', 'ev("fastwhoosh_F", t0 - 0.25, 1.7, 0.85, center=True)')
sub('ev("tunnel_G", t0, 2.4, 0.7, center=True)', 'ev("tunnel_G", t0 - 0.25, 2.4, 0.7, center=True)')
# 2. heavy low hits on the H and I cuts, in both passes
sub('        ev("crowd_win_H" if t0 < drop_t + 10 else "chant_H", t0 - 0.2, 3.6, 0.8)\n',
    '        ev("crowd_win_H" if t0 < drop_t + 10 else "chant_H", t0 - 0.2, 3.6, 0.8)\n        ev("bass_G", t0, 1.1, 0.8)\n')
sub('        ev("rumble_I", t0, min(3.0, t1 - t0 + 0.5), 0.45)\n',
    '        ev("rumble_I", t0, min(3.0, t1 - t0 + 0.5), 0.45)\n        ev("bass_trans", t0, 1.6, 0.6)\n')
# 3. a closing hit about 1.6 s before the end, where the iris closes
sub('        ev("bell_J", t0 + 0.8, 5.0, 0.7)\n',
    '        ev("bell_J", t0 + 0.8, 5.0, 0.7)\n        ev("impact_E", TOTAL - 1.6, 1.5, 0.75)\n')

(HERE / "v9_edit.py").write_text(src)
print("wrote", HERE / "v9_edit.py")
