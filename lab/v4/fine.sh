M=/workspaces/video-editing-rules/lab/media/v4; cd $M; rm -rf fine && mkdir fine
for t in 30.9 31.1 31.3 31.5 31.7 31.9 32.1 32.3; do ffmpeg -v error -ss $t -i src_F42fW1CfHxk.mp4 -frames:v 1 -vf "crop=1200:600:600:300,scale=300:150,drawtext=text='$t':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black" fine/g_$t.jpg; done
for t in 61.70 61.75 61.80 61.85 61.90 61.95 62.00 62.05; do ffmpeg -v error -ss $t -i src_F42fW1CfHxk.mp4 -frames:v 1 -vf "crop=900:450:700:350,scale=300:150,drawtext=text='$t':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black" fine/b_$t.jpg; done
python3 -c "
from PIL import Image; import glob
g=sorted(glob.glob('fine/g_*.jpg')); b=sorted(glob.glob('fine/b_*.jpg'))
S=Image.new('RGB',(1200,600))
for i,f in enumerate(g): S.paste(Image.open(f),((i%4)*300,(i//4)*150))
for i,f in enumerate(b): S.paste(Image.open(f),((i%4)*300,300+(i//4)*150))
S.save('fine.jpg',quality=85)"
cd /workspaces/video-editing-rules/lab/v3 && ./xfer.sh $M/fine.jpg && (cd /tmp/x && git rev-parse HEAD)
