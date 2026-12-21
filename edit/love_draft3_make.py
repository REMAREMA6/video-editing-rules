# Draft 3: one clip per "love me", quick move then near-freeze, 21.87 s, no repeat.
# Run beside love_draft2.py; it writes love_draft3.py.
# love_draft3.py needs song22.wav: the reference video's audio (ffmpeg -i ref.mp4 -vn song22.wav).
import re
s=open('love_draft2.py').read()
cut=[0,3.4,6.5,9.4,12.5,14.3,15.75,17.15,18.5,21.87]; freeze=[1.2,4.2,7.2,10.1,13.2,14.9,16.3,17.7,19.1]
speed={"welcome":1.0,"kick":1.0,"lookup":1.0,"raise":1.5,"down":1.5,"siuu":2.0,"tears":1.0,"embrace":1.5,"pair":1.2}
k=iter(range(9))
def shot(m):
    i=next(k); name=m[1]; sp=float(m[3])
    s0=sp-speed[name]*(freeze[i]-cut[i])
    return f'("{name}",{m[2]},{cut[i]},{cut[i+1]},{s0:.2f},{sp},{freeze[i]},'
s,n=re.subn(r'\("(\w+)",(\d),[\d.]+,[\d.]+,[\d.]+,([\d.]+),[\d.]+,',shot,s)
assert n==9
for a,b in [('HOLD = 0.07','HOLD = 0.035'),('END = 57.87','END = 21.87'),('"song.wav"','"song22.wav"'),('r = t-slow, .25','r = t-slow, .15'),
            ('k*.14','k*.09'),('z = 1 + .04*','z = 1 + .025*'),('t > END-.8','t > END-.4'),('(END-t)/.8','(END-t)/.4')]:
    assert a in s, a; s=s.replace(a,b)
open('love_draft3.py','w').write(s)
