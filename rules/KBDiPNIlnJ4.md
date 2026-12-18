# Rules for reference video KBDiPNIlnJ4

The story of this video, written as the video editing rules. Written 2026-12-18 for issue #7.

**The video:** "Love Me 1.0 - WWE Version" edit, a vertical Short of about 22 seconds, set to the song "Love Me" by JMSN. It is the first test case for the workflow in `WORKFLOW.md`.

## The format

One row per story moment, in the order the story tells them. Each row has five parts:

1. **Picture**: what is on screen.
2. **Sound**: what is heard, and how it is placed against the picture.
3. **Edit combination**: the picture and the sound working together as one edit.
4. **Job in the story**: what the moment does for the story.
5. **Material needed**: the kind of footage the moment needs. This is a kind, never a name. The footage the reference happened to use is listed separately at the bottom and is not a definition.

Timings are not part of the rules. They are listed at the bottom only as things observed, so nobody copies them.

## The story in a few sentences

A mood tribute. It opens on a familiar icon, moves through action, calm, confidence and struggle, takes a sudden colour break, runs a quick low-to-roar build, and closes on two figures standing together. One glowing word, LOVE, runs through every moment and turns unrelated clips into one piece.

## The moments

### 1. Opening icon
- **Picture:** a famous figure in a big venue, arms raised, shown full and steady. The glowing word starts to appear around the figure within the first moments.
- **Sound:** the music starts at its loudest point of the opening phrase and begins to fade.
- **Edit combination:** a steady hold while the letters come in over the fading music. The title arrives on the fade.
- **Job in the story:** says what this edit is and sets the scale.
- **Material needed:** a recognisable star at a moment of crowd energy, wide enough to leave room for letters, steady enough to hold a few seconds.

### 2. First impact
- **Picture:** a strike or a leap toward an opponent. The letters sit right beside the point of contact. The picture freezes for about a quarter of a second on the contact.
- **Sound:** the cut comes slightly before a sound hit, and the hit arrives as the strike lands.
- **Edit combination:** cut, then sound hit, then freeze on the contact.
- **Job in the story:** the first jolt. It moves the edit from pose to action.
- **Material needed:** a clean strike or leap with a clear moment of contact.

### 3. The breath
- **Picture:** a calm, held shot of a figure looking up in a large venue. The letters frame the head and shoulders.
- **Sound:** the quietest, most faded part of the music. The cut comes before the next hit.
- **Edit combination:** a long calm shot over fading sound, so the viewer gets room to breathe. The letters frame the face.
- **Job in the story:** turns from outward action to inward feeling. It is the emotional centre.
- **Material needed:** a figure looking up or away, steady, with a large crowd and venue behind.

### 4. Star pose
- **Picture:** a figure raising a hand against a strong colour background. The letters stick to the raised arm and move with it.
- **Sound:** a hit as the shot settles.
- **Edit combination:** cut, then hit, with the text physically attached to the gesture.
- **Job in the story:** confidence and charm. The text becomes part of the gesture, which is the hook of the edit.
- **Material needed:** a clear gesture with a raised limb the text can follow, against a plain or strongly coloured background.

### 5. Struggle
- **Picture:** a low, grounded shot of physical struggle on the mat. The letters run across the foreground.
- **Sound:** a hit that lands almost on the cut. This is the tightest cut-to-hit moment in the video.
- **Edit combination:** cut and hit almost together.
- **Job in the story:** grit. It keeps the combat thread alive before the colour break.
- **Material needed:** a low, physical, close shot of struggle.

### 6. Colour break
- **Picture:** a sudden change to one strong colour, for example a red stage. A figure seen from behind with arms spread. The letters sit symmetrically on either side of the figure.
- **Sound:** no new hit. The sound is in the middle of a fade.
- **Edit combination:** a change of colour and a symmetrical frame over sound that is already fading.
- **Job in the story:** a change of world. It resets the eye before the final run.
- **Material needed:** a shot that looks very different from the others, with one dominant colour and a symmetrical figure.

### 7. Quick build
- **Picture:** several short shots one after another: a low point (a figure sitting down), then a roaring face frozen for about a third of a second, then a flash and a wide shot. The cuts speed up.
- **Sound:** a hit on the first of these shots, then a fade.
- **Edit combination:** the shortest shots of the video, a freeze on the face, and a build into the final.
- **Job in the story:** builds pressure so the ending feels like a release.
- **Material needed:** several emotional reaction shots (a low point, a roar) that still work when shown for a second or less.

### 8. Payoff
- **Picture:** two figures side by side, hands clasped, framed symmetrically. The letters are spread across the pair. The shot is held for about three seconds.
- **Sound:** the last hit lands together with the cut, then the music fades for the rest of the shot.
- **Edit combination:** cut and hit together, then a long hold over the fade.
- **Job in the story:** lands the story on togetherness and closure.
- **Material needed:** two figures standing still and framed symmetrically, steady enough for a three-second hold at the end.

## Rules that hold across the whole video

- One motif (the glowing word) runs through every moment, and its placement changes to fit each shot. It is never placed the same way twice.
- The music hits about every three seconds. Each moment is built to start near a hit.
- The cut usually comes slightly before the hit. The first moment and the last moment are the exceptions: there the cut and the hit land together.
- The longest shots are the opening, the breath, the star pose and the payoff. The shortest are in the quick build. Length follows the feeling: long for calm or iconic, short for energy.
- A constant watermark sits near the bottom centre and is part of the look.

## What the reference happened to use (not a definition)

For reference only. Another video can tell the same story with different footage.

- Moment 1: Randy Orton, arms raised on the stage.
- Moment 2: a wrestler leaping and striking in the ring.
- Moment 3: Roman Reigns looking up under WrestleMania lights.
- Moment 4: The Rock raising a hand against blue lightning.
- Moment 5: The Undertaker on the mat.
- Moment 6: Seth Rollins in a sparkly jacket on a red stage.
- Moment 7: John Cena sitting on the mat, Drew McIntyre roaring, a short flash, then a wide shot.
- Moment 8: Seth Rollins and Roman Reigns at SummerSlam.

## Observed timings (not to be copied)

Cuts were measured in the downloaded file at about 3.5, 6.6, 9.4, 12.8, 14.4, 15.9, 17.3, 17.7 and 18.9 seconds. Freezes were measured at about 4.15 s (0.27 s long) and 17.0 s (0.33 s long). Sound hits were measured at about 0, 4, 7, 10, 13, 16 and 19 seconds. The video runs at 60 frames a second.

## How this was checked

- Every moment was looked at in frames from the video itself, one frame per second plus the player.
- Cut times, freezes and sound levels were measured with ffmpeg.
- Gemini was asked twice. Its answers were used only where the frames and measurements agreed. It twice invented a shot with crutches that does not exist.
- **Not checked:** the words and the mixing of the music. Only the loudness over time was measured, not heard.
