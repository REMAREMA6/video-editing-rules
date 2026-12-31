# Sound: placed on what the picture does; loudest point lands ~0.1 s after the picture change
import subprocess,numpy as np,sys
D='/root/sd/build/dl/';R=48000;N=int(47.4*R)
def load(f,ss=0,dur=None):
    cmd=['ffmpeg','-v','error','-ss',str(ss),'-i',D+f]+(['-t',str(dur)] if dur else [])+['-ac','2','-ar',str(R),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def put(bus,a,at):
    i=int(at*R)
    if i<0:a=a[-i:];i=0
    a=a[:N-i];bus[i:i+len(a)]+=a
def fade(a,i=0.01,o=0.08):
    ni,no=int(i*R),int(o*R)
    if ni:a[:ni]*=np.linspace(0,1,ni)[:,None]
    if no:a[-no:]*=np.linspace(1,0,no)[:,None]
    return a
voice=np.zeros((N,2),np.float32);fx=np.zeros((N,2),np.float32);mus=np.zeros((N,2),np.float32)
C='copy_50843546-0549-40A2-9CA1-92969A5FF358.mov';Rw='Raw footage.mov'
for a,z,f,s in [(0,1.8,Rw,0),(1.8,5.47,Rw,1.87),(5.47,8.8,Rw,5.67),(8.8,9.4,Rw,9.13),(9.4,11.93,Rw,9.93),(11.93,17.37,Rw,12.6),(17.37,19.93,Rw,18.2),(19.93,22.37,Rw,20.98),(22.37,24.87,Rw,23.57),(24.87,32.53,Rw,26.27),(32.53,34.77,Rw,33.93),(34.77,38.23,Rw,36.3),(38.23,43.27,Rw,40.07),(43.27,47.4,Rw,45.43)]:
    put(voice,fade(load(f,s,z-a),0.008,0.008),a)
rms=lambda a:np.sqrt((a[np.abs(a).max(1)>0.02]**2).mean())
chain='highpass=f=80,afftdn=nr=10:nf=-45,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1:g=2,treble=g=2:f=8000,acompressor=threshold=-18dB:ratio=3:attack=8:release=120'
voice=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af',chain,'-f','f32le','-'],input=voice.tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:N].copy()
voice=np.pad(voice,((0,N-len(voice)),(0,0))).astype(np.float32)
voice*=0.13/rms(voice)
def sfx(name,event,level,dur=None,offset=0.1):
    a=load(name,0,dur)
    pk=np.abs(a).max()
    e=np.array([(a[i:i+480]**2).mean() for i in range(0,len(a),480)]);t=e.argmax()*0.01
    put(fx,fade(a*(level/pk),0.005,0.12),event+offset-t)
SW='Swoosh Main  Deep.wav';WH='Woosh transition.mp3';TAP='Iphone tab sfx.MP3.mp3';KEY='typing sfx.MP3.mp3';CL='UI click 2.MP3.mp3';ICON='Icons .wav';AT='Attachments_Small.wav'
# hook: three things at once
sfx(CL,0.0,.45);sfx(SW,0.05,.5);sfx('Tiktiktiktik fast.wav',0.9,.3,offset=0)
sfx(SW,0.9,.45)
# scene changes: swoosh
for t in [1.8,8.8,11.93,17.37,22.37,24.87,32.53,43.27]:sfx(SW,t,.42)
sfx(WH,19.93,.35)
# things that appear: one short sound each, on that thing
for t in [2.4,4.3,6.5,7.7]:sfx(KEY,t,.4,offset=0.08)
for t in [9.55,11.0]:sfx(CL,t,.35)
for t in [12.1,12.2,13.2,14.83]:sfx(TAP,t,.38,0.6)
for t in [26.4,29.0,30.9,31.8]:sfx(TAP,t,.36,0.6)
sfx(AT,1.9,.3,offset=0.15)
# something being built: running sound
a=load('Typing Fast.wav',0,2.9);put(fx,fade(a*(.18/np.abs(a).max()),0.1,0.9),25.2)
sfx('Tape extend.wav',22.1,.35)
sfx(ICON,33.35,.45);sfx(WH,33.35,.3)
# title dissolve and spring
sfx(WH,21.13,.22,offset=0.1);sfx(CL,43.64,.4,offset=0.12)
# relief (39.07-43.27): one soft lift, then nothing
sfx(WH,39.07,.28)
sfx(TAP,44.1,.4,0.6);sfx(ICON,46.3,.4)
# music: low under the voice, opens up a little for the relief
m=load('Moonlit - Dyalla.mp3',62.17,47.4);m=m[:N];mus[:len(m)]=m
mus*=0.13/rms(mus)*0.17
t=np.arange(N)/R
g=np.interp(t,[0,38.8,39.6,42.8,43.4,46.1,47.4],[1,1,2.0,2.0,1.2,1.2,0])
mus*=g[:,None]
mix=voice+fx+mus
import wave
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R)
w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes());w.close()
print('peak',np.abs(mix).max())
