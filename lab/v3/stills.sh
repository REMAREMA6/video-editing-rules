#!/bin/bash
cd /workspaces/video-editing-rules/lab/v3
V=${1:-edit_preview.mp4}; shift
rm -rf st && mkdir st
for t in "$@"; do ffmpeg -v error -y -ss $t -i $V -frames:v 1 -vf scale=270:-1 st/p_$t.jpg; done
python3 - <<'P'
from PIL import Image; import glob
fs=sorted(glob.glob('st/p_*.jpg'),key=lambda f:float(f[5:-4])); im=[Image.open(f) for f in fs]
w,h=im[0].size; n=5; r=(len(im)+n-1)//n; S=Image.new('RGB',(w*n,h*r))
for i,x in enumerate(im): S.paste(x,((i%n)*w,(i//n)*h))
S.save('st/sheet.jpg',quality=85); print(len(fs))
P
