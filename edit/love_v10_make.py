# Version 10: draft 3 with the letters attached to the people (the reference does this; draft 3 did not).
# What the reference does: the letters sit inside the scene. The person's body hides part of them
# (so "LOVE" reads as "LO E" when the V is behind the torso), they follow the person as the shot creeps,
# and they zoom with the picture. Draft 3 drew flat letters on top of the screen.
# Run beside love_draft2.py and love_draft3_make.py; it writes love_v10.py. Needs: pip install rembg onnxruntime
import subprocess
subprocess.check_call(["python3", "love_draft3_make.py"])
s = open("love_draft3.py").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)

MASK = '''
from rembg import remove, new_session
SESS = new_session("u2net")
# "behind": the person hides the letters. "front": letters on top, but still tied to the person.
MODE = {"welcome":"behind","kick":"front","lookup":"behind","raise":"behind","down":"front","siuu":"behind","tears":"front","embrace":"front","pair":"front"}
def person_mask(img):
    sm = cv2.resize(img, (W//2, H//2), interpolation=cv2.INTER_AREA)
    m = np.asarray(remove(cv2.cvtColor(sm, cv2.COLOR_BGR2RGB), session=SESS, only_mask=True))
    if m.ndim == 3: m = m[..., 0]
    b = (m > 110).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(b)
    if n > 1:
        b = (lab == 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    m = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 2.0)
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
def put_alpha(layer, al, x, y):
    h, w = al.shape; x0, y0 = int(x-w/2), int(y-h/2)
    ax, ay = max(0, -x0), max(0, -y0); bx, by = min(w, W-x0), min(h, H-y0)
    if bx <= ax or by <= ay: return
    r = layer[y0+ay:y0+by, x0+ax:x0+bx]
    np.maximum(r, al[ay:by, ax:bx], out=r)
def place_letters(f, t, slow, letters, mode, st, fidx):
    key = fidx // 3
    if key not in st["m"]: st["m"][key] = person_mask(f)
    m = st["m"][key]
    g = cv2.cvtColor(cv2.resize(f, (W//4, H//4), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    if "g0" not in st:
        st["g0"] = g
        ys, xs = np.where(m[::4, ::4] > .5)
        st["box"] = (int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1) if len(xs) > 50 else (0, 0, W//4, H//4)
    x0, y0, x1, y1 = st["box"]
    a, b = st["g0"][y0:y1, x0:x1], g[y0:y1, x0:x1]
    dx = dy = 0.0
    if a.shape[0] > 16 and a.shape[1] > 16:
        (dx, dy), resp = cv2.phaseCorrelate(a, b, cv2.createHanningWindow((a.shape[1], a.shape[0]), cv2.CV_32F))
        if resp < .05 or abs(dx) > 40 or abs(dy) > 40: dx = dy = 0.0
    dx *= 4; dy *= 4
    layer = np.zeros((H, W), np.float32)
    for k, (lx, ly, sz, ang) in enumerate(letters):
        if t < slow + k*.09: continue
        pop = max(0, 1-(t-slow-k*.09)/.12)
        put_alpha(layer, glyph("LOVE"[k], int(.9*sz*(1+.2*pop)), ang), int(.9*lx + dx), int(.9*ly + dy))
    if mode == "behind": layer = layer*(1-m)
    a3 = layer[..., None]
    return (f*(1-a3) + 255*a3).astype(np.uint8)
'''
rep("from PIL import Image, ImageDraw, ImageFont, ImageFilter\n", "from PIL import Image, ImageDraw, ImageFont, ImageFilter\n" + MASK)
rep("    flows.clear(); frames = None\n", "    flows.clear(); frames = None; st = {\"m\": {}}\n")
# letters now go on before the push-in, so they zoom with the picture
rep("        if slowing:\n            d = t-slow\n", "        if slowing:\n            f = place_letters(f, t, slow, letters, MODE[name], st, round(t*FPS))\n            d = t-slow\n")
rep("""        if slowing:
            for k,(lx,ly,sz,ang) in enumerate(letters):
                if t >= slow + k*.09:
                    pop = max(0, 1-(t-slow-k*.09)/.12)
                    put(f, glyph("LOVE"[k], int(.9*sz*(1+.2*pop)), ang), int(.9*lx), int(.9*ly))
""", "")
rep("cv2.resize(f,(324,360))", "cv2.resize(f,(486,540))")
open("love_v10.py", "w").write(s)
