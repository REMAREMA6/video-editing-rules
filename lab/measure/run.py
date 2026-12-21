"""Run the measurements for a job file (used by GitHub Actions).

job file: {"videos": [{"name": "ref", "url": "https://..."}, ...], "compare": [["ref", "v5"]]}
Results go to lab/measure/results/.
"""
import sys, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
job = json.load(open(sys.argv[1]))
RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
WORK = os.path.join(HERE, "_work"); os.makedirs(WORK, exist_ok=True)
for v in job["videos"]:
    n = v["name"]; path = os.path.join(WORK, n + ".mp4")
    subprocess.run(["curl", "-sfL", "-o", path, v["url"]], check=True)
    print("==", n, os.path.getsize(path), "bytes", flush=True)
    if job.get("video", True):
        subprocess.run([sys.executable, os.path.join(HERE, "measure_video.py"), path, os.path.join(RES, n + "_video.json")], check=True)
    if job.get("audio", True):
        subprocess.run([sys.executable, os.path.join(HERE, "measure_audio.py"), path, os.path.join(RES, n + "_audio.json"),
                        os.path.join(WORK, n + "_audio")], check=True)
for a, b in job.get("compare", []):
    subprocess.run([sys.executable, os.path.join(HERE, "compare.py"), RES, a, b], check=True)
