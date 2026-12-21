import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = sys.argv[1]; OUT = sys.argv[2]; FONT = sys.argv[3]
W, H, FPS = 972, 1080, 60
HOLD = 0.07
L = lambda *a: [(x, y, z, g) for x, y, z, g in a]
# name, file, out start, out end, src start, src peak, out time the slow moment starts (None = no slow), crop keys, band, letters
S = [
 ("welcome",1,0.0,7.1,13.9,16.2,4.1,[(14.6,.43),(16.2,.42),(17.8,.40)],(0,1),L((135,680,180,8),(300,720,180,3),(720,720,180,-3),(840,680,180,-8))),
 ("kick",2,7.1,13.1,41.15,43.83,10.1,[(41.15,.45),(42.5,.55),(43.0,.60),(43.83,.66),(44.6,.62)],(.13,1),L((100,270,150,12),(230,235,150,6),(365,220,150,0),(500,220,150,-6))),
 ("lookup",3,13.1,19.1,30.5,33.5,16.1,[(30.5,.55),(31.9,.50),(33.0,.56),(34.0,.51)],(0,1),L((110,300,200,10),(135,530,200,-6),(835,300,200,-10),(810,530,200,6))),
 ("raise",4,19.1,25.1,50.3,52.0,22.1,[(50.3,.42),(52.3,.40)],(.09,1),L((150,870,170,8),(335,900,170,3),(600,900,170,-3),(800,870,170,-8))),
 ("down",5,25.1,31.1,61.0,63.9,28.1,[(61.0,.62),(62.6,.70),(63.2,.747),(63.9,.66),(64.3,.66)],(.085,.915),L((120,870,210,-4),(310,885,210,3),(495,870,210,-3),(680,885,210,4))),
 ("siuu",6,31.1,37.1,13.6,16.45,34.1,[(13.6,.45),(14.2,.50),(14.9,.57),(15.25,.50),(15.6,.38),(16.0,.42),(16.6,.49),(17.0,.49)],(0,.73),L((125,420,190,8),(140,650,190,-8),(830,420,190,-8),(815,650,190,8))),
 ("tears",5,37.1,43.1,9.5,10.45,40.1,[(9.5,.60),(10.8,.62)],(.085,.915),L((120,880,200,8),(300,915,200,3),(670,915,200,-3),(850,880,200,-8))),
 ("embrace",7,43.1,49.1,1.6,4.3,46.1,[(1.6,.55),(3.3,.61),(3.8,.63),(4.4,.60),(4.8,.60)],(0,1),L((120,900,190,8),(300,935,190,3),(670,935,190,-3),(850,900,190,-8))),
 ("pair",8,49.1,57.87,3.0,5.0,52.0,[(3.0,.50),(4.1,.50),(4.8,.54),(5.55,.47)],(0,1),L((160,910,170,0),(380,910,170,0),(600,910,170,0),(820,910,170,0))),
]
END = 57.87
def info(p):
    o = subprocess.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height,r_frame_rate","-of","csv=p=0",p]).decode().strip().split(",")
    n,d = o[2].split("/"); return int(o[0]), int(o[1]), float(n)/float(d)
def load(p, a, b):
    w,h,fps = info(p)
    raw = subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-i",p,"-t",str(b-a),"-f","rawvideo","-pix_fmt","bgr24","-"])
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w,3), fps
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
flows = {}
def between(a, b, t, key):
    if key not in flows:
        ga = cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5)
        gb = cv2.resize(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5)
        if np.mean(cv2.absdiff(ga,gb)) > 40: flows[key] = None
        else:
            h,w = a.shape[:2]
            flows[key] = [cv2.resize(dis.calc(x,y,None),(w,h))*2 for x,y in ((ga,gb),(gb,ga))]
    if flows[key] is None: return a if t < .5 else b
    h,w = a.shape[:2]
    if (w,h) not in flows: flows[(w,h)] = np.dstack(np.meshgrid(np.arange(w,dtype=np.float32), np.arange(h,dtype=np.float32)))
    fa,fb = flows[key]; g = flows[(w,h)]
    warp = lambda img,f,k: cv2.remap(img, g-f*k, None, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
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
sat = np.clip(np.arange(256)*.93,0,255).astype(np.uint8)
x = np.arange(256)/255.0
lut = np.clip(((x-.5)*1.08+.49)*255,0,255).astype(np.uint8)
def srctime(t, o0, o1, s0, sp, slow):
    if slow is None: return s0 + (sp-s0)*(t-o0)/(o1-o0)
    v = (sp-s0)/(slow-o0)
    if t <= slow: return s0 + v*(t-o0)
    d, r = t-slow, .25
    # ease from playing speed down to almost still
    if d < r: return sp + v*d - (v-HOLD)*d*d/(2*r)
    return sp + v*r - (v-HOLD)*r/2 + HOLD*(d-r)
stills = [float(v) for v in sys.argv[4:]]
enc = None
if not stills:
    enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","song.wav",
      "-map","0:v","-map","1:a","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",OUT], stdin=subprocess.PIPE)
for name,clip,o0,o1,s0,sp,slow,cx,band,letters in S:
    times = [n/FPS for n in range(round(o0*FPS), round(o1*FPS))]
    if stills:
        times = [t for t in stills if o0 <= t < o1]
        if not times: continue
    flows.clear(); frames = None
    a = s0-.1
    frames, fps = load(f"{V}/m{clip}.mp4", a, srctime(o1,o0,o1,s0,sp,slow)+.3)
    for t in times:
        ts = srctime(t,o0,o1,s0,sp,slow)
        p = (ts-a)*fps; i = min(int(p), len(frames)-2); fr = p-i
        sh, sw = frames[0].shape[:2]
        y0, y1 = int(band[0]*sh), int(band[1]*sh); cw = int((y1-y0)*W/H)
        c = float(np.interp(ts, [k[0] for k in cx], [k[1] for k in cx]))
        x0 = float(np.clip(c*sw - cw/2, 0, sw-cw))
        crop = lambda im: cv2.getRectSubPix(im, (cw, y1-y0), (x0+cw/2-.5, (y0+y1)/2-.5))
        
        slowing = slow is not None and t >= slow
        if (not slowing and (sp-s0)/((slow or o1)-o0) > .8) or fr < .04: f = crop(frames[min(i+int(fr>=.5),len(frames)-1)])
        else: f = crop(between(frames[i], frames[i+1], fr, (name,i)))
        f = cv2.resize(f, (W,H), interpolation=cv2.INTER_LANCZOS4)
        f = cv2.addWeighted(f, 1.35, cv2.GaussianBlur(f,(0,0),1.2), -.35, 0)
        if slowing:
            d = t-slow
            z = 1 + .04*min(d/(o1-slow),1)
            M = np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*H/2]])
            f = cv2.warpAffine(f, M, (W,H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        f = cv2.LUT(cv2.cvtColor(f,cv2.COLOR_BGR2HSV), np.dstack([np.arange(256,dtype=np.uint8),sat,np.arange(256,dtype=np.uint8)]))
        f = cv2.LUT(cv2.cvtColor(f,cv2.COLOR_HSV2BGR), lut)
        if slowing:
            for k,(lx,ly,sz,ang) in enumerate(letters):
                if t >= slow + k*.14:
                    pop = max(0, 1-(t-slow-k*.14)/.12)
                    put(f, glyph("LOVE"[k], int(.9*sz*(1+.2*pop)), ang), int(.9*lx), int(.9*ly))
        if t > END-.8: f = cv2.convertScaleAbs(f, alpha=max(0,(END-t)/.8))
        if stills: cv2.imwrite(f"{OUT}/st_{int(t*100):05d}.jpg", cv2.resize(f,(324,360)))
        else: enc.stdin.write(f.tobytes())
    print(name, "done", flush=True)
if enc: enc.stdin.close(); enc.wait(); print("exit", enc.returncode)
