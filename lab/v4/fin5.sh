D=/workspaces/video-editing-rules/lab/v4; G=$D/../gemini; cd $D
python3 $G/measure_ref.py v5_edit.mp4 v5_measured.json 2>/dev/null | python3 -c "import json,sys;d=json.load(sys.stdin);print({k:d[k] for k in ['cut_count','cuts_within_150ms_of_beat','median_beat_minus_cut_ms']},'flashes',len(d['flashes']))"
python3 - <<'P'
import json
p=json.load(open('v5_plan.json')); song=json.load(open('/workspaces/video-editing-rules/lab/media/v4/song.json'))
b0=song['beats'][p['first_beat_index']]; beats=[x-b0+p['lead_s'] for x in song['beats']]
offs=[min(abs(h-b) for b in beats)*1000 for h in p['hits_on_timeline_s']]
print('hits',len(offs),'max offset from a beat ms',round(max(offs),1))
P
printf -- '---\nThis uploaded video is a new version of my football edit. Watch and listen to all of it.\nFor each key action moment (the strike, the ball hitting the net, jumps, screams, the bicycle kick contact), give the second it happens (one decimal) and say if a strong beat and a flash land on that moment.\n' > $G/cmp/Q5.md
printf -- '---\nCompare this new version with the YouTube edit https://www.youtube.com/watch?v=P1Gh6u0MUzo on one thing only: does the music now follow the action as well as in the YouTube edit? Give the 3 weakest moments left in my version, with timestamps.\n' > $G/cmp/Q6.md
cd $G && timeout 280 python3 gemini_upload_ask.py ../v4/v5_edit.mp4 cmp/Q5.md out/cmp_Q5 2>&1 | grep -v '^ ' | tail -1
sleep 10; timeout 170 python3 gemini_ask.py cmp/Q6.md out/cmp_Q6 2>&1 | grep -v '^ ' | tail -1
