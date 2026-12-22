#!/bin/bash
# Runs on GitHub Actions. Mode = first line of lab/love/job.txt.
set -e
MODE=$(head -1 lab/love/job.txt | tr -d '[:space:]')
M=/tmp/media; mkdir -p $M lab/love/out
get() { curl -sfL --retry 3 -o "$M/$1" "https://cdn.sanity.io/files/gjyaqzhk/production/$2"; }
get ref.mp4 09a20b7e93914d22b9500a24866b7b2ae9420329.mp4
get draft3.mp4 7b2e4a19495fd1334fb95a986a0b324f6432bbed.mp4
if [ "$MODE" = "study" ]; then
  rm -rf lab/love/out/study; mkdir -p lab/love/out/study
  for v in ref draft3; do
    ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 $M/$v.mp4 > lab/love/out/study/$v.info.txt
    ffmpeg -nostdin -v error -i $M/$v.mp4 -vf "fps=10,scale=-2:356,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='%{pts\:hms}':fontcolor=yellow:fontsize=22:x=4:y=4:box=1:boxcolor=black@0.6,tile=6x2" -q:v 5 lab/love/out/study/${v}_%02d.jpg
  done
  ls lab/love/out/study
fi
