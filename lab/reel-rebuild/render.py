# Rebuild of the reference reel: picture
import subprocess,re,math,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D='/root/sd/build/dl/';W,H,F=1080,1920,30;END=47.4
BG=(244,240,233);INK=(22,24,30);RED=(232,52,40);WHITE=(255,255,255);GOLD=(255,204,64)
def font(sz,w='Bold'):
    p=subprocess.run(['fc-match','-f','%{file}',f'Inter Display:style={w}'],capture_output=True,text=True).stdout
    return ImageFont.truetype(p,sz)
FC={}
def f(sz,w='Bold'):
    if (sz,w) not in FC:FC[(sz,w)]=font(sz,w)
    return FC[(sz,w)]
ease=lambda t:1-(1-max(0,min(1,t)))**3
def back(t):
    t=max(0,min(1,t))-1;return 1+t*t*(2.2*t+1.2)
def curve(gain):
    out=[]
    for v in range(256):
        x=v/255*gain;x=x+0.55*(x-0.5)*x*(1-x)          # contrast
        x-=0.07*max(0,x-0.6)/0.4*min(1,x)              # highlights down
        out.append(int(max(0,min(1,x))*255+0.5))
    return out
LUT=curve(0.965)+curve(1.0)+curve(1.045)
def grade(im): return ImageEnhance.Color(im.point(LUT)).enhance(0.95)
class Clip:
    def __init__(s,name,start,w,h,cx=0.5,cy=0.5):
        vf=f'fps={F},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}:(iw-{w})*{cx}:(ih-{h})*{cy}'
        s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-i',D+name,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=w*h*3*2)
        s.w,s.h,s.last=w,h,None
    def next(s):
        b=s.p.stdout.read(s.w*s.h*3)
        if len(b)==s.w*s.h*3:s.last=grade(Image.frombytes('RGB',(s.w,s.h),b))
        return s.last
clips={}
NOW=[0];got={}
def clip(key,*a,**k):
    if key not in clips:clips[key]=Clip(*a,**k)
    if got.get(key,(None,None))[0]!=NOW[0]:got[key]=(NOW[0],clips[key].next())
    return got[key][1]
# ---- speaker: source times follow the speech edit
A=[(0,1.8,'Raw footage.mov',0),(1.8,5.47,'Raw footage.mov',1.87),(5.47,8.8,'Raw footage.mov',5.67),(8.8,9.4,'Raw footage.mov',9.13),(9.4,11.93,'Raw footage.mov',9.93),(11.93,17.37,'Raw footage.mov',12.6),(17.37,19.93,'Raw footage.mov',18.2),
 (19.93,22.37,'Raw footage.mov',20.98),(22.37,24.87,'Raw footage.mov',23.57),(24.87,32.53,'Raw footage.mov',26.27),(32.53,34.77,'Raw footage.mov',33.93),(34.77,38.23,'Raw footage.mov',36.3),(38.23,43.27,'Raw footage.mov',40.07),(43.27,47.4,'Raw footage.mov',45.43)]
def speaker(t,zoom=1.0):
    i=next(i for i,a in enumerate(A) if a[0]<=t<a[1] or i==len(A)-1)
    im=clip(('spk',i),A[i][2],A[i][3],W,H)
    if zoom>1.001:
        cw,ch=W/zoom,H/zoom;x=(W-cw)/2;y=(H-ch)*0.32
        im=im.resize((W,H),Image.BILINEAR,box=(x,y,x+cw,y+ch))
    return im.copy()
shade=Image.open(D+'Sadow.png').convert('RGBA').resize((W,H))
# ---- captions
def parse(s):
    h,m,x=s.split(':');return int(h)*3600+int(m)*60+float(x.replace(',','.'))
words=[]
for b in open(D+'last tuts from scratch_1.srt',encoding='utf-8-sig').read().replace('\r','').strip().split('\n\n'):
    l=b.split('\n');a,z=l[1].split(' --> ');words.append((parse(a),parse(z),' '.join(l[2:])))
groups=[];g=[]
for w in words:
    g.append(w)
    if len(' '.join(x[2] for x in g))>=20 or w[2][-1] in '.,' or len(g)==4:groups.append(g);g=[]
if g:groups.append(g)
KEY={'bookkeeper','everything','three','yourself','cheapest','leave','program','strategist','brand','profit','relieved','free','below','one-stop','tax','firm'}
def text(c,xy,s,font,fill,alpha=1.0,shadow=True,anchor='mm',scale=1.0):
    if alpha<=0:return
    bb=font.getbbox(s);tw,th=bb[2]-bb[0],bb[3]-bb[1]
    lay=Image.new('RGBA',(tw+60,th+60),(0,0,0,0));d=ImageDraw.Draw(lay)
    if shadow:
        d.text((34-bb[0],38-bb[1]),s,font=font,fill=(0,0,0,170));lay=lay.filter(ImageFilter.GaussianBlur(7));d=ImageDraw.Draw(lay)
    d.text((30-bb[0],30-bb[1]),s,font=font,fill=fill+(255,))
    if scale!=1:lay=lay.resize((max(1,int(lay.width*scale)),max(1,int(lay.height*scale))),Image.BILINEAR)
    if alpha<1:lay.putalpha(lay.getchannel('A').point(lambda v:int(v*alpha)))
    x,y=xy
    if anchor=='mm':x-=lay.width/2
    else:x-=30
    c.paste(lay,(int(x),int(y-lay.height/2)),lay)
def captions(c,t,y=1360,dark=False):
    for i,g in enumerate(groups):
        a=g[0][0];z=groups[i+1][0][0] if i+1<len(groups) else END
        if not(a-0.08<=t<z-0.08):continue
        lines=[[]]
        for w in g:
            key=w[2].strip('.,').lower() in KEY
            k_=1.2 if dark else 1.0
            fo=f(int((104 if key else 76)*k_),'Black' if key else 'SemiBold')
            wd=fo.getlength(w[2])
            if lines[-1] and sum(x[2]+26 for x in lines[-1])+wd>900:lines.append([])
            lines[-1].append((w,fo,wd,key))
        for li,ln in enumerate(lines):
            x=W/2-(sum(q[2] for q in ln)+26*(len(ln)-1))/2
            for w,fo,wd,key in ln:
                p=(t-w[0]+0.1)/0.18
                if p>0:
                    col=(RED if dark else GOLD) if key else (INK if dark else WHITE)
                    text(c,(x+wd/2,y+li*(150 if dark else 125)+(1-ease(p))*40),w[2],fo,col,ease(p),shadow=not dark,scale=0.8+0.2*back(p) if key else 1)
                x+=wd+26
# ---- graphic pieces
def card(c,box,im,p,r=40):
    if p<=0 or im is None:return
    x,y,w,h=box;y=int(y+(1-back(p))*220)
    sh=Image.new('RGBA',(w+120,h+120),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((60,75,60+w,75+h),r,fill=(0,0,0,80));sh=sh.filter(ImageFilter.GaussianBlur(28))
    c.paste(sh,(x-60,y-60),sh)
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=int(255*min(1,p*2)))
    c.paste(im,(x,y),m)
def chip(c,xy,label,p,fill=WHITE,ink=INK,w=None,size=58):
    if p<=0:return
    fo=f(size);tw=w or int(fo.getlength(label))+90;h=size+64
    lay=Image.new('RGBA',(tw+80,h+80),(0,0,0,0));d=ImageDraw.Draw(lay)
    d.rounded_rectangle((40,52,40+tw,52+h),h//2,fill=(0,0,0,60));lay=lay.filter(ImageFilter.GaussianBlur(16));d=ImageDraw.Draw(lay)
    d.rounded_rectangle((40,40,40+tw,40+h),h//2,fill=fill+(255,));d.text((40+tw/2,40+h/2),label,font=fo,fill=ink,anchor='mm')
    s=0.6+0.4*back(p);lay=lay.resize((int(lay.width*s),int(lay.height*s)),Image.BILINEAR)
    if p<0.5:lay.putalpha(lay.getchannel('A').point(lambda v:int(v*p*2)))
    c.paste(lay,(int(xy[0]-lay.width/2),int(xy[1]-lay.height/2)),lay)
def arrow(d,a,b,p,col=INK,wid=10):
    if p<=0:return
    mx,my=(a[0]+b[0])/2+60,(a[1]+b[1])/2-20
    n=int(40*ease(p))
    pts=[((1-u)**2*a[0]+2*(1-u)*u*mx+u*u*b[0],(1-u)**2*a[1]+2*(1-u)*u*my+u*u*b[1]) for u in [i/40 for i in range(n+1)]]
    if len(pts)<3:return
    d.line(pts,fill=col,width=wid,joint='curve')
    (x1,y1),(x2,y2)=pts[-3],pts[-1];an=math.atan2(y2-y1,x2-x1)
    d.polygon([(x2+22*math.cos(an),y2+22*math.sin(an)),(x2+30*math.cos(an+2.5),y2+30*math.sin(an+2.5)),(x2+30*math.cos(an-2.5),y2+30*math.sin(an-2.5))],fill=col)
def page():
    return Image.new('RGB',(W,H),BG)
burst=Image.open(D+'20240117_190827_0000.png').convert('RGBA')
man=Image.open(D+'078af1c0510258d828f2cd57a87e522b.png').convert('RGBA')
man=man.crop(man.getbbox());man=man.resize((520,int(man.height*520/man.width)),Image.LANCZOS)
def p_(t,a,d=0.35):return max(0,min(1,(t-a)/d))
def frame(t,sel):
    if sel<1.8:
        c=speaker(t,1.04+0.10*ease(t/0.35)+0.02*t)
        c.paste(shade,(0,0),shade)
        text(c,(W/2,1270),"Your clients don't want a",f(72,'SemiBold'),WHITE,ease(t/0.2))
        p=p_(t,0.9,0.25);text(c,(W/2,1420),'BOOKKEEPER',f(128,'Black'),GOLD,p,scale=1.18-0.18*ease(p))
    elif sel<8.8:
        c=page()
        im=clip('recv','businesswoman-sorts-receipts-uses-calculator-balan-2026-01-22-22-34-55-utc.mp4',4.6,960,760,cx=0.45)
        q=ease(p_(t,2.0,1.0))
        if q>=1:card(c,(60,170,960,760),im,1)
        elif q>0:
            full=c.copy();card(full,(60,170,960,760),im,1)
            m=Image.new('L',(W,H),0);ImageDraw.Draw(m).pieslice((-460,-530,1540,1630),-90,-90+360*q,fill=255)
            c.paste(full,(0,0),m.filter(ImageFilter.GaussianBlur(6)))
        chip(c,(W/2,1020),'One firm. Everything.',p_(t,2.4),INK,WHITE,size=64)
        for k,(a,lab) in enumerate([(4.3,'Bookkeeping'),(6.5,'In-depth tax planning'),(7.7,'Like the Big Four')]):
            chip(c,(W/2,1170+k*140),lab,p_(t,a),RED if k==2 else WHITE,WHITE if k==2 else INK,w=760)
        captions(c,t,1620,dark=True)
    elif sel<11.93:
        c=speaker(t,1.12 if t<9.4 else 1.0+0.05*(t-9.4)/2.5)
        c.paste(shade,(0,0),shade)
        chip(c,(290,330),'You: the books',p_(t,9.55),WHITE,INK)
        chip(c,(770,470),'Someone else: T2',p_(t,11.0),RED,WHITE)
        captions(c,t)
    elif sel<17.37:
        c=page()
        s=1500;b=burst.resize((s*1080//1500,int(s*1920/1500)),Image.LANCZOS).rotate((t-11.93)*9,Image.BILINEAR)
        b.putalpha(b.getchannel('A').point(lambda v:v))
        bb=b.copy();bb=Image.composite(bb,Image.new('RGBA',bb.size,(0,0,0,0)),Image.eval(bb.convert('L'),lambda v:255 if v>20 else 0))
        bb.putalpha(Image.eval(b.convert('RGB').getchannel('R'),lambda v:int(v*0.35)))
        c.paste(bb,((W-bb.width)//2,760-bb.height//2),bb)
        pm=p_(t,11.73,0.6);c.paste(man,((W-man.width)//2,int(760-man.height/2+(1-back(pm))*500)),man)
        d=ImageDraw.Draw(c)
        chip(c,(W/2,190),'Your client',p_(t,12.1),INK,WHITE,size=70)
        items=[(12.2,'Bookkeeper',(230,400),(360,600)),(13.2,'Someone else: tax strategy',(660,1270),(640,1010)),(14.83,'3 relationships',(350,1430),(400,1040))]
        for k,(a,lab,pos,tip) in enumerate(items):
            arrow(d,(pos[0],pos[1]+(70 if pos[1]<760 else -70)),tip,p_(t,a+0.15,0.4),RED)
        for a,lab,pos,tip in items:
            chip(c,pos,lab,p_(t,a),RED if lab[0]=='3' else WHITE,WHITE if lab[0]=='3' else INK)
        captions(c,t,1620,dark=True)
    elif sel<19.93:
        c=speaker(t,1.02+0.12*ease((t-17.37)/0.3));c.paste(shade,(0,0),shade);captions(c,t)
    elif sel<22.37:
        c=speaker(t,1.0+0.04*(t-19.93));c.paste(shade,(0,0),shade)
        a=ease((t-21.13)/0.2)
        one=c.copy();chip(one,(W/2,320),'The firms that win',p_(t,20.2,0.3),INK,WHITE,size=70)
        two=c.copy();chip(two,(W/2,320),'Cheapest',1 if t>=21.13 else 0,WHITE,INK,size=76)
        c=Image.blend(one,two,a)
        q=ease(p_(t,22.1,0.2))
        if q>0:ImageDraw.Draw(c).line((330,335,330+420*q,300),fill=RED,width=16)
        captions(c,t)
    elif sel<24.87:
        c=speaker(t,1.14-0.08*ease((t-22.37)/2.5));c.paste(shade,(0,0),shade);captions(c,t)
    elif sel<32.53:
        c=page()
        im=clip('team','team-of-young-it-programers-working-on-desktop-com-2026-01-22-14-34-28-utc.mp4',0,960,700,cx=0.35)
        card(c,(60,160,960,700),im,p_(t,24.87,0.45))
        chip(c,(W/2,940),'We built a program',p_(t,25.2),INK,WHITE,size=66)
        for k,(a,lab) in enumerate([(26.4,'Partner with a licensed CPA'),(29.0,'Offer full T2 tax services'),(30.9,'Tax planning'),(31.8,'Under your brand')]):
            chip(c,(W/2,1090+k*130),lab,p_(t,a),RED if k==3 else WHITE,WHITE if k==3 else INK,w=860,size=52)
        captions(c,t,1670,dark=True)
    elif sel<34.77:
        c=speaker(t,1.02+0.14*ease((t-33.4)/0.25));c.paste(shade,(0,0),shade)
        p=p_(t,33.35,0.25);text(c,(W/2,330),'YOUR PROFIT',f(130,'Black'),GOLD,p,scale=1.4-0.4*ease(p))
        captions(c,t)
    elif sel<39.07:
        c=speaker(t,1.04);c.paste(shade,(0,0),shade);captions(c,t)
    elif sel<43.27:
        c=clip('man','smiling-caucasian-man-entrepreneur-client-in-offic-2025-12-17-05-33-41-utc.mov',2.6,W,H,cx=0.52).copy()
        z=1+0.03*max(0,t-39.07);c=c.resize((W,H),Image.BILINEAR,box=((W-W/z)/2,(H-H/z)/2,(W+W/z)/2,(H+H/z)/2))
        c.paste(shade,(0,0),shade);captions(c,t,1400)
    else:
        c=speaker(t,1.03+0.08*ease((t-43.27)/0.3));c.paste(shade,(0,0),shade)
        captions(c,t,1250)
        d_=t-43.64
        if d_>0:
            k=1-math.exp(-9*d_)*math.cos(19*d_)
            chip(c,(W/2,1600+(1-k)*330),'FREE VIDEO BELOW',1,RED,WHITE,w=800,size=70)
        if t>46.3:
            y=1730+18*math.sin((t-46.3)*9);d=ImageDraw.Draw(c)
            d.polygon([(470,y),(610,y),(540,y+80)],fill=WHITE)
    return c
def blur(c,r): return c.filter(ImageFilter.GaussianBlur(r)) if r>0.5 else c
def zoomed(c,z): return c.resize((W,H),Image.BILINEAR,box=((W-W/z)/2,(H-H/z)/2,(W+W/z)/2,(H+H/z)/2))
def zblur(c,s):
    a=np.asarray(c,np.float32).copy()
    for j in range(1,6):a+=np.asarray(zoomed(c,1+0.07*s*j),np.float32)
    return Image.fromarray((a/6).astype(np.uint8))
# start, end, last moment of the outgoing scene, first moment of the incoming one, kind
TR=[(1.67,2.53,1.79,1.81,'blurdissolve'),(8.53,9.07,8.79,8.81,'zoomblur'),(11.73,12.53,11.92,11.94,'blurdissolve'),
    (22.20,22.60,22.36,22.38,'dissolve'),(38.73,39.40,39.06,39.08,'dissolve')]
def alive(c,t,sel):
    starts=[0,1.8,8.8,11.93,17.37,19.93,22.37,24.87,32.53,34.77,39.07,43.27]
    a=max(s for s in starts if s<=sel+0.001)
    return zoomed(c,1+0.007*max(0,t-a))
def shot(t,sel): return alive(frame(t,sel),t,sel)
def compose(t):
    for a,z,o,i,kind in TR:
        if a<=t<z:
            p=(t-a)/(z-a);x=shot(t,o);y=shot(t,i)
            if kind=='dissolve':return Image.blend(x,y,p)
            s=math.sin(math.pi*p)
            if kind=='blurdissolve':return Image.blend(blur(x,28*s),blur(y,28*s),ease(p) if p>0.5 else p)
            return zblur(x if p<0.5 else y,s)
    return shot(t,t)
out=sys.argv[1]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','22','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for n in range(int(END*F)):
    t=n/F;NOW[0]=n;enc.stdin.write(compose(t).tobytes())
enc.stdin.close();enc.wait();print('done',enc.returncode)
