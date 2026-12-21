# v6 = v5 picture + the real commentator call on the bicycle kick.
# "Ronaldo!" starts on beat 40, the beat of the bicycle-kick contact (picture hit 19.048 s + 0.1 s lead).
set -e
D=/workspaces/video-editing-rules/lab; cd $D/v4
CALL=$D/sfx/ronaldo_juve_bicycle_call.mp3
BEAT=19.148
ON=1.96  # Whisper word start of "Ronaldo!" in the clip
: <<'PY'
import sys,librosa,numpy as np
y,sr=librosa.load(sys.argv[1],sr=22050)
o=librosa.onset.onset_detect(y=y,sr=sr,units='time',backtrack=True)
c=[t for t in o if 1.4<=t<=2.8]
print(round(c[0] if c else 2.0,3))
PY
S=$(python3 -c "print(round($ON-1.2,3))")        # start the clip 1.2 s before the shout
AT=$(python3 -c "print(round($BEAT-1.2,3))")      # where that lands on the timeline
END=9.7; LEN=$(python3 -c "print(round($END-$S,3))"); E=$(python3 -c "print(round($AT+$LEN,3))")
echo "shout onset in clip $ON s; clip placed at $AT s; ends $E s"
ffmpeg -nostdin -v error -y -i v5_audio.wav -i $CALL -filter_complex \
"[0:a]volume='if(between(t,$AT,$E),0.3,1)':eval=frame[m];\
[1:a]aresample=48000,atrim=start=$S:end=$END,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=$(python3 -c "print(round($LEN-0.5,2))"):d=0.5,volume=2.2,adelay=$(python3 -c "print(int($AT*1000))"):all=1[c];\
[m][c]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" -map "[a]" -c:a pcm_s16le v6_audio.wav
ffmpeg -nostdin -v error -y -i v5_video.mp4 -i v6_audio.wav -c:v copy -c:a aac -b:a 192k -shortest v6_edit.mp4
ffmpeg -nostdin -v error -y -i v6_edit.mp4 -vf scale=1280:720 -c:v libx264 -preset veryfast -crf 23 -c:a copy v6_edit_720p.mp4
ls -l v6_edit.mp4 v6_edit_720p.mp4
