# Blind grades: P.py vs Q.py (running in the rain)

## Physics worked independently

Box, top area A_t, front area A_f, rain density rho, fall speed u, wind component w along the path (+ from behind), your speed v, distance D.

- Top: rate rho A_t u (unchanged by your motion or wind), time D/v -> rho A_t u D / v.
- Front/back: relative horizontal speed |v - w| -> rho A_f |v - w| D / v.
- W(v) = rho D [A_t u + A_f |v - w|] / v.
- No wind: W = rho D A_f + rho D A_t u / v. Front is a fixed swept tube; only the top shrinks. Faster always helps, floor rho D A_f.
- Headwind (w < 0): W = rho D [A_f + (A_t u + A_f |w|)/v]; strictly decreasing, run flat out.
- Tailwind, v < w: W = rho D [(A_t u + A_f w)/v - A_f], decreasing in v -> never go slower than the wind.
- Tailwind, v > w: W = rho D [A_f + (A_t u - A_f w)/v]. If A_f w > A_t u, increasing in v -> best v = w, W = rho D A_t u / w. If A_f w < A_t u, decreasing -> run flat out. Switch at w/u = A_t/A_f = depth/height.

Numbers check: P (0.15, 0.9, u 6, D 100): 135/105, headwind 225/135, tailwind 45/75/180, weak 180/97.5, switch w = 1. All correct.
Q (0.1, 0.9, u 8): 130/106, headwind 220/142, tailwind 40/70/170, weak 160/97, switch 0.89. All correct.

## Table

| # | Item | P | Earning line (P) | Q | Earning line (Q) |
|---|------|---|------------------|---|------------------|
| 1 | Problem first | 2 | "Running catches more each second, but is out for less time." | 2 | "So running soaks your front more?" |
| 2 | Earned, not handed | 2 | "exactly the drops within 6 metres above you arrive" | 2 | "Split the fraction. Front area alone, which ignores your speed" |
| 3 | No ornament | 2 | none unused | 2 | none unused |
| 4 | Core picture is the argument | 2 | "On the picture, that is your box's diagonal." | 1 | "The tunnel picture breaks: the drops drift forward" |
| 5 | Kid line | 2 | "Move with the drift, and you bump into none." | 1 | "your chest pays for the path, your head pays for the time" |
| 6 | Edge cases | 2 | "Leaning less, or from in front: run flat out." | 2 | "Tailwind stronger than about 0.89: move at the wind's speed." |
| 7 | Hard questions after | 1 | "for which angles is running flat out not best?" | 1 | "must cross in at most 25 s to catch a bus" |
| 8 | Wrong claims (-2 each) | 0 | none found | 0 | none found |
|   | **Total (1-7 minus errors)** | **13** | | **11** | |
| 9 | Teach-back | 2 | answer 3 right, with the reason (2/6 > 1/6) | 1 | answer 3 right; kid answer over-generalises |

## Reasoning

**1. Problem first.** P: S01 only says "We cannot say yet" before simplifying, but S02 ("rain falls ... along your front, never through it. So why does your front get wet?"), S03 (more per second vs less time) and S05 ("is matching the wind always best?") each open on a block that the idea then removes. Q: the walk/run question, then the per-second trap, then "What does your front really meet?" when wind arrives. Both 2.

**2. Earned.** P: rho A u from the 6 m column; relative arrow from "the whole world slides backwards"; tube from the two equal 90s plus the explicit replenishment argument ("new ones fall in just as fast"); v - w from the three counted cases; the switch from cost-per-second vs saving-per-second; depth/height from the width cancelling. Nothing handed. Q: tunnel from frozen drops, top column, relative speed, W assembled from counted rows, rule from splitting the fraction. One soft step: "falling adds nothing at the front" skips why drops leaving the tunnel are replaced (P says it); the rate x time check covers it. Nothing handed. Both 2.

**3. Ornament.** P: U_FAST = 12 m/s is used once to justify the u factor; rho, A, u, v, w, D, tube, lean, diagonal all reused. Q: rho, v_r, d, v, w, bars, bracket, graph all reused. Both 2. (P carries four analogies - bucket, car, marbles, seesaw - not symbols, not penalised, but more than needed.)

**4. Core picture.** P: one picture - box with the rain-as-you-see-it arrow split into down (top) and sideways (front). No wind, headwind (v + 2), tailwind (v - 2, zero, flipped to the back) are all the sideways arrow changing, and the best-speed rule lands on the same box as rain lean vs box diagonal. The tube is a second image, but it is the time-integral of the same sideways arrow and is tied back in S05. Replayable eyes closed. 2. Q: declared core picture is tunnel + dripping roof, and the narration itself says it breaks with wind; the wind cases move to an inset relative-motion view, then to a formula, then a graph, and the rule is read off an algebraic bracket, not a picture. 1.

**5. Kid line.** P (narration only): "your head catches those that fall while you're out, your front the ones you bump into", then with wind "The wind makes them drift. Move with the drift, and you bump into none." Tested per case: no wind (bump = tube), headwind (marbles drift at you, you bump more), tailwind match (none), faster than the wind (you bump again), weak breeze (the seesaw line decides: head heavier, run). Nothing it says is false in any case shown; the only gap is that the back-hit case is "marbles bump you", not said in the kid line. Mapped to head = rate x time, front = tube / |v - w|, seesaw = head cost vs wind saving. 2. Q: "chest pays for the path" is true only with no wind (front is 0, 54, 126, 180 in the wind cases), and "hurry, unless the wind carries the rain with you" is contradicted by the video's own 0.5 m/s breeze case (run wins, 97 vs 160). Simple and mapped, but not correct in every case. 1.

**6. Edge cases.** Both: rain from behind (match, faster, slower-than-wind hits the back), best speed, the switch (P w = 1 m/s / lean vs diagonal; Q 0.89 m/s), the 90 floor, headwind. All correct. Both 2.

**7. Hard questions.** P: (1) speed capped at 1.5 below the wind -> 90 g, 60 head + 30 back - a case never shown, correct; (2) lean angle theta: theta > 9.46 deg, v = 6 tan theta, 15/tan theta, 25.98 g at 30 deg - correct; (3) cyclist W = 360 + 2160/v, 792, 576, v > 15.4 - correct. Q: (1) child box 24 mL - correct; (2) 25 s deadline -> 4 m/s, 65 mL - correct, unseen constraint case; (3) show the criterion - correct. All answers right in both, but none is truly JEE Advanced: they are one-formula substitutions with a constraint, none joins the idea to another topic (no tilted body, no non-box shape, no calculus on a varying speed, no 2-D wind). P's are a notch harder (general theta). Both 1.

**8. Correctness.** No wrong claim or formula found in either script; every narrated and on-screen number recomputed, including the SHOW (WRONG) and SHOW (CHECK) lines of both. Notes, not errors: P reuses the letter u for both "speed through the window" and the fall speed; P's closing "still pay the tube's 90 grams" is its accounting (tube + net per second), total never below 90 holds. Q flips the sign order between S03 (w - v) and S04 (v - w) but states which side each sign hits. Q's kid line is penalised under item 5, not again here.

**9. Teach-back.** Both kid answers describe the no-wind case only when they say the front gets the same at any speed; that is scored the same for both. The split rests on what differs. teach_P: the picture carries the wind (sideways arrow, zero when matching the drift); answer 3 correct (walk at 2, 45 g vs 75 and 180) with the right threshold reason (2/6 > 1/6). 2. teach_Q: answer 3 correct (2 m/s, 40 mL vs 70), but the picture is the no-wind tunnel only, the kid answer adds a rule that is false for a light breeze (walk at the wind's speed whenever it is behind you), and answer 3 gives no reason why matching beats running. 1.

## Result

- P: 13/14, teach-back 2.
- Q: 11/14, teach-back 1.
- Better script: P. Its weakest item: 7, hard questions - correct but below JEE Advanced level.
