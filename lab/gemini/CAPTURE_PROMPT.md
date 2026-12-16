# Gemini capture prompt (v1)

Sent to Gemini web together with the YouTube link. The answer is treated as **inference**, not
measurement: our own tools check cut times, beats and flashes afterwards.

---

Watch and listen to this whole video: {URL}

It is a short football edit set to music. I want to understand exactly how it was edited, so I can
make another edit with the same editing rules. Describe what you actually see and hear. If you are
not sure about something, write "unsure" instead of guessing.

Part A. The whole video, in a few lines:
1. What the edit is about, and the feeling it is trying to create.
2. The song: name if you know it, tempo feel (slow / medium / fast), and where the drop or biggest
   moment of the music is (timestamp).
3. The structure: split the video into sections (for example intro, build, drop, outro) with start
   and end times, and say what each section does.

Part B. One row per shot, in order, as a table with these columns:
- start time (seconds, one decimal) and end time
- what is on screen (who, where, close-up or wide)
- the action (what happens, does the player have the ball)
- the emotion (calm, tension, hype, triumph, sadness, other)
- size of moment (small / medium / big)
- story role (hook, build, peak, release, ending)
- effects you can see (speed ramp up/down, slow motion, zoom, shake, flash, glow, blur, colour change,
  text, transition type)
- how it lines up with the music (cut on a beat, on the drop, on a vocal, or not on the music)

Part C. The editing rules you can infer:
1. How often the cuts happen in each section (roughly how many seconds per shot).
2. Which effects come back again and again, and on which moments.
3. Why the biggest moment is placed where it is.
4. Anything about the text: what it says, when it appears, the font style.
