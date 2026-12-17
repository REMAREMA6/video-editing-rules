#!/bin/bash
# Raw reel of OUR clips: no effects, source order. Used to let Gemini watch our footage (mental model P002).
set -e
SRC=/workspaces/video-editing-rules/lab/media/v4
OUT=/tmp/reel; rm -rf $OUT; mkdir -p $OUT
i=0
cut() { # file start dur
  [ -f "$SRC/$1" ] || { echo "missing $1"; return 1; }
  i=$((i+1))
  ffmpeg -nostdin -y -loglevel error -ss "$2" -i "$SRC/$1" -t "$3" \
    -vf "scale=854:480:force_original_aspect_ratio=decrease,pad=854:480:-1:-1,fps=30,format=yuv420p" \
    -c:v libx264 -preset veryfast -crf 26 -c:a aac -ac 2 -ar 44100 "$OUT/p$(printf %02d $i).mp4"
}
cut src_AEKqqaRb1CI.mp4 0 17.1
cut src_F42fW1CfHxk.mp4 0 71
cut src_p5Uf4k44E3w.mp4 0 18.4
cut src_mbfxxhPYHAE.mp4 24.5 13
cut src_mbfxxhPYHAE.mp4 43.4 5.1
cut src_mbfxxhPYHAE.mp4 55.6 13.9
cut src_mbfxxhPYHAE.mp4 176.5 13
for f in $OUT/p*.mp4; do echo "file '$f'"; done > $OUT/list.txt
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i $OUT/list.txt -c copy /tmp/our_clips_reel.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 /tmp/our_clips_reel.mp4
