#!/bin/bash
# Contact sheets of the 8 football clips, 4 frames per second, to find poses that form a letter.
set -e
M=/tmp/media; mkdir -p $M
rm -rf lab/love/out/clips; mkdir -p lab/love/out/clips
n=1
for id in 78d00ac82537da2b55161b71da87d7c9640c2bbd 8b5247af6ea54d8953437dddf377d5abe1f877ce 520faa1b073daea9984f7612da755be260dc28b9 4aa269d0616a3e22df748ca5b257237426da3e52 45c76ea42be3159dabc80c511b8d1c608b64a22f 52e11cb0074077b3f1a945fb1cd662edaf6bc860 7d21aa99fafea01a877a72036c99141679afdb9c 51d7db0dfa1ef268b4d68d8635e5809019f9e66a; do
  curl -sfL --retry 3 -o $M/m$n.mp4 "https://cdn.sanity.io/files/gjyaqzhk/production/$id.mp4"
  ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 $M/m$n.mp4 > lab/love/out/clips/m$n.info.txt
  ffmpeg -nostdin -v error -i $M/m$n.mp4 -vf "fps=4,scale=-2:300,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='%{pts\:hms}':fontcolor=yellow:fontsize=20:x=4:y=4:box=1:boxcolor=black@0.6,tile=6x3" -q:v 5 lab/love/out/clips/m${n}_%02d.jpg
  n=$((n+1))
done
