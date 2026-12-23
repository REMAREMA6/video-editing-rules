#!/bin/bash
# Mode "build": downloads the 9 source clips from Sanity, builds love_football_v10.mp4.
set -e
M=/tmp/media; mkdir -p $M lab/love/out
get() { curl -sfL --retry 3 -o "$M/$1" "https://cdn.sanity.io/files/gjyaqzhk/production/$2.mp4"; }
get ref.mp4 09a20b7e93914d22b9500a24866b7b2ae9420329
get s1.mp4 9df7e20507e451f37df481e1448c5f2be132bc75
get s2.mp4 d9321b5ad22702577f96a52ce9bd5877169678ae
get s3.mp4 722987f43be7a69978694d5ef86b4ab93504e26b
get s4.mp4 2b8c7f4b99b7e2f41f592d3e60d10fa554698ea9
get s5.mp4 55a225bd085060d2aa99dda1e95f97e47ee415a7
get s7.mp4 460bdbf4d75679ad0381e78e925784d63b98ca38
get s8.mp4 3b00c228c9fa73fd8c3db9910517d7b7a9b16f52
get s9.mp4 a3574d2418a66e62de3f30cbf7404e2b854dc874
ffmpeg -nostdin -v error -y -i $M/ref.mp4 -vn -ac 2 -ar 44100 $M/song22.wav
pip install -q numpy pillow
python3 lab/love/v10/build.py $M lab/love/out/love_football_v10.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 lab/love/out/love_football_v10.mp4
