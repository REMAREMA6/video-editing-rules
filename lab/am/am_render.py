"""Render an Alight Motion XML project with substitute media.

Usage: python3 am_render.py project.xml slots.json out.mp4 [--size 1080] [--fps 30] [--t0 s] [--t1 s]

slots.json maps each media uri in the project to a local file and an in-point:
  {"media": {"<uri>": {"file": "clip.mp4", "in": 12.3}}, "generated": {"<uri>": "plasma"|"lightleak"|"none"},
   "audio": {"file": "song.mp3", "offset": 0.0, "tempo": 1.0}, "text_replace": {"ROBO": "CR7"}, "fonts": {...}}

Alongside the video it writes <out>.resolved.jsonl: per frame, every visible layer with its
resolved world transform, opacity and effect values (the 'runtime' of the edit).

Model of the format (worked out from the files, see lab/am/NOTES.md):
- Times are ms. Layers draw in document order (first = bottom).
- Keyframe t is 0..1 across the layer's own start..end. Easing on a keyframe shapes the
  segment that arrives at it. 'cubicBezier x1 y1 x2 y2' as in CSS.
- Local transform = T(location) R(rotation) S(scale) T(-pivot); children of a parent live in
  the parent's local space. Shapes are centred boxes of half-size 'size'.
- Video layers play source from inTime at 'speed'.
- Text pixel size = size * min(scene w, h) / 270.
- blending="mask" multiplies everything below it in the same scene by its alpha.
- 'lift' turns a layer into an adjustment layer: its pixels are the composite beneath it.
"""
import sys, json, math, argparse, subprocess, re
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- values and keyframes

def vec(s):
    return np.array([float(x) for x in s.split(",")], dtype=np.float64)

def color(s):
    s = s.lstrip("#")
    a, r, g, b = (int(s[i:i + 2], 16) / 255 for i in (0, 2, 4, 6))
    return np.array([r, g, b, a])

def bezier(x1, y1, x2, y2, u):
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(30):
        s = (lo + hi) / 2
        x = 3 * (1 - s) ** 2 * s * x1 + 3 * (1 - s) * s * s * x2 + s ** 3
        if x < u: lo = s
        else: hi = s
    s = (lo + hi) / 2
    return 3 * (1 - s) ** 2 * s * y1 + 3 * (1 - s) * s * s * y2 + s ** 3

class Anim:
    def __init__(self, el=None, value=None, kind="float"):
        self.static, self.kfs = None, []
        conv = color if kind == "color" else vec
        if el is not None:
            kfs = [k for k in el if k.tag == "kf"]
            if kfs:
                for k in kfs:
                    self.kfs.append((float(k.get("t")), conv(k.get("v")), k.get("e")))
                self.kfs.sort(key=lambda k: k[0])
            elif el.get("value") is not None:
                self.static = conv(el.get("value"))
        if value is not None and self.static is None and not self.kfs:
            self.static = np.atleast_1d(np.array(value, dtype=np.float64))

    @property
    def animated(self):
        return len(self.kfs) > 1

    def at(self, u):
        if self.static is not None: return self.static
        if not self.kfs: return None
        if u <= self.kfs[0][0]: return self.kfs[0][1]
        for (ta, va, _), (tb, vb, e) in zip(self.kfs, self.kfs[1:]):
            if u <= tb:
                f = (u - ta) / (tb - ta) if tb > ta else 1.0
                if e and e.startswith("cubicBezier"):
                    f = bezier(*[float(x) for x in e.split()[1:5]], f)
                return va + (vb - va) * f
        return self.kfs[-1][1]

# ---------------------------------------------------------------- project model

class Layer:
    def __init__(self, el, scene):
        self.el, self.scene = el, scene
        self.tag = el.tag
        self.id = el.get("id")
        self.label = el.get("label", "")
        self.start, self.end = float(el.get("startTime", 0)), float(el.get("endTime", 0))
        self.parent = el.get("parent")
        self.hidden = el.get("hidden") == "true"
        self.blend = el.get("blending", "normal")
        self.speed = float(el.get("speed", 1))
        self.in_time = float(el.get("inTime", 0))
        self.fill = el.get("fillType")
        self.video, self.image = el.get("fillVideo"), el.get("fillImage")
        self.shape = el.get("s", ".rect")
        tr = el.find("transform")
        g = lambda n: tr.find(n) if tr is not None else None
        self.loc = Anim(g("location"), value=[0, 0, 0])
        self.pivot = Anim(g("pivot"), value=[0, 0])
        self.scale = Anim(g("scale"), value=[1, 1])
        self.rot = Anim(g("rotation"), value=[0])
        self.opacity = Anim(g("opacity"), value=[1])
        fc = el.find("fillColor")
        self.fill_color = Anim(fc, kind="color") if fc is not None else Anim(value=[1, 1, 1, 1])
        self.size = Anim(value=[100, 100])
        for p in el.findall("property"):
            if p.get("name") == "size": self.size = Anim(p)
        self.effects = []
        for e in el.findall("effect"):
            props = {}
            for p in e.findall("property"):
                props[p.get("name")] = Anim(p, kind="color" if p.get("type") == "color" else "float") \
                    if p.get("type") != "bool" else (p.get("value") == "true")
            self.effects.append((e.get("id").split(".")[-1], props))
        self.fx_names = [n for n, _ in self.effects]
        self.inner = Scene(el.find("scene")) if el.tag == "embedScene" and el.find("scene") is not None else None
        if el.tag == "text":
            c = el.find("content")
            self.text = (c.text or "") if c is not None else ""
            self.font = el.get("font", "")
            self.font_size = float(el.get("size", 18))
            self.wrap = float(el.get("wrapWidth", 0))
            self.align = el.get("align", "center")
            ps = el.find("path-stroke")
            self.stroke = None
            if ps is not None:
                self.stroke = (color(ps.find("color").get("value")), float(ps.find("size").get("value")))

    def u(self, t):
        d = self.end - self.start
        return min(1.0, max(0.0, (t - self.start) / d)) if d > 0 else 0.0

    def active(self, t):
        return self.start <= t < self.end and not self.hidden

    def fx(self, name, prop, t, default=None):
        for n, props in self.effects:
            if n == name and prop in props:
                v = props[prop]
                return v.at(self.u(t)) if isinstance(v, Anim) else v
        return default


class Scene:
    def __init__(self, el):
        self.w, self.h = float(el.get("width")), float(el.get("height"))
        self.total = float(el.get("totalTime"))
        self.bg = color(el.get("bgcolor", "#ff000000"))
        self.layers = [Layer(c, self) for c in el if c.tag in ("shape", "text", "embedScene", "nullobj")]
        self.by_id = {l.id: l for l in self.layers}

# ---------------------------------------------------------------- transforms

def mat_local(l, t, extra_shift=(0, 0)):
    u = l.u(t)
    x, y = l.loc.at(u)[:2] + np.array(extra_shift)
    px, py = l.pivot.at(u)[:2]
    sx, sy = l.scale.at(u)[:2]
    a = math.radians(float(l.rot.at(u)[0]))
    c, s = math.cos(a), math.sin(a)
    R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    S = np.diag([sx, sy, 1])
    return np.array([[1, 0, x + px], [0, 1, y + py], [0, 0, 1]]) @ R @ S @ np.array([[1, 0, -px], [0, 1, -py], [0, 0, 1]])

def noise1(x, seed):
    # smooth value noise in -1..1
    i = math.floor(x); f = x - i
    def h(n): return math.sin((n + seed * 17.13) * 127.1 + seed) * 43758.5453 % 1 * 2 - 1
    w = f * f * (3 - 2 * f)
    return h(i) * (1 - w) + h(i + 1) * w

def shake_offset(l, t):
    if "shake2" not in l.fx_names: return (0.0, 0.0)
    mag = float(l.fx("shake2", "mag", t, [0])[0]); freq = float(l.fx("shake2", "freq", t, [0])[0])
    if mag <= 0: return (0.0, 0.0)
    evo = float(l.fx("shake2", "evolution", t, [0])[0]); seed = float(l.fx("shake2", "seed", t, [0])[0])
    ph = (t / 1000) * max(freq, 0.1) + evo
    return (mag * noise1(ph, seed + 1), mag * noise1(ph + 31.7, seed + 2))

def mat_world(l, t):
    m = mat_local(l, t, shake_offset(l, t))
    p = l.scene.by_id.get(l.parent) if l.parent else None
    return (mat_world(p, t) @ m) if p is not None else m

# ---------------------------------------------------------------- sources

class Media:
    def __init__(self, cfg, fps_out):
        self.cfg, self.readers = cfg, {}

    def frame(self, uri, src_s):
        m = self.cfg["media"].get(uri)
        if not m: return None
        f, t = m["file"], m.get("in", 0.0) + src_s
        r = self.readers.get(f)
        if r is None:
            cap = cv2.VideoCapture(f)
            r = self.readers[f] = {"cap": cap, "fps": cap.get(cv2.CAP_PROP_FPS) or 30, "pos": -1, "img": None,
                                   "n": int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}
        idx = min(max(int(round(t * r["fps"])), 0), max(r["n"] - 1, 0))
        if idx != r["pos"]:
            if idx < r["pos"] or idx > r["pos"] + 30:
                r["cap"].set(cv2.CAP_PROP_POS_FRAMES, idx); r["pos"] = idx - 1
            while r["pos"] < idx:
                ok, img = r["cap"].read()
                if not ok: break
                r["pos"] += 1; r["img"] = img
        img = r["img"]
        if img is None: return None
        if img.shape[1] > 1280:
            img = cv2.resize(img, (1280, int(img.shape[0] * 1280 / img.shape[1])), interpolation=cv2.INTER_AREA)
        return img

def gen_plasma(w, h, t):
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    xs /= w; ys /= h; tt = t / 1000
    v = np.sin(xs * 9 + tt * 2.1) + np.sin(ys * 7 - tt * 1.7) + np.sin((xs + ys) * 6 + tt * 2.9) + np.sin(np.hypot(xs - .5, ys - .5) * 14 - tt * 3)
    r = 0.5 + 0.5 * np.sin(v * 1.3); g = 0.5 + 0.5 * np.sin(v * 1.3 + 2.1); b = 0.5 + 0.5 * np.sin(v * 1.3 + 4.2)
    return np.dstack([b, g, r, np.ones_like(r)]).astype(np.float32)

def gen_lightleak(w, h, t):
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    xs /= w; ys /= h; tt = t / 1000
    out = np.zeros((h, w, 3), np.float32)
    for k, (c, sp) in enumerate([((0.2, 0.5, 1.0), 0.7), ((0.1, 0.8, 1.0), 1.1), ((0.6, 0.3, 1.0), 0.5)]):
        cx, cy = 0.5 + 0.45 * math.sin(tt * sp + k * 2), 0.5 + 0.45 * math.cos(tt * sp * 0.8 + k)
        d = np.exp(-((xs - cx) ** 2 + (ys - cy) ** 2) / 0.06)
        out += d[..., None] * np.array(c, np.float32)
    return np.dstack([np.clip(out, 0, 1), np.ones((h, w), np.float32)])

# ---------------------------------------------------------------- pixel helpers (premultiplied BGRA float32)

def to_rgba(bgr):
    a = np.ones(bgr.shape[:2] + (1,), np.float32)
    return np.concatenate([bgr.astype(np.float32) / 255, a], 2)

def cover(img, bw, bh):
    h, w = img.shape[:2]
    s = max(bw / w, bh / h)
    nw, nh = max(1, int(math.ceil(w * s))), max(1, int(math.ceil(h * s)))
    r = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    x0, y0 = (nw - bw) // 2, (nh - bh) // 2
    return r[y0:y0 + bh, x0:x0 + bw]

def over(dst, src):
    return src + dst * (1 - src[..., 3:4])

def blend(dst, src, mode):
    if mode in ("normal", None): return over(dst, src)
    a = src[..., 3:4]
    s = np.where(a > 1e-4, src[..., :3] / np.maximum(a, 1e-4), 0)
    d = dst[..., :3]
    if mode == "screen": c = 1 - (1 - s) * (1 - d)
    elif mode == "overlay": c = np.where(d < 0.5, 2 * s * d, 1 - 2 * (1 - s) * (1 - d))
    elif mode == "add": c = np.clip(s + d, 0, 1)
    elif mode == "multiply": c = s * d
    else: return over(dst, src)
    out = dst.copy()
    out[..., :3] = d * (1 - a) + c * a
    out[..., 3:4] = a + dst[..., 3:4] * (1 - a)
    return out

def luma(img):
    return img[..., 0] * 0.114 + img[..., 1] * 0.587 + img[..., 2] * 0.299

def radial_remap(img, fn):
    h, w = img.shape[:2]
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h / 2; R = max(w, h) / 2
    dx, dy = (xs - cx) / R, (ys - cy) / R
    r = np.sqrt(dx * dx + dy * dy) + 1e-6
    k = fn(r)
    return cv2.remap(img, cx + dx * k * R, cy + dy * k * R, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------------------------------------------------------- renderer

class Renderer:
    def __init__(self, project, cfg, out_size, fps):
        self.p, self.cfg, self.fps = project, cfg, fps
        self.S = out_size / max(project.w, project.h)
        self.W, self.H = int(round(project.w * self.S)), int(round(project.h * self.S))
        self.media = Media(cfg, fps)
        self.fonts = {}
        self.log = []

    def font(self, name, px):
        key = (name, int(px))
        if key not in self.fonts:
            path = None
            for k, v in self.cfg.get("fonts", {}).items():
                if k.lower() in name.lower(): path = v
            path = path or self.cfg.get("fonts", {}).get("default")
            self.fonts[key] = ImageFont.truetype(path, max(4, int(px)))
        return self.fonts[key]

    # content raster for a layer in its local box; returns (img BGRA premult, C) with C: content px -> layer local
    def content(self, l, t, res):
        u = l.u(t)
        if l.tag == "embedScene" and l.inner is not None:
            sc = l.inner
            k = min(res, 2048 / max(sc.w, sc.h))
            local_t = (t - l.start) * l.speed
            img = self.render_scene(sc, local_t, k)
            C = np.array([[1 / k, 0, -sc.w / 2], [0, 1 / k, -sc.h / 2], [0, 0, 1]])
            return img, C
        if l.tag == "text":
            return self.text_raster(l, t, res)
        hw, hh = [float(v) for v in l.size.at(u)[:2]]
        k = min(res, 2048 / max(2 * hw, 2 * hh, 1))
        bw, bh = max(1, int(round(2 * hw * k))), max(1, int(round(2 * hh * k)))
        C = np.array([[1 / k, 0, -hw], [0, 1 / k, -hh], [0, 0, 1]])
        if l.fill == "media":
            uri = l.video or l.image
            gen = self.cfg.get("generated", {}).get(uri)
            src_s = (l.in_time + (t - l.start) * l.speed) / 1000
            if gen == "plasma": img = gen_plasma(bw, bh, t * l.speed)
            elif gen == "lightleak": img = gen_lightleak(bw, bh, t)
            elif gen == "none": return None, C
            else:
                fr = self.media.frame(uri, src_s if l.video else 0.0)
                if fr is None: return None, C
                img = to_rgba(cover(fr, bw, bh))
        elif l.fill == "color" or l.fill is None:
            c = l.fill_color.at(u)
            img = np.zeros((bh, bw, 4), np.float32)
            img[...] = [c[2] * c[3], c[1] * c[3], c[0] * c[3], c[3]]
        else:
            return None, C
        if l.shape == ".circle":
            m = np.zeros((bh, bw), np.float32)
            cv2.ellipse(m, (bw // 2, bh // 2), (bw // 2, bh // 2), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
            img = img * m[..., None]
        return img, C

    def text_raster(self, l, t, res):
        sc = l.scene
        px = l.font_size * min(sc.w, sc.h) / 270
        k = min(max(res, 0.25), 3.0)
        text = l.text
        for a, b in self.cfg.get("text_replace", {}).items(): text = text.replace(a, b)
        f = self.font(l.font, px * k)
        ls = 0.0
        for n, props in l.effects:
            if n == "textspacing": ls = float(props["letterspacing"].at(l.u(t))[0])
        spacing = ls * px * k
        widths = [f.getlength(ch) for ch in text]
        tw = sum(widths) + spacing * max(0, len(text) - 1)
        asc, desc = f.getmetrics()
        pad = int(px * k * 0.3) + 4
        W, H = int(tw + 2 * pad), int(asc + desc + 2 * pad)
        stroke = l.stroke
        sw = int(round(stroke[1] * k)) if stroke else 0
        def draw(stroke_w, fill=255):
            im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im); x = pad
            for ch, cw in zip(text, widths):
                d.text((x, pad), ch, font=f, fill=fill, stroke_width=stroke_w, stroke_fill=fill); x += cw + spacing
            return np.asarray(im, np.float32) / 255
        if l.fill == "none" and stroke:
            a = np.clip(draw(sw) - draw(0), 0, 1); c = stroke[0]
        else:
            a = draw(0); c = l.fill_color.at(l.u(t))
        img = np.dstack([a * c[2], a * c[1], a * c[0], a]).astype(np.float32) * float(c[3])
        C = np.array([[1 / k, 0, -W / (2 * k)], [0, 1 / k, -H / (2 * k)], [0, 0, 1]])
        return img, C

    def warp(self, img, A, W, H, tile):
        return cv2.warpAffine(img, A[:2], (W, H), flags=cv2.INTER_LINEAR,
                              borderMode=cv2.BORDER_REFLECT if tile else cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))

    def render_scene(self, sc, t, k, record=None):
        W, H = max(1, int(round(sc.w * k))), max(1, int(round(sc.h * k)))
        canvas = np.zeros((H, W, 4), np.float32)
        bg = sc.bg
        if bg[3] > 0: canvas[...] = [bg[2] * bg[3], bg[1] * bg[3], bg[0] * bg[3], bg[3]]
        K = np.diag([k, k, 1.0])
        for l in sc.layers:
            if not l.active(t) or l.tag == "nullobj": continue
            u = l.u(t)
            op = float(l.opacity.at(u)[0])
            if op <= 0.001: continue
            if "lift" in l.fx_names:
                canvas = self.adjustment(l, t, canvas, K, op)
                continue
            M = K @ mat_world(l, t)
            scale_est = math.sqrt(abs(np.linalg.det(M[:2, :2])))
            img, C = self.content(l, t, max(scale_est, 0.05))
            if img is None: continue
            tile = "tile" in l.fx_names
            mb = l.fx("motionblur4", "tune", t)
            frames = [M]
            if mb is not None:
                dt = float(mb[0]) * 0.5 * 1000 / self.fps
                Ma, Mb = K @ mat_world(l, t - dt / 2), K @ mat_world(l, t + dt / 2)
                corners = np.array([[0, 0, 1], [img.shape[1], 0, 1], [0, img.shape[0], 1], [img.shape[1], img.shape[0], 1]]).T
                move = np.abs((Ma @ C @ corners) - (Mb @ C @ corners))[:2].max()
                if move > 3:
                    n = int(min(8, 2 + move // 12))
                    frames = [K @ mat_world(l, t - dt / 2 + dt * i / (n - 1)) for i in range(n)]
            layer = None
            for Mi in frames:
                w_ = self.warp(img, Mi @ C, W, H, tile)
                layer = w_ if layer is None else layer + w_
            layer /= len(frames)
            layer = self.effects(l, t, layer, k)
            if op < 1: layer *= op
            if l.blend == "mask":
                canvas = canvas * layer[..., 3:4]
            else:
                canvas = blend(canvas, layer, l.blend)
            if record is not None:
                Mw = mat_world(l, t)
                record.append({"id": l.id, "label": l.label[:30], "tag": l.tag, "src": (l.video or l.image or "")[-12:],
                               "src_t": round((l.in_time + (t - l.start) * l.speed) / 1000, 3) if l.video else None,
                               "x": round(Mw[0, 2], 1), "y": round(Mw[1, 2], 1),
                               "scale": round(math.sqrt(abs(np.linalg.det(Mw[:2, :2]))), 3),
                               "rot": round(math.degrees(math.atan2(Mw[1, 0], Mw[0, 0])), 2),
                               "opacity": round(op, 3), "blend": l.blend, "mblur": len(frames),
                               "fx": self.fx_values(l, t)})
        return canvas

    def fx_values(self, l, t):
        out = {}
        for n, props in l.effects:
            for p, v in props.items():
                if isinstance(v, Anim) and v.animated:
                    out[f"{n}.{p}"] = round(float(v.at(l.u(t))[0]), 3)
        return out

    def adjustment(self, l, t, canvas, K, op):
        img = canvas.copy()
        H, W = img.shape[:2]
        k = K[0, 0]
        for n, props in l.effects:
            g = lambda p, d=0.0: (float(props[p].at(l.u(t))[0]) if p in props and isinstance(props[p], Anim) else d)
            if n == "opticcompesation":
                d = g("distortion")
                if abs(d) > 1e-3:
                    kk = d * 0.06
                    img = radial_remap(img, lambda r: 1 / (1 + kk * (1 - r * r * 0.5)))
            elif n == "pinchbulge2":
                s, rad = g("strength"), g("radius", 1.0)
                if abs(s) > 1e-4:
                    img = radial_remap(img, lambda r: np.where(r < rad, 1 + s * np.sin(np.pi * np.clip(r / rad, 0, 1)) * 2.5, 1))
            elif n == "circularripple2":
                fq, st = g("frequency"), g("strength")
                if abs(st) > 1e-4:
                    img = radial_remap(img, lambda r: 1 + st * 0.04 * np.sin(r * fq * 6.283 + t / 120))
            elif n == "bbmaker":
                start, ang = g("start"), g("angle")
                ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
                a = math.radians(ang)
                d = (xs - W / 2) * -math.sin(a) + (ys - H / 2) * math.cos(a)
                band = (50 - start) / 100 * max(W, H)
                bar = (np.abs(d) > band).astype(np.float32)[..., None]
                img = img * (1 - bar)
                img[..., 3:4] = np.maximum(img[..., 3:4], bar)
        out = canvas * (1 - op) + img * op
        return out

    def effects(self, l, t, img, k):
        for n, props in l.effects:
            g = lambda p, d=0.0: (float(props[p].at(l.u(t))[0]) if p in props and isinstance(props[p], Anim) else d)
            if n == "exposure":
                e = g("exposure"); off = g("offset"); gm = g("gamma", 1.0)
                if abs(e) > 1e-3 or abs(off) > 1e-3 or abs(gm - 1) > 1e-3:
                    a = img[..., 3:4]
                    c = np.where(a > 1e-4, img[..., :3] / np.maximum(a, 1e-4), 0)
                    c = np.clip(c * (2 ** e) + off, 0, None) ** (1 / max(gm, 1e-3))
                    img = np.concatenate([np.clip(c, 0, 1) * a, a], 2)
            elif n == "hueshift":
                h = g("hue")
                if abs(h) > 0.5:
                    a = img[..., 3:4]
                    c = np.where(a > 1e-4, img[..., :3] / np.maximum(a, 1e-4), 0).astype(np.float32)
                    hsv = cv2.cvtColor(np.clip(c, 0, 1), cv2.COLOR_BGR2HSV)
                    hsv[..., 0] = (hsv[..., 0] + h) % 360
                    img = np.concatenate([cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR) * a, a], 2)
            elif n == "gaussianblur":
                s = g("strength") * 60 * k
                if s > 0.3: img = cv2.GaussianBlur(img, (0, 0), s)
            elif n == "deepglow2":
                st = g("strength"); lo, hi = g("lowThreshold", 0.1), g("highThreshold", 1.0)
                if st > 0.01:
                    a = img[..., 3:4]
                    m = np.clip((luma(img) - lo) / max(hi - lo, 1e-3), 0, 1)[..., None]
                    bright = img * m
                    idx = sum(1 for nn, _ in l.effects[:l.effects.index((n, props))] if nn == "deepglow2")
                    sig = (8 + 22 * idx) * k * 2
                    glow = cv2.GaussianBlur(bright, (0, 0), max(sig, 0.5))
                    img = img + glow * st * 1.5
                    img[..., 3:4] = np.clip(np.maximum(a, luma(glow)[..., None] * st), 0, 1)
                    img = np.clip(img, 0, 1)
            elif n == "dropshadow":
                st, al = g("strength"), g("alpha", 0.3)
                if st > 0:
                    sh = cv2.GaussianBlur(img[..., 3], (0, 0), max(st * 80 * k, 0.5)) * al
                    shadow = np.zeros_like(img); shadow[..., 3] = sh
                    img = over(shadow, img)
            elif n == "randomdisplace":
                mag = g("mag") * k
                if mag > 0.5:
                    evo, sc_ = g("evolution"), g("scatter", 1.0)
                    rng = np.random.default_rng(int(evo * 7) + 11)
                    H = img.shape[0]; bh = max(4, int(H / (8 + 6 * sc_)))
                    out = img.copy()
                    for y in range(0, H, bh):
                        dx = int(rng.uniform(-mag, mag))
                        if abs(dx) > 1 and rng.random() < 0.6:
                            out[y:y + bh] = np.roll(img[y:y + bh], dx, axis=1)
                    img = out
            elif n == "wipe2":
                s0, s1, ang = g("start"), g("end", 1.0), g("angle")
                H, W = img.shape[:2]
                # wipe relative to the layer's bounding box on screen
                ys, xs = np.nonzero(img[..., 3] > 0.01)
                if len(xs):
                    x0, x1 = xs.min(), xs.max() + 1
                    xx = (np.arange(W, dtype=np.float32) - x0) / max(x1 - x0, 1)
                    keep = ((xx >= s0) & (xx <= s1)).astype(np.float32)
                    img = img * keep[None, :, None]
        return img

    def frame(self, t, record=None):
        img = self.render_scene(self.p, t, self.S, record)
        bg = np.zeros_like(img); bg[..., 3] = 1
        img = over(bg, img)
        return np.clip(img[..., :3] * 255, 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xml"); ap.add_argument("slots"); ap.add_argument("out")
    ap.add_argument("--size", type=int, default=1080); ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--t0", type=float, default=0); ap.add_argument("--t1", type=float, default=None)
    ap.add_argument("--stills", default=None, help="comma list of seconds: write PNGs only")
    ap.add_argument("--noaudio", action="store_true")
    a = ap.parse_args()
    project = Scene(ET.parse(a.xml).getroot())
    cfg = json.loads(Path(a.slots).read_text())
    R = Renderer(project, cfg, a.size, a.fps)
    if a.stills:
        for s in [float(x) for x in a.stills.split(",")]:
            rec = []
            cv2.imwrite(f"{a.out}_{s:05.2f}.png", R.frame(s * 1000, rec))
            print(s, [ (r["label"][:16], r["fx"]) for r in rec ])
        return
    t1 = a.t1 if a.t1 is not None else project.total / 1000
    n = int(round((t1 - a.t0) * a.fps))
    au = None if a.noaudio else cfg.get("audio")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{R.W}x{R.H}", "-r", str(a.fps), "-i", "-"]
    if au:
        cmd += ["-ss", str(au.get("offset", 0) + a.t0 * au.get("tempo", 1)), "-i", au["file"]]
        af = f"atempo={au.get('tempo', 1)}" if abs(au.get("tempo", 1) - 1) > 1e-4 else "anull"
        cmd += ["-map", "0:v", "-map", "1:a", "-af", f"{af},afade=t=out:st={max(0, t1 - a.t0 - 0.6)}:d=0.6", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", a.out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    log = open(a.out + ".resolved.jsonl", "w")
    for i in range(n):
        t = (a.t0 + i / a.fps) * 1000
        rec = []
        enc.stdin.write(R.frame(t, rec).tobytes())
        log.write(json.dumps({"frame": i, "t": round(t / 1000, 4), "layers": rec}) + "\n")
        if i % 60 == 0: print("frame", i, "/", n, flush=True)
    enc.stdin.close(); enc.wait(); log.close()
    print("done", a.out)

if __name__ == "__main__":
    main()
