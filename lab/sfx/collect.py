"""Collect real sound effects from Mixkit (free licence) on GitHub Actions.
  python collect.py index            -> writes sfx_index.json: every (title, id, url) found on the category pages
  python collect.py fetch ID:name .. -> downloads those previews, checks each (duration, loudness, speech via whisper tiny), writes sfx_report.json
Every sound is checked before use (we transcribe everything we use).
"""
import re, sys, json, urllib.request, subprocess, pathlib, html

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}
BASE = "https://mixkit.co/free-sound-effects/"
PAGES = ["cinematic/", "cinematic/?page=2", "cinematic/?page=3", "cinematic/?page=4", "whoosh/", "whoosh/?page=2", "swoosh/", "movie/",
         "crowd/", "applause/", "cheering/", "stadium/", "sport/", "bass/", "impact/", "riser/", "transition/", "hit/"]
URL = re.compile(r"https://assets\.mixkit\.co/active_storage/sfx/(\d+)/\d+-preview\.mp3")

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()

def index():
    out, raw = {}, None
    for pg in PAGES:
        try:
            t = get(BASE + pg).decode("utf8", "replace")
        except Exception as e:
            print("skip", pg, e); continue
        if raw is None and URL.search(t):
            i = URL.search(t).start(); raw = t[max(0, i - 700):i + 300]
        for m in URL.finditer(t):
            i = m.start()
            seg = t[max(0, i - 900):i + 200]
            tm = re.findall(r'(?:title-value|data-title|aria-label|alt)="([^"]{4,80})"', seg)
            out.setdefault(m.group(1), {"id": m.group(1), "url": m.group(0), "title": html.unescape(tm[-1]) if tm else "", "page": pg})
        print(pg, len(out), flush=True)
    json.dump(list(out.values()), open("sfx_index.json", "w"), indent=1)
    open("sfx_raw_sample.txt", "w").write(raw or "no preview url found")
    print("found", len(out))

def fetch(items):
    from faster_whisper import WhisperModel
    wm = WhisperModel("tiny", device="cpu", compute_type="int8")
    pathlib.Path("sfx_files").mkdir(exist_ok=True)
    rep = []
    for it in items:
        sid, name = it.split(":", 1)
        url = f"https://assets.mixkit.co/active_storage/sfx/{sid}/{sid}-preview.mp3"
        p = f"sfx_files/{name}.mp3"
        open(p, "wb").write(get(url))
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
        vd = subprocess.run(["ffmpeg", "-nostdin", "-i", p, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
        mx = re.search(r"max_volume: (-?[\d.]+) dB", vd); mean = re.search(r"mean_volume: (-?[\d.]+) dB", vd)
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "f32le", "-ar", "16000", "-ac", "1", "-"], capture_output=True).stdout
        import numpy as np
        segs, _ = wm.transcribe(np.frombuffer(raw, np.float32), language="en")
        txt = " ".join(s.text.strip() for s in segs)
        rep.append({"name": name, "id": sid, "seconds": round(dur, 2), "max_db": mx and float(mx.group(1)), "mean_db": mean and float(mean.group(1)), "speech": txt})
        print(rep[-1], flush=True)
    json.dump(rep, open("sfx_report.json", "w"), indent=1)

if __name__ == "__main__":
    index() if sys.argv[1] == "index" else fetch(sys.argv[2:])
