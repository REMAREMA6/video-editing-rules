"""Compare two measured edits (reference vs ours) and write a plain-language report.

usage: python3 compare.py RESULTS_DIR REF_NAME OURS_NAME
Reads RESULTS_DIR/<name>_video.json and <name>_audio.json, writes RESULTS_DIR/COMPARE_<ref>_vs_<ours>.md
"""
import sys, json, os, statistics as st
D, R, O = sys.argv[1], sys.argv[2], sys.argv[3]
def load(n, kind):
    p = os.path.join(D, f"{n}_{kind}.json")
    return json.load(open(p)) if os.path.exists(p) else None
rv, ov, ra, oa = load(R, "video"), load(O, "video"), load(R, "audio"), load(O, "audio")
L = [f"# Measured comparison: {R} vs {O}", "", "All numbers come from the finished files only (frames and sound).", ""]

def med(xs): return round(st.median(xs), 3) if xs else None
def tstats(v, kinds):
    t = [x for x in v["transitions"] if x["kind"] in kinds]
    return {"count": len(t), "frames": med([x["frames"] for x in t]), "strength": med([x["strength"] for x in t]),
            "radial_bias": med([x["radial_bias"] for x in t]), "zoom": med([abs(x["peak_zoom"]) for x in t]),
            "rotation_deg": med([abs(x["peak_rot"]) for x in t]), "colour_split_px": med([x["chroma_px"] for x in t])}
if rv and ov:
    L += ["## Picture", "", f"| measure | {R} | {O} |", "|---|---|---|"]
    rs, os_ = rv["summary"], ov["summary"]
    for k in ["duration_s", "shots", "transitions", "flashes", "shake_windows", "mean_transition_frames"]:
        L.append(f"| {k} | {rs[k]} | {os_[k]} |")
    for k in ["sat_median", "hue_median", "vignette_median", "bright_median", "letterbox_share"]:
        L.append(f"| colour.{k} | {rs['colour'][k]} | {os_['colour'][k]} |")
    L.append(f"| transition kinds | {rs['transition_kinds']} | {os_['transition_kinds']} |")
    L += ["", "### Zoom-type transitions (zoom blur + zoom move), medians", "", f"| measure | {R} | {O} |", "|---|---|---|"]
    a, b = tstats(rv, ("zoom_blur", "zoom_move")), tstats(ov, ("zoom_blur", "zoom_move"))
    for k in a: L.append(f"| {k} | {a[k]} | {b[k]} |")
    # repeated blocks: same transition pattern again later
    def sig(v): return [(t["kind"], t["frames"] // 3) for t in v["transitions"]]
    for name, v in ((R, rv), (O, ov)):
        s = sig(v); best = (0, 0, 0)
        for i in range(len(s)):
            for j in range(i + 3, len(s)):
                n = 0
                while j + n < len(s) and i + n < j and s[i + n] == s[j + n]: n += 1
                if n > best[0]: best = (n, i, j)
        if best[0] >= 4:
            t = v["transitions"]; L.append(f"\n{name}: a run of {best[0]} transitions starting at {t[best[1]]['start']} s repeats at {t[best[2]]['start']} s.")
if ra and oa:
    L += ["", "## Sound", "", f"| measure | {R} | {O} |", "|---|---|---|",
          f"| tempo_bpm | {ra['tempo_bpm']} | {oa['tempo_bpm']} |",
          f"| sound events found | {len(ra.get('sound_events', []))} | {len(oa.get('sound_events', []))} |",
          f"| speech segments | {len(ra.get('speech', {}).get('segments', []))} | {len(oa.get('speech', {}).get('segments', []))} |"]
    def classes(a):
        c = {}
        for e in a.get("sound_events", []):
            if e["class"] in ("Music", "Singing", "Drum", "Bass drum", "Snare drum", "Cymbal", "Synthesizer", "Rapping"): continue
            c[e["class"]] = c.get(e["class"], 0) + 1
        return dict(sorted(c.items(), key=lambda x: -x[1]))
    L += ["", f"Non-music sounds in {R}: {classes(ra)}", "", f"Non-music sounds in {O}: {classes(oa)}"]
    for name, a in ((R, ra), (O, oa)):
        L += ["", f"### Speech in {name}"]
        for s in a.get("speech", {}).get("segments", []):
            L.append(f"- {s['start']}–{s['end']} s: {s['text']}")
        if a.get("errors"): L.append(f"\n(errors: {list(a['errors'])})")
out = os.path.join(D, f"COMPARE_{R}_vs_{O}.md")
open(out, "w").write("\n".join(L) + "\n")
print(open(out).read())
