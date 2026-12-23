# Scan the 8 football clips for body shapes that look like a letter. Saves candidate frames with the skeleton drawn.
import sys, os, glob, math, subprocess, cv2, numpy as np
import mediapipe as mp
M = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
pose = mp.solutions.pose.Pose(static_image_mode=True, model_complexity=1, min_detection_confidence=.5)
dr = mp.solutions.drawing_utils
cands = {"V": [], "L": [], "O_face": [], "O_arms": []}
for m in range(1, 9):
    d = f"/tmp/fr{m}"; os.makedirs(d, exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{M}/m{m}.mp4", "-vf", "fps=3,scale=640:-2", "-q:v", "3", f"{d}/f_%05d.jpg"], check=True)
    fs = sorted(glob.glob(d + "/f_*.jpg"))
    for i, f in enumerate(fs):
        img = cv2.imread(f); h, w = img.shape[:2]; asp = w / h
        r = pose.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        if not r.pose_landmarks: continue
        lm = r.pose_landmarks.landmark
        P = lambda k: np.array([lm[k].x * asp, lm[k].y]); vis = lambda k: lm[k].visibility
        t = i / 3.0
        ls, rs, lh, rh = P(11), P(12), P(23), P(24)
        ms, mh = (ls + rs) / 2, (lh + rh) / 2
        torso = np.linalg.norm(ms - mh); sw = np.linalg.norm(ls - rs)
        eye = np.linalg.norm(P(2) - P(5))
        if eye > .06 and vis(0) > .5:
            cands["O_face"].append((eye, m, t, f, r))
        if torso < .12 or min(vis(k) for k in (11, 12, 23, 24)) < .5: continue
        lw, rw, le, re = P(15), P(16), P(13), P(14)
        if min(vis(15), vis(16), vis(13), vis(14)) > .5:
            up = (lw[1] < ls[1] - .4 * torso) and (rw[1] < rs[1] - .4 * torso)
            spread = abs(lw[0] - rw[0])
            if up and spread > 1.6 * sw and le[1] < ls[1] and re[1] < rs[1]:
                cands["V"].append((spread / torso, m, t, f, r))
            nose = P(0)
            if lw[1] < nose[1] and rw[1] < nose[1] and abs(lw[0] - rw[0]) < .6 * sw and abs(le[0] - re[0]) > 1.4 * sw:
                cands["O_arms"].append((abs(le[0] - re[0]) / sw, m, t, f, r))
        if abs(ms[0] - mh[0]) < .25 * torso:
            for hip, ank in ((24, 28), (23, 27)):
                if vis(ank) > .5:
                    dv = P(ank) - P(hip); n = np.linalg.norm(dv)
                    if n > .8 * torso and abs(dv[1]) < .3 * n:
                        cands["L"].append((n / torso, m, t, f, r))
for name, lst in cands.items():
    lst.sort(key=lambda c: -c[0]); chosen = []
    for c in lst:
        if all(not (c[1] == o[1] and abs(c[2] - o[2]) < 2.5) for o in chosen): chosen.append(c)
        if len(chosen) >= 12: break
    tiles = []
    for sc, m, t, f, r in chosen:
        img = cv2.imread(f)
        dr.draw_landmarks(img, r.pose_landmarks, mp.solutions.pose.POSE_CONNECTIONS)
        img = cv2.resize(img, (400, int(img.shape[0] * 400 / img.shape[1])))
        cv2.putText(img, f"m{m} {t:.1f}s {sc:.2f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 255, 255), 2)
        img = cv2.copyMakeBorder(img, 0, max(0, 240 - img.shape[0]), 0, 0, cv2.BORDER_CONSTANT)[:240]
        tiles.append(img)
    open(f"{OUT}/{name}.txt", "w").write(f"{len(lst)} matches in total, {len(chosen)} shown\n")
    while tiles and len(tiles) % 4: tiles.append(np.zeros_like(tiles[0]))
    if tiles:
        rows = [np.hstack(tiles[k:k + 4]) for k in range(0, len(tiles), 4)]
        cv2.imwrite(f"{OUT}/{name}.jpg", np.vstack(rows))
