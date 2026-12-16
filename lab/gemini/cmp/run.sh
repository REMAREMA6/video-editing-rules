G=/workspaces/video-editing-rules/lab/gemini; cd $G
python3 gemini_upload_ask.py ../v4/v4_edit.mp4 cmp/Q1.md out/cmp_Q1 > out/cmp.log 2>&1
for q in Q2 Q3 Q4; do sleep 15; python3 gemini_ask.py cmp/$q.md out/cmp_$q >> out/cmp.log 2>&1; done
echo ALLDONE >> out/cmp.log
