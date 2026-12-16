D=/workspaces/video-editing-rules/lab/v4; cd $D && base64 -d v5.b64 | gunzip > v5_edit.py && rm -f v5still_*.jpg
python3 v5_edit.py 0.5 --hitstills --noflash 2>&1 | tail -2
python3 - <<'P'
from PIL import Image, ImageDraw; import glob
fs=sorted(glob.glob('v5still_*.jpg')); im=[Image.open(f) for f in fs]; n=4; r=(len(im)+n-1)//n
S=Image.new('RGB',(300*n,169*r))
for i,(f,x) in enumerate(zip(fs,im)):
    x=x.resize((300,169)); d=ImageDraw.Draw(x); d.rectangle([0,0,48,12],fill=(0,0,0)); d.text((2,1),f[8:13],fill=(255,255,0)); S.paste(x,((i%n)*300,(i//n)*169))
S.save('v5hits.jpg',quality=85); print(len(fs))
P
cd ../v3 && ./xfer.sh ../v4/v5hits.jpg && (cd /tmp/x && git rev-parse HEAD)
