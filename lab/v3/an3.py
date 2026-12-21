import json, subprocess, numpy as np, cv2, librosa
from scenedetect import detect, ContentDetector
V='ronaldo_chile.mp4'; S='passo_bem_solto_slowed.wav'
sc=detect(V, ContentDetector(threshold=27, min_scene_len=8)); cap=cv2.VideoCapture(V); shots=[]
for i,(a,b) in enumerate(sc):
    s,e=a.seconds,b.seconds
    if e-s<0.4: continue
    fr=[];d=[];prev=None
    for t in np.linspace(s+0.05,e-0.05,6):
        cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=cap.read()
        if not ok: break
        g=cv2.cvtColor(cv2.resize(f,(160,90)),cv2.COLOR_BGR2GRAY).astype(float)
        if prev is not None: d.append(abs(g-prev).mean())
        prev=g; fr.append(f)
    if len(fr)<3: continue
    shots.append({'i':len(shots),'start':round(s,2),'end':round(e,2),'motion':round(float(np.mean(d)),1)})
    strip=np.hstack([cv2.resize(fr[k],(192,108)) for k in (0,len(fr)//2,-1)])
    cv2.putText(strip,f"#{shots[-1]['i']} {s:.1f}-{e:.1f}",(4,14),0,0.45,(0,255,255),1)
    cv2.imwrite(f'sh/{shots[-1]["i"]:03d}.jpg',strip)
json.dump(shots,open('shots.json','w'),indent=0)
y,sr=librosa.load(S,sr=22050); tempo,beats=librosa.beat.beat_track(y=y,sr=sr,units='time')
on=librosa.onset.onset_strength(y=y,sr=sr); ot=librosa.times_like(on,sr=sr)
rms=librosa.feature.rms(y=y)[0]; rt=librosa.times_like(rms,sr=sr)
hit=np.interp(beats,ot,on); hit/=hit.max()
eb=np.array([rms[(rt>=b)&(rt<b+0.6)].mean() for b in beats]); eb=(eb-eb.min())/(eb.max()-eb.min())
json.dump({'tempo':float(np.atleast_1d(tempo)[0]),'beats':[round(float(b),3) for b in beats],'hit':[round(float(h),3) for h in hit],'energy':[round(float(e),3) for e in eb]},open('song.json','w'))
print(len(shots),'shots; tempo',float(np.atleast_1d(tempo)[0]),len(beats),'beats')
# coarse energy per 4 s
for t0 in range(0,116,4): print(t0, round(float(rms[(rt>=t0)&(rt<t0+4)].mean()),3), end=' | ')
