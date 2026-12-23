#!/usr/bin/env python3
"""Love Me football video, version 10.

Nine freezes. In each freeze the word LOVE is drawn as big white glowing letters
around ONE person and the person's own body forms the one missing letter.

Usage: python3 love_v10_build.py MEDIA_DIR OUT_MP4 [stills_dir]
MEDIA_DIR holds s1.mp4 ... (source clips), s2.jpg and song22.wav (reference audio).
If stills_dir is given, only the nine freeze frames are written there (no video).
"""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageChops
import cv2

W, H = 972, 1080
FPS = 60
CUT = [0, 3.46, 6.56, 9.42, 12.8, 14.42, 15.86, 17.3, 18.88, 21.87]
FREEZE = [1.18, 4.18, 7.18, 10.38, 13.32, 15.06, 16.3, 17.68, 19.04]
# frames the picture is held before the letters appear (reference: 0.18 s in the first freeze, 0 in the others)
DELAY = [11, 0, 0, 0, 0, 0, 0, 0, 0]
END = 21.87

RUNS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs.json')))

# shot: (source file, time of the freeze frame inside the clip, crop x0 in a 1920x1080 frame,
#        [(letter, cx, cy, height, rotation), ...])  coordinates are inside the 972x1080 crop
SHOTS = [
    ('s1.mp4', 6.00, 420, [('L', 110, 335, 135, -6), ('V', 785, 320, 100, 4), ('E', 905, 335, 135, -5)]),
    ('s2.mp4', 67.50, 330, [('L', 101, 305, 160, -3), ('O', 232, 308, 163, 2), ('E', 662, 307, 160, -2)]),
    ('s3.mp4', 100.47, 405, [('L', 241, 297, 101, -3), ('V', 571, 300, 83, 3), ('E', 735, 300, 103, -2)]),
    ('s4.mp4', 8.50, 474, [('L', 90, 505, 110, -3), ('O', 200, 500, 110, 2), ('E', 815, 470, 110, -2)]),
    ('s5.mp4', 10.50, 417, [('L', 385, 272, 110, -3), ('V', 612, 272, 84, 3), ('E', 748, 272, 110, -2)]),
    ('s5.mp4', 11.00, 417, [('L', 275, 300, 110, -3), ('V', 600, 300, 84, 3), ('E', 745, 300, 110, -2)]),
    ('s7.mp4', 6.80, 634, [('L', 335, 262, 110, -3), ('V', 650, 262, 84, 3), ('E', 790, 262, 110, -2)]),
    ('s8.mp4', 12.20, 474, [('L', 255, 500, 120, -3), ('O', 365, 500, 120, 2), ('E', 640, 500, 120, -2)]),
    ('s9.mp4', 9.00, 403, [('L', 370, 575, 110, -3), ('V', 598, 575, 84, 3), ('E', 706, 575, 110, -2)]),
]

_glyph_cache = {}


def _load_glyph(ch):
    if ch not in _glyph_cache:
        w, rows = RUNS[ch]
        m = np.zeros((len(rows), w), np.uint8)
        for y, runs in enumerate(rows):
            for a, b in runs:
                m[y, a:b] = 255
        g = Image.fromarray(m, 'L').convert('RGBA')
        g.putalpha(Image.fromarray(m, 'L'))
        _glyph_cache[ch] = g
    return _glyph_cache[ch]


def glyph(ch, height, rot):
    g = _load_glyph(ch)
    a = g.split()[3]
    f = height / 71.0
    a = a.resize((max(3, int(g.width * f * 3)), max(3, int(g.height * f * 3))), Image.LANCZOS)
    a = a.filter(ImageFilter.GaussianBlur(f * 0.9 * 3))
    arr = np.asarray(a).astype(float)
    arr = np.clip((arr - 110) / 40.0, 0, 1) * 255
    a = Image.fromarray(arr.astype('uint8')).resize((a.width // 3, a.height // 3), Image.LANCZOS)
    pad = int(height * 0.5)
    big = Image.new('L', (a.width + 2 * pad, a.height + 2 * pad), 0)
    big.paste(a, (pad, pad))
    return big.rotate(rot, resample=Image.BICUBIC, expand=True)


def grade(im):
    im = ImageEnhance.Color(im).enhance(1.4)
    im = ImageEnhance.Contrast(im).enhance(1.1)
    return ImageEnhance.Brightness(im).enhance(1.05)


def dim_base(base, layer, amt):
    a=np.asarray(base).astype(np.float32)
    y=np.linspace(0,1,H,dtype=np.float32)[:,None]
    top=np.clip(1-y/0.45,0,1)
    sh=np.asarray(layer.filter(ImageFilter.GaussianBlur(40))).astype(np.float32)/255.0
    sh=np.clip(sh*2.2,0,1)
    k=1-amt*(0.25+0.45*top+0.5*sh)
    return Image.fromarray(np.clip(a*k[:,:,None],0,255).astype(np.uint8))


def with_letters(base, letters, scale=1.0, alpha=1.0, dim=0.0):
    """base: graded PIL RGB 972x1080. Draws the glowing letters on it."""
    layer = Image.new('L', (W, H), 0)
    for ch, cx, cy, hh, rot in letters:
        g = glyph(ch, max(4, hh * scale), rot)
        tmp = Image.new('L', (W, H), 0)
        tmp.paste(g, (int(cx - g.width // 2), int(cy - g.height // 2)))
        layer = ImageChops.lighter(layer, tmp)
    if alpha < 1.0:
        layer = layer.point(lambda v: int(v * alpha))
    if dim>0:
        base = dim_base(base, layer, dim)
    glow = Image.new('L', (W, H), 0)
    for r, k in ((26, 0.9), (12, 0.9), (5, 0.8)):
        b = layer.filter(ImageFilter.GaussianBlur(r))
        glow = ImageChops.lighter(glow, b.point(lambda v, k=k: min(255, int(v * 1.5 * k))))
    out = Image.composite(Image.new('RGB', (W, H), (255, 250, 235)), base, glow.point(lambda v: int(v * 0.8)))
    out = Image.composite(Image.new('RGB', (W, H), (255, 255, 255)), out, layer)
    return out


def read_frames(path, start, nframes, x0):
    """Decode nframes frames at FPS starting at `start` seconds, cropped to 972x1080."""
    start = max(0.0, start)
    cmd = ['ffmpeg', '-v', 'error', '-ss', '%.4f' % start, '-i', path, '-frames:v', str(nframes),
           '-vf', 'crop=%d:%d:%d:0,fps=%d' % (W, H, x0, FPS), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.run(cmd, stdout=subprocess.PIPE)
    n = len(p.stdout) // (W * H * 3)
    arr = np.frombuffer(p.stdout[:n * W * H * 3], np.uint8).reshape(n, H, W, 3)
    return arr


def read_still(path, nframes):
    """Spain shot: only stills of the source clip exist, so the lead-in is a slow settle onto the frame."""
    img = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
    out = []
    for k in range(nframes):
        z = 1.0 + 0.10 * (1 - k / max(1, nframes - 1)) ** 2
        M = np.array([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]], np.float32)
        out.append(cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))
    return np.stack(out)


def main():
    media, out = sys.argv[1], sys.argv[2]
    stills = sys.argv[3] if len(sys.argv) > 3 else None
    audio = os.path.join(media, 'song22.wav')

    bounds = [int(round(c * FPS)) for c in CUT]
    enc = None
    if not stills:
        enc = subprocess.Popen(
            ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H),
             '-r', str(FPS), '-i', '-', '-i', audio, '-t', '%.3f' % END,
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p',
             '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out],
            stdin=subprocess.PIPE)

    total = 0
    for i, (src, T, x0, letters) in enumerate(SHOTS):
        seg_n = bounds[i + 1] - bounds[i]
        lead_n = int(round((FREEZE[i] - CUT[i]) * FPS))
        path = os.path.join(media, src)
        start = T - (lead_n - 1) / FPS
        if src.endswith('.jpg'):
            frames = read_still(path, lead_n)
        else:
            frames = read_frames(path, start, lead_n, x0)
        if len(frames) < lead_n:  # clip too short: pad with its last frame
            pad = np.repeat(frames[-1:], lead_n - len(frames), axis=0)
            frames = np.concatenate([frames, pad])
        graded = [np.asarray(grade(Image.fromarray(f))) for f in frames]
        last = Image.fromarray(graded[-1])
        dim = 0.8 if i == 1 else 0.0
        if stills:
            with_letters(last, letters, dim=dim).save(os.path.join(stills, 'freeze_%d.jpg' % (i + 1)), quality=93)
        freeze_n = seg_n - lead_n
        pop_n = 3  # letters pop in over 3 frames
        zoom_total = 0.035
        seg_frames = []
        seg_frames.extend(graded)
        dim = 0.8 if i == 1 else 0.0  # Spain: darken the background so the letters pop
        full = with_letters(last, letters, dim=dim)
        for k in range(freeze_n):
            kk = k - DELAY[i]
            if kk < 0:
                img = last
            elif kk < pop_n:
                t = (kk + 1) / pop_n
                s = 0.8 + 0.2 * t + 0.1 * math.sin(math.pi * t)  # quick overshoot
                img = with_letters(last, letters, scale=s, alpha=min(1.0, 0.7 + 0.3 * t), dim=dim)
            else:
                img = full
            z = 1.0 + zoom_total * (k + 1) / max(1, freeze_n)
            arr = np.asarray(img)
            M = np.array([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]], np.float32)
            arr = cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            seg_frames.append(arr)
        if enc:
            for f in seg_frames:
                enc.stdin.write(np.ascontiguousarray(f).tobytes())
        total += len(seg_frames)
        print('shot %d: %s T=%.2f lead=%d freeze=%d' % (i + 1, src, T, lead_n, freeze_n), flush=True)

    if enc:
        enc.stdin.close()
        enc.wait()
    print('frames', total, 'expected', bounds[-1], flush=True)


if __name__ == '__main__':
    main()
