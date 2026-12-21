#!/bin/bash
# usage: run_parts.sh project.xml slots.json out.mp4 size fps parts
set -e
X=$1; S=$2; O=$3; SIZE=${4:-720}; FPS=${5:-30}; N=${6:-4}
TOTAL=$(python3 -c "import xml.etree.ElementTree as E;print(float(E.parse('$X').getroot().get('totalTime'))/1000)")
rm -f ${O%.mp4}_part*.mp4 parts.txt
for i in $(seq 0 $((N-1))); do
  T0=$(python3 -c "print(round($TOTAL*$i/$N*$FPS)/$FPS)"); T1=$(python3 -c "print(round($TOTAL*($i+1)/$N*$FPS)/$FPS)")
  python3 am_render.py $X $S ${O%.mp4}_part$i.mp4 --size $SIZE --fps $FPS --t0 $T0 --t1 $T1 --noaudio > ${O%.mp4}_part$i.log 2>&1 &
done
wait
for i in $(seq 0 $((N-1))); do echo "file '$(realpath ${O%.mp4})_part$i.mp4'" >> parts.txt; done
cat $(for i in $(seq 0 $((N-1))); do echo ${O%.mp4}_part$i.mp4.resolved.jsonl; done) > $O.resolved.jsonl
read OFF TEMPO SONG < <(python3 -c "import json;a=json.load(open('$S'))['audio'];print(a['offset'],a['tempo'],a['file'])")
ffmpeg -v error -y -f concat -safe 0 -i parts.txt -ss $OFF -i $SONG -map 0:v -map 1:a -c:v copy \
  -af "atempo=$TEMPO,afade=t=out:st=$(python3 -c "print($TOTAL-0.6)"):d=0.6" -c:a aac -b:a 192k -shortest $O
echo DONE $O
