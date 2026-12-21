# Edit script: Ronaldo aura edit (v1)

Song: PASSO BEM SOLTO (Slowed). Footage: Ronaldo vs Chile (Bilibili). Length 20.7 s.
Times are approximate (about ±0.5 s). One beat is about 0.5 s.

## What I meant the edit to say

"Calm, cold presence, then he explodes into the game."
Part 1 is the calm before (slow close-ups and walking). Part 2 is the drop, where action and his face
alternate fast. The end comes back to the stare it started with.

## Part 1: the build (0–8 s, 2 beats per shot, slowed to 0.85x)

| Time | Shot | What is on screen | Why I put it here |
|---|---|---|---|
| 0–1 | 95 | Ronaldo's stare, close-up. Title "CRISTIANO RONALDO" | Hook: his face first |
| 1–2 | 14 | Lineup: the referee in front, Ronaldo behind him | Meant as "walking out". Mistake: the referee takes over the frame |
| 2–3 | 11 | Ronaldo close-up | More presence |
| 3–4 | 90 | Sunlit side profile | Good-looking shot, calm |
| 4–5 | 81 | Back of his number 7 shirt | Shows who he is without the face |
| 5–6 | 63 | Close-up | Picked by type only |
| 6–7 | 12 | Lineup | Picked by type only |
| 7–8 | 89 | Walking, zooms in fast into the drop | The "rush" into the drop |

## Part 2: the drop (8–20.5 s, mostly 1 beat per shot)

Pattern: wide action, close-up, wide action, close-up... Wide shots go fast then slow (velocity).
White flash on strong beats.

| Time | Shot | What is on screen |
|---|---|---|
| 8.2 | 31 | Wide action (DROP + flash) |
| 8.7 | 85 | Close-up |
| 9.2 | 68 | Wide action |
| 9.7 | 87 | Close-up |
| 10.2 | 71 | Wide action |
| 10.7 | 76 | Hands on head (frustration) |
| 11.2 | 24 | Wide action |
| 11.8 | 84 | Close-up |
| 12.3 | 72 | Wide action (2 beats) |
| 13.3 | 29 | Close-up |
| 13.8 | 66 | Wide action |
| 14.3 | 91 | Sunlit profile (2 beats) |
| 15.3 | 70 | Wide action |
| 15.8 | 86 | Close-up |
| 16.4 | 69 | Wide action (2 beats) |
| 17.4 | 82 | Back of shirt |
| 17.9 | 78 | Wide action |
| 18.4 | 96 | Walking with the captain's armband (2 beats) |
| 19.4 | 95 | The stare again, "CR7" |

## Honest review: why the storyline feels off

1. **I picked shots by type, not by meaning.** "Wide action" only means the camera is far away.
   I do not know what happens in those shots: a dribble, a pass, a tackle, or whether Ronaldo even
   has the ball. So the drop has no moments that build up to a big one.
2. **The order is a pattern, not a story.** Wide, face, wide, face is a rhythm. Nothing in part 2
   gets bigger or leads anywhere.
3. **Wrong feelings in the wrong places.** Shot 76 (hands on head, frustration) sits in the middle
   of the hype drop, where it reads as random.
4. **There is no payoff.** The footage has no goal, and the edit has nothing in its place
   (a skill move, a celebration, a big reaction), so the end has nothing to land on.
5. **Shot 14 was labelled wrong.** I called it "walking out", but the referee fills the frame.

The root cause: I can see frames, but I did not know what happens in each shot, and I could not
hear the commentary. The repo's own model (`specification/SEMANTIC-EVENT-GRAPH.md`) keeps
"what happens" (entity, action, event) and "what it means" (narrative role) as separate layers.
This edit only used the signal layer (beats, cuts, framing), plus a rough shot type.
