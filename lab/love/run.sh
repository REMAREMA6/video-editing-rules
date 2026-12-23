#!/bin/bash
# Runs on GitHub Actions. Mode = first line of lab/love/job.txt: study, stills or render.
# For stills, line 2 holds the output times in seconds, separated by spaces.
set -e
MODE=$(head -1 lab/love/job.txt | tr -d '[:space:]')
if [ "$MODE" = "clips" ]; then bash lab/love/clips.sh; exit 0; fi
if [ "$MODE" = "pose" ]; then bash lab/love/pose.sh; exit 0; fi
if [ "$MODE" = "build" ]; then bash lab/love/build.sh; exit 0; fi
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
fi
if [ "$MODE" = "stills" ] || [ "$MODE" = "render" ]; then
  pip install -q rembg onnxruntime
  mkdir -p /tmp/f && npm i --silent --prefix /tmp/f @fontsource/permanent-marker
  python3 -c "from fontTools.ttLib import TTFont; f=TTFont('/tmp/f/node_modules/@fontsource/permanent-marker/files/permanent-marker-latin-400-normal.woff'); f.flavor=None; f.save('$M/pm.ttf')"
  ffmpeg -nostdin -v error -y -i $M/ref.mp4 -vn -ac 2 -ar 44100 $M/song22.wav
  n=1
  for id in 78d00ac82537da2b55161b71da87d7c9640c2bbd 8b5247af6ea54d8953437dddf377d5abe1f877ce 520faa1b073daea9984f7612da755be260dc28b9 4aa269d0616a3e22df748ca5b257237426da3e52 45c76ea42be3159dabc80c511b8d1c608b64a22f 52e11cb0074077b3f1a945fb1cd662edaf6bc860 7d21aa99fafea01a877a72036c99141679afdb9c 51d7db0dfa1ef268b4d68d8635e5809019f9e66a; do
    get m$n.mp4 $id.mp4; n=$((n+1))
  done
  cp edit/love_draft2.py edit/love_draft3_make.py edit/love_v10_make.py $M/
  cp edit/love_v10_layout.py $M/
  (cd $M && python3 love_v10_make.py && python3 love_v10_layout.py)
  if [ "$MODE" = "stills" ]; then
    TIMES=$(sed -n 2p lab/love/job.txt)
    rm -rf lab/love/out/stills; mkdir -p lab/love/out/stills
    (cd $M && python3 love_v10.py $M $GITHUB_WORKSPACE/lab/love/out/stills $M/pm.ttf $TIMES)
  else
    (cd $M && python3 love_v10.py $M $M/love_football_v10.mp4 $M/pm.ttf)
    cp $M/love_football_v10.mp4 lab/love/out/
  fi
fi
