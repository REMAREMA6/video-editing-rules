import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = sys.argv[1]; OUT = sys.argv[2]; FONT = sys.argv[3]
W, H, FPS = 1080, 1200, 60
# name, file, out window, time map (out,src), crop centre keys (src, x fraction), crop y band, letters(x,y,size,angle), first-letter time
S = [
 ("welcome",1,0.0,3.7,[(0,14.6),(0.5,15.6),(3.7,17.8)],[(14.6,.43),(16.2,.42),(17.8,.40)],(0,1),
   [(150,760,200,8),(330,800,200,3),(760,800,200,-3),(930,760,200,-8)],0.5),
 ("kick",2,3.7,6.8,[(3.7,43.0),(4.1,43.7),(4.37,43.7),(6.8,44.6)],[(43.0,.55),(43.7,.66),(44.6,.60)],(.13,1),
   [(110,300,170,12),(260,265,170,6),(410,245,170,0),(560,245,170,-6)],4.1),
 ("lookup",3,6.8,9.8,[(6.8,31.9),(7.1,32.35),(9.8,33.95)],[(31.9,.50),(33.0,.56),(34.0,.51)],(0,1),
   [(120,330,220,10),(150,590,220,-6),(930,330,220,-10),(900,590,220,6)],7.1),
 ("raise",4,9.8,12.2,[(9.8,52.76),(10.1,53.3),(12.2,54.45)],[(52.8,.62),(53.6,.55),(54.45,.50)],(.09,1),
   [(130,640,190,30),(215,480,190,26),(300,330,190,22),(385,190,190,18)],10.1),
 ("down",5,12.2,14.3,[(12.2,62.5),(12.3,62.62),(14.3,63.9)],[(62.6,.70),(63.2,.747),(63.9,.66)],(.085,.915),
   [(130,960,230,-4),(330,975,230,3),(540,960,230,-3),(750,975,230,4)],12.3),
 ("siuu",6,14.3,15.7,[(14.3,14.9),(15.0,15.75),(15.7,16.6)],[(14.9,.57),(15.25,.50),(15.6,.38),(16.0,.42),(16.6,.49)],(0,.73),
   [(140,470,210,8),(160,720,210,-8),(920,470,210,-8),(900,720,210,8)],14.7),
 ("roar",2,15.7,16.9,[(15.7,9.42),(16.0,9.62),(16.33,9.62),(16.9,9.86)],[(9.42,.36),(9.86,.33)],(0,1),[],0),
 ("tears",5,16.9,17.6,[(16.9,11.4),(17.6,11.8)],[(11.4,.60),(11.8,.62)],(.085,.915),[],0),
 ("embrace",7,17.6,19.0,[(17.6,3.3),(19.0,4.4)],[(3.3,.61),(3.8,.63),(4.4,.60)],(0,1),[],0),
 ("pair",8,19.0,21.87,[(19.0,4.15),(21.87,5.55)],[(4.1,.50),(4.8,.54),(5.55,.47)],(0,1),
   [(180,1010,190,0),(420,1010,190,0),(660,1010,190,0),(900,1010,190,0)],19.0),
]
def info(p):
    o = subprocess.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height,r_frame_rate","-of","csv=p=0",p]).decode().strip().split(",")
    n,d = o[2].split("/"); return int(o[0]), int(o[1]), float(n)/float(d)
def load(p, a, b):
    w,h,fps = info(p)
    raw = subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-i",p,"-t",str(b-a),"-f","rawvideo","-pix_fmt","bgr24","-"])
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w,3), fps
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def between(a, b, t):
    ga = cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5)
    gb = cv2.resize(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5)
    if np.mean(cv2.absdiff(ga,gb)) > 40: return a if t < .5 else b
    h,w = a.shape[:2]
    gx,gy = np.meshgrid(np.arange(w,dtype=np.float32), np.arange(h,dtype=np.float32))
    def warp(img, f, s):
        f = cv2.resize(f,(w,h))*2*s
        return cv2.remap(img, gx-f[...,0], gy-f[...,1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    fa = dis.calc(ga,gb,None); fb = dis.calc(gb,ga,None)
    return cv2.addWeighted(warp(a,fa,t), 1-t, warp(b,fb,1-t), t, 0)
cache = {}
def glyph(ch, size, ang):
    k = (ch,size,ang)
    if k not in cache:
        c = int(size*2)
        m = Image.new("L",(c,c),0)
        ImageDraw.Draw(m).text((c/2,c/2), ch, font=ImageFont.truetype(FONT,size), fill=255, anchor="mm")
        m = m.rotate(ang, resample=Image.BICUBIC)
        core = np.asarray(m,np.float32)/255
        glow = np.asarray(m.filter(ImageFilter.GaussianBlur(size*.09)),np.float32)/255
        cache[k] = np.clip(core + glow*.85, 0, 1)
    return cache[k]
def put(img, al, x, y):
    h,w = al.shape; x0,y0 = int(x-w/2), int(y-h/2)
    ax,ay = max(0,-x0), max(0,-y0); bx,by = min(w,W-x0), min(h,H-y0)
    if bx<=ax or by<=ay: return
    a = al[ay:by,ax:bx,None]
    r = img[y0+ay:y0+by, x0+ax:x0+bx]
    r[:] = (r*(1-a) + 255*a).astype(np.uint8)
def grade(f):
    hsv = cv2.cvtColor(f,cv2.COLOR_BGR2HSV); hsv[...,1] = cv2.LUT(hsv[...,1], sat)
    return cv2.LUT(cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR), lut)
sat = np.clip(np.arange(256)*.85,0,255).astype(np.uint8)
x = np.arange(256)/255.0
lut = np.clip(((x-.5)*1.12+.48)*255,0,255).astype(np.uint8)
stills = [float(v) for v in sys.argv[4:]]
enc = None
if not stills:
    enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"{V}/ref.mp4",
      "-map","0:v","-map","1:a","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart",OUT], stdin=subprocess.PIPE)
for si,(name,clip,o0,o1,tm,cx,band,letters,lt) in enumerate(S):
    n0, n1 = round(o0*FPS), round(o1*FPS)
    times = [n/FPS for n in range(n0,n1)]
    if stills:
        times = [t for t in stills if o0 <= t < o1]
        if not times: continue
    src = [p[1] for p in tm]; a = min(src)-.1; frames, fps = load(f"{V}/m{clip}.mp4", a, max(src)+.3)
    for t in times:
        ts = float(np.interp(t, [p[0] for p in tm], src))
        p = (ts-a)*fps; i = min(int(p), len(frames)-2); fr = p-i
        sh, sw = frames[0].shape[:2]
        y0, y1 = int(band[0]*sh), int(band[1]*sh); cw = int((y1-y0)*W/H)
        c = float(np.interp(ts, [k[0] for k in cx], [k[1] for k in cx]))
        x0 = int(np.clip(c*sw - cw/2, 0, sw-cw))
        A = frames[i][y0:y1, x0:x0+cw]
        f = (frames[min(i+int(fr>=.5),len(frames)-1)][y0:y1, x0:x0+cw] if name=="roar" else A) if (fr < .04 or name=="roar") else between(np.ascontiguousarray(A), np.ascontiguousarray(frames[i+1][y0:y1, x0:x0+cw]), fr)
        f = cv2.resize(f, (W,H), interpolation=cv2.INTER_CUBIC)
        hit = lt if letters else o0
        # short push-in on the sound hit
        d = t-hit
        if 0 <= d < .25 and name not in ("welcome","pair"):
            z = 1 + .06*(1-d/.25); M = np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*H/2]])
            f = cv2.warpAffine(f, M, (W,H), borderMode=cv2.BORDER_REPLICATE)
        f = grade(f)
        for k,(lx,ly,sz,ang) in enumerate(letters):
            if t >= lt + k*.11:
                pop = max(0, 1-(t-lt-k*.11)/.12)
                put(f, glyph("LOVE"[k], int(sz*(1+.2*pop)), ang), lx, ly)
        if name == "embrace" and t-o0 < .15:
            w = 1-(t-o0)/.15; f = cv2.addWeighted(f, 1-w, np.full_like(f,255), w, 0)
        if t > 21.4:
            f = cv2.convertScaleAbs(f, alpha=max(0,(21.87-t)/.47))
        if stills: cv2.imwrite(f"{OUT}/st_{int(t*100):04d}.jpg", cv2.resize(f,(360,400)))
        else: enc.stdin.write(f.tobytes())
    print(name, "done", flush=True)
if enc: enc.stdin.close(); enc.wait(); print("exit", enc.returncode)
