# v8: our edit combinations (issue #3)

Method (mental model, `video-editing-agent/payload/mental-model/`): P002 watch our clips first, P001 emotion and story before rhythm,
TC005/TC006 every effect has a purpose and sound weighs as much as picture, TC007 a combination is a named idiom with a job, TC037 find the moments first.
Nothing here is matched by timing. Gemini answers are inference; the 12 moments were checked on frames of our own clips.

## 1. Our clips (Gemini prompt 1, `lab/gemini/out/v8_P1.txt`)
12 key moments: 1 quote, 2 pre-match focus, 3 purple #7 shirt, 4 Champions League celebration, 5 close-up lock-in, 6 goal then crowd-facing swagger,
7 shirtless roar, 8 blue-kit goal run, 9 bicycle kick, 10 reactions (Zidane, Ronaldo hand on chest, Buffon), 11 jersey-off scream then fast celebration montage, 12 final roar.

## 2. Our story
**They doubt him, he answers on the pitch.** Quiet focus and matchday build tension. He states the claim ("maybe I am too good").
The pitch proves it: goal, bicycle kick, run, celebration, and the stunned faces. It escalates into release and swagger,
the beaten opponent winds it down, and it closes on the roar.

## 3. The reference's combinations, read by job (`lab/gemini/out/combo_C3.txt`)
10 distinct combinations in 15 slots: A open, B introduce, C build, D story, then the highlight block E F G H I played twice, then J close.
Each stacks picture and sound (letters and stacks are in `P2_ask.md`).

## 4. Matching by job and meaning (Gemini prompt 2, `lab/gemini/out/v8_P2.txt`, then my corrections)
| Slot | Job | Our moment | Why it does the same job in our story |
|---|---|---|---|
| A | set the mood | 5 close-up lock-in | quiet, intense, nothing has happened yet |
| B | introduce, build energy | 2 pre-match focus | puts him on the pitch, anticipation |
| C | build before the drop | 3 purple #7 shirt | matchday is about to start |
| D | tell the story, set the attitude | 1 interview quote | the claim; the rest of the edit answers it |
| E1 | highlight an action, mark the drop | 6 goal | first big impact |
| F1 | highlight an acrobatic action | 9 bicycle kick | the clearest acrobatic action we have |
| G1 | highlight a goal or key play | 8 blue-kit goal run | a second finish and a sprint away |
| H1 | highlight a celebration, swagger | 4 Champions League celebration | fist, leap, shout at the stands |
| I1 | triumph, then wind down | 10 Zidane and Ronaldo hand on chest | disbelief; the magnitude sinks in |
| E2 | highlight an action, mark the drop | 11 jersey-off scream | the release that marks the drop returning |
| F2 | highlight motion and rhythm | 11 fast celebration montage | fast cuts carry the energy |
| G2 | highlight a key play | 6 crowd-facing swagger after the goal | the payoff of the goal |
| H2 | highlight swagger | 7 shirtless roar | raw swagger toward the crowd |
| I2 | triumph, then wind down | 10 Buffon beaten | the opponent is the wind-down |
| J | close | 12 final roar | the closing punch |

All 12 moments are used; 6, 10 and 11 are split across two slots to fill 15.
**Corrections to Gemini's mapping:** its second E slot was a "replay of the kick", which our footage does not have, so it became the jersey-off scream.
The shirtless roar is swagger (H), not wind-down (I), so it moved to H2 and Buffon became I2.

## 5. What each slot needs (same combinations, our own clips)
Picture and sound stack per slot is the reference combination's stack (letters A to J in `P2_ask.md`), applied to our moment.
Where v7 already has an effect (grade, vignette, zoom blur, spin, flash, embers, fire, lens flare) it is reused as part of a stack.
Not built yet: tunnel/ring warp (G), smoke (H), iris reveal and closing text (J), neon outline (F), per-word highlighted subtitles (D), and real SFX for every slot.
Real sounds only, each transcribed before use.

## 6. Open
- Order of work for v8: slot recipes (picture), then slot sounds, then render and compare with the reference using the same C3 question.
