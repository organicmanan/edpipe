# Tutorial 11: the learner's real doubts, for the doubt replay

These come from one real 1-hour cram on this sheet with a chatbot. The learner started with basic probability and high-school maths only. Source: `docs/v4-design/doubt_logs/tut11_gemini.md`. The doubts are listed in the order he asked them, reworded only enough to stand alone.

Left out: navigation turns ("next question", "do 4"), questions about the sheet itself, and pure frustration. Those are covered by the clarity doubts below.

Each line gives the id, where the doubt came up, the doubt, and in brackets the kind of hole it shows.

- D01 Q2: What does "strict-sense / wide-sense stationary" mean? (term)
- D02 Q2: What is X(t), actually? What kind of object is it? (term)
- D03 Q4(i): What is autocorrelation? (term)
- D04 Q4(i): The mean calculation skipped steps; show every step. (skipped step)
- D05 Q4(i): When integrating for the mean, don't we divide by lambda? Which variable are we integrating over? (variable roles)
- D06 Q4(i): If Y disappears from the mean, does that mean the process is stationary? (decision)
- D07 Q4(i): Is the test "mean has t, so not WSS, stop; mean constant, so check autocorrelation; autocorrelation depends only on t1-t2, so WSS"? (decision)
- D08 Q3: What are E[A] and E[B] here, and how are they computed from the given values? (computation)
- D09 Q3: Why compute mean squares (E[A^2], E[B^2])? Is that always needed? What is the cross term? (order: computed before needed)
- D10 Q3: Why calculate things before we need them? (order)
- D11 Q4(i): Integrating over the uniform interval (0, 2 pi) gives what exactly? (meaning)
- D12 Q4(i): Is that integral the mean? (meaning)
- D13 Q4(i): If we want the mean of X(t), why do we integrate with respect to Y? (variable roles)
- D14 any: After calculating the mean, what is the exact decision procedure? (decision)
- D15 Q4(i): Does the autocorrelation come out as (1/2) cos(lambda(t1-t2))? (self-check)
- D16 any: After finding the autocorrelation, what do I do with it? (decision)
- D17 any: If the autocorrelation has both a (t1-t2) term and a (t1+t2) term, what then? (edge case)
- D18 Q4: What is WSS, in plain words? (term; asked again late)
- D19 Q5: To prove jointly WSS, do Rxy, Rxx and Ryy each have to depend only on t1-t2? (decision)
- D20 Q5: E[A] = (1/2)(-4+4) = 0 and E[B] = 0, right? (self-check)
- D21 Q5: Because the means have no t we can proceed. Is that the purpose of finding the means? (purpose)
- D22 Q5: Is E[AB] = E[A]E[B] always true? (shortcut condition)
- D23 Q5: If A and B are unrelated, is E[AB] = 0? (shortcut condition)
- D24 Q5: Rxx WSS and Ryy WSS don't make them jointly WSS; jointly WSS also needs Rxy to depend only on t1-t2. Right? (decision)
- D25 Q6: We computed the autocorrelation of X(t), but we want it for Y(t), don't we? (which object)
- D26 Q7: What is tau? (term)
- D27 Q7: What if it asked for the first or third moment instead? (edge case / variant)
- D28 Q7: How are the cross terms of E[(X1+X2+X3)^2] calculated? (skipped step)
- D29 Q7: Why couldn't I solve this by myself? What was the key idea? (key idea)
- D30 any: Why do some questions take E[A], E[B] while others leave a letter outside the expectation? Answer: only random variables go inside E. (random vs constant)
- D31 any: Which trig identities does this sheet need? (toolkit)
