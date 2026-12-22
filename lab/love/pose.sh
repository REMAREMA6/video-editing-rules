#!/bin/bash
# Mode "pose": full-size reference frames, plus a scan of the clips for letter-like body shapes.
set -e
M=/tmp/media; mkdir -p $M; rm -rf lab/love/out/pose; mkdir -p lab/love/out/pose
curl -sfL --retry 3 -o $M/ref.mp4 "https://cdn.sanity.io/files/gjyaqzhk/production/09a20b7e93914d22b9500a24866b7b2ae9420329.mp4"
for t in 1.5 3.3 6.4 9.3 12.4 14.2 15.7 17.0 18.4 21.7; do
  ffmpeg -nostdin -v error -y -ss $t -i $M/ref.mp4 -frames:v 1 -q:v 2 lab/love/out/pose/ref_$t.jpg
done
n=1
for id in 78d00ac82537da2b55161b71da87d7c9640c2bbd 8b5247af6ea54d8953437dddf377d5abe1f877ce 520faa1b073daea9984f7612da755be260dc28b9 4aa269d0616a3e22df748ca5b257237426da3e52 45c76ea42be3159dabc80c511b8d1c608b64a22f 52e11cb0074077b3f1a945fb1cd662edaf6bc860 7d21aa99fafea01a877a72036c99141679afdb9c 51d7db0dfa1ef268b4d68d8635e5809019f9e66a; do
  curl -sfL --retry 3 -o $M/m$n.mp4 "https://cdn.sanity.io/files/gjyaqzhk/production/$id.mp4"; n=$((n+1))
done
pip install -q "mediapipe==0.10.14" opencv-python-headless numpy "protobuf<5"
python3 lab/love/pose.py $M lab/love/out/pose
