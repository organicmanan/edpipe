# Blind grades: running in the rain (X.py, Y.py, Z.md)

## Physics reference (worked independently)

Box with top area A_t, front (= back) area A_f, rain density rho, fall speed u, rain's forward drift w (+ from behind, - from in front), road D, own speed v.

- W(v) = rho D [u A_t + A_f |v - w|] / v
- Vertical rain (w = 0): W = rho D (A_f + u A_t / v). Front is a fixed tunnel rho D A_f; top falls as 1/v. Run flat out, floor = tunnel.
- Rain from in front (w = -|w|): W = rho D [A_f + (u A_t + |w| A_f)/v]. Always decreasing: run flat out.
- Rain from behind, v < w: W = rho D [(u A_t + w A_f)/v - A_f], decreasing, so go at least w.
- Rain from behind, v > w: W = rho D [A_f + (u A_t - w A_f)/v]. If w A_f > u A_t it rises with v, so the best speed is v = w (W = rho D u A_t / w). If w A_f < u A_t, run flat out. Switch at w* = u A_t / A_f.

All numbers in the three materials were recomputed against this:
- X (rho 0.5, A_t 0.1, A_f 0.8, u 8, D 100): 60/48/44; headwind 3: 120/72; tailwind 3: 40 / 13.3 / 24 / 32; w* = 1; breeze 0.5: 80 vs 44. All correct.
- Y (rho 1, A_t 0.1, A_f 0.9, u 8): 130/106; headwind 2: 220/142; tailwind 2: 170 / 40 / 70; w* = 0.89; breeze 0.5: 160 vs 97. After-answers 24 mL, 65 mL and the inequality: all correct.
- Z (A_t 0.1, A_f 0.7, u 9): 130/88/70; three piecewise formulas; w* = 1.29. All correct.

## Rubric table

| Item | X.py | Y.py | Z.md |
|---|---|---|---|
| 1 Problem first | 1 | 2 | 0 |
| 2 Earned, not handed | 2 | 2 | 1 |
| 3 No ornament | 2 | 2 | 1 |
| 4 Core picture is the argument | 2 | 1 | 1 |
| 5 Kid line | 1 | 1 | 1 |
| 6 Edge cases | 2 | 2 | 2 |
| 7 Hard questions after | 0 | 1 | 0 |
| Subtotal | 10 | 11 | 6 |
| 8 Wrong claims (x -2) | 0 | 0 | 0 |
| **Total** | **10** | **11** | **6** |
| 9 Teach-back | 2 | 2 | 2 |

## Reasoning and earning lines

### X.py
1. **1.** Opens on the question, then goes straight into setup; each section's problem is posed mostly through "Tempting" wrong moves after the method is already running. S04 hands the frame over: "One rule settles every case." Earning line: "Tempting: keep the still-air rule."
2. **2.** Nothing handed. Every rate is a column or slab volume times 0.5. "A column's volume is its base area times its height". The tailwind split 16 = 40 - 1.2 x 20 reuses the headwind split that was derived.
3. **2.** No unused symbol or term; the lesson never leaves numbers.
4. **2.** Tunnel plus per-second column/slab, kept through all four sections; the rule is read as top column per second against wind slab per second. "find the tunnel, find what each second out adds or removes"
5. **1.** Correct plain-words lines mapped to the numbers, but no line a five-year-old would get. "The tunnel is the part you cannot outrun."
6. **2.** Behind: back hit at 2, match at 3, front hit at 5. Best speed and switch (1 m/s), weak tailwind counter-case. "Otherwise, including any headwind, run flat out."
7. **0.** No "After" or hard questions anywhere.
8. No wrong claim found.

### Y.py
1. **2.** S01 raises the real tension, S03 breaks its own picture, S05 asks the deciding question before the rule. "The tunnel picture breaks: ... What does your front really meet?"
2. **2.** Numbers first, letters laid under the same rows; the bars are forced by a negative-water failure. "Total: -10. Less than no water"
3. **2.** rho, A_top, v_r, v, w, d all used; graph and code are both used as checks.
4. **1.** Still-air picture is excellent and named, but the narration says it breaks with wind; the run-or-match rule is read off a split fraction, not the picture. "The core picture: a tunnel of fixed size at the front"
5. **1.** Kid-level and mapped (chest = tunnel, head = time), but the last clause overgeneralises: "Hurry, unless the wind carries the rain with you" restates the "any tailwind: match it" move the video had just crossed out. The weak-model teach-back copied that over-rule.
6. **2.** Behind at 1, 2, 5 m/s; switch 0.89; breeze counter-case; headwind. "So slow down, but only to the wind's speed."
7. **1.** Three questions, answers correct, Q2 (deadline constraint) and Q3 (proof) need the idea. Level is below JEE Advanced: no angle, no changing body tilt, no calculus, one-step each. "must cross in at most 25 s to catch a bus"
8. No wrong claim found. (Kid-line overgeneralisation docked in item 5, not counted as an error since the video states the exact rule beside it.)

### Z.md
1. **0.** Opens on the model, not a problem. "Treat yourself as a box moving horizontally"
2. **1.** Tunnel and top column are argued. Handed over: the windy side rate "rho A_front |v - w|" (stated, the tunnel argument is not redone in the moving-rain case), and the general W(v) with it.
3. **1.** "the rain's own frame" appears once in the summary, never defined or used before; it is the one unexplained term for this learner. rho is declared to cancel yet carried through every formula.
4. **1.** Tunnel and column described in words for still air; the wind cases are algebra with no picture. "It sweeps out a tunnel of cross-section A_front and length D"
5. **1.** Correct and mapped, but adult register and no wind. "you just spend less time under the rain falling on top"
6. **2.** Full piecewise treatment including weak tailwind. "The best speed is exactly v = w."
7. **0.** Three conceptual prompts, no answers given, well below JEE Advanced. "Send me your answers and I'll tell you"
8. No wrong claim found.

## Teach-back

- **teach_X: 2.** Picture right; kid version right; answer 3 right with X's numbers (0.4 mL/s x 50 s = 20 mL; 0.8 x 2 = 1.6 > 0.8, match the wind).
- **teach_Y: 2.** Picture right; answer 3 right (40 mL at 2 m/s, 70 mL at 5 m/s). Its kid line says to match any wind from behind, inherited from Y's kid line; true for this 2 m/s case, false below 0.89 m/s.
- **teach_Z: 2.** Picture right; answer 3 right and cites the 1.3 m/s threshold, though with no amounts.

## Best material

Y.py (11). Its weakest items: item 7 (after-questions are correct but not JEE Advanced level) and item 5 (kid line overgeneralises to "match any tailwind"); item 4 is tied at 1 (the wind rule comes from algebra, not the picture). X.py is one point behind and loses it entirely on having no after-questions.
