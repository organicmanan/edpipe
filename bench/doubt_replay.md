# The doubt replay

The exam benchmark (`references/benchmark.md`) asks whether a video works. On standard material it cannot tell anything apart, because an AI test-taker scores 100% with no help at all. The doubt replay asks the cheaper and sharper question: **did the material answer the learner's real doubts before he would have had to ask them?**

The doubts are real. `bench/<sheet>/doubts.md` holds every content question the learner asked a chatbot while cramming that sheet from zero, in order.

## Arms
| Arm | Material | Written by |
|---|---|---|
| A, chatbot | one plain chatbot answer to "solve and explain Q2–Q7, I only know basic probability, exam tomorrow" | a fresh agent that sees only the sheet |
| B, previous release | the storyboard skeleton (every spoken line plus what is shown) under the previous release's rules | a fresh agent that sees only that release's SKILL.md and storyboard.md, the sheet and the brief |
| C, this release | the same, under this release's rules | the same, with this release's files |

Rules for the writers:
- They never see `doubts.md`, the doubt log, or each other's output.
- The B and C writers do their own critique round, as the skill says.
- Nothing is rendered. The script is what the viewer hears and sees, and that is what is tested.

## Grading
- **One fresh grader.** It gets `doubts.md` and the three arms, relabelled X, Y and Z in a shuffled order, and never learns which is which.
- **Each doubt in each arm gets 0, 1 or 2:**
  - **2:** answered before or at the moment the doubt would arise, in words a beginner follows.
  - **1:** answered, but only late, only implicitly, or in a way a beginner would still have to ask about.
  - **0:** not answered.
- The grader quotes the line that earns a 1 or 2.
- **Length is reported beside the score:** words, and minutes at 150 spoken words per minute (video) or 200 read words per minute (text).

## Pass
A release passes when C beats A on score and has fewer zeros, and C has no 0 on a doubt that B or A answered.

Every doubt C scores 0 or 1 on is a gap. It becomes a rule, a gate, or a critique question in the next release, never a note.

## Limits
- One sheet, one learner, one grader per run. That is a signal, not a proof.
- It tests the script, not the render. The human run on an unseen sheet (`references/benchmark.md`) stays the result that counts.
- **The gaming risk.** The rules were written knowing these doubts, so C can score well because the rules encode them, not because they generalise. Only a new sheet with a fresh doubt log answers that. After a tut11 run, the next run must use a sheet whose doubts the rules never saw.

## Results
| Release | Sheet | Arm | Score (of 62) | Zeros | Words | Minutes | Notes |
|---|---|---|---|---|---|---|---|
| 1.5.0 draft | tut11 | A chatbot | 43 | 4 (D04, D10, D27, D30) | 1,163 | 5.8 read | one answer, no follow-ups; the real chat this replaces took 1 hour and 48 turns |
| 1.5.0 draft | tut11 | B 1.3.1 rules | 48 | 1 (D10) | 2,625 | 17.5 spoken | |
| 1.5.0 draft | tut11 | C 1.5.0 draft rules | 58 | 0 | 2,800 | 18.7 spoken | half-answered (1): D01 SSS never named, D27 first/third moment, D29 key idea never stated, D31 identities never listed. All four became rules (storyboard "Cram" 3, 9, 10, 11). |
| 1.5.0 | tut11 | C2 1.5.0 final rules (a second, independent writer) | 56 | 1 (D27) | 2,871 | 19.1 spoken | half-answered: D05, D06, D23, D31. Run-to-run spread between two writers on near-identical rules is about 2 points and the misses move, so a 2-point difference is noise. Both runs: no maths errors. In these runs the writer critiqued its own script; the skill uses a fresh critic, whose question 6 asks for exactly these doubts. By the pass rule this run fails on D27 (0 here, answered by B); the draft run passes. D27 ("what if it asked the first or third moment?") is what cram rule 10's "say what the method cannot do" is for. |
