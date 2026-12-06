# The long-road check

**Why this exists.** The doubt replay (`doubt_replay.md`) tests cram, against the doubts the learner really asked. A long-road video has a different goal. Once the learner has watched it, they should be able to:
- **see it:** replay one core picture in their head
- **say it:** explain the idea to a five-year-old in that child's words
- **use it:** solve hard (JEE Advanced-level) questions on the idea without stress

This check measures what a script can show about those three before anything is rendered.

## Arms
The arms are the same as in the doubt replay:
- **A:** a chatbot answer to the same request ("I want to truly understand this").
- **B:** the previous release's storyboard script.
- **C:** this release's long-road script.

Each writer sees only its own rules and the request (`bench/<topic>/question.txt`).

## Scoring (one fresh blind grader; arms relabelled X, Y, Z)
Each item is scored 0, 1 or 2, with the line that earns it quoted:

1. **Problem first.** The idea opens on a problem the learner cannot yet solve, and the idea arrives as the way through it.
2. **Earned, not handed.** Every formula is derived, or forced by the problem, before it is used. List any formula that is handed over.
3. **No ornament.** List every symbol, formula or term that is introduced and never used.
4. **The core picture is the argument.** It is one picture, the conclusion can be read off it, and it is simple enough to replay with eyes closed.
5. **Kid line.** It is correct, says something a five-year-old would understand, and is mapped back to the maths.
6. **Edge cases.** These are the cases a curious learner asks about next (here: wind from behind, the best speed, when running stops helping), and each is answered.
7. **Hard questions after.** They exist, they are at JEE Advanced level, they need the idea itself and not recall, and their answers are right.
8. **Correctness.** Every claim and formula is right (−2 for each error, with no floor below 0).

## Teach-back (proxy for "see it" and "say it")
A weak model (Haiku) gets only one arm's material. It is asked to:
- describe the picture it would draw
- explain the idea to a five-year-old in at most 80 words

The grader marks each teach-back 0–2 for "correct and simple".

**Limit:** an AI test-taker can solve this physics with no material at all, so the teach-back measures what the script makes easy to repeat, not whether the learner understood. The learner's own review after watching (`learner/reviews/`) is the result that counts.

## Results
| Release | Topic | Arm | Rubric (of 14, items 1-7, minus errors) | Teach-back (of 2) | Words | Notes |
|---|---|---|---|---|---|---|
| 1.5.0 draft | rain | A chatbot | 6 (0,1,1,1,1,2,0) | 2 | 1,180 | opens on the model, hands over the windy-side rate, end questions have no answers |
| 1.5.0 draft | rain | B 1.3.1 rules | 10 (1,2,2,2,1,2,0) | 2 | 1,478 | no after-questions, no kid-register line |
| 1.5.0 draft | rain | C 1.5.0 draft rules | 11 (2,2,2,1,1,2,1) | 2 | ~1,600 | after-questions one-step (not JEE Advanced); kid line over-generalises to a case the video crossed out; the wind case read off a fraction, not the picture. All three became rules (storyboard "Long road" 3, 4, 7; critique question 7). |
| 1.5.0 | rain | C2 1.5.0 final rules | 13 (2,2,2,2,2,2,1) | 2 | 1,833 | graded against the draft run (11, teach-back 1 this time): the core picture now carries the wind cases and the kid line holds in every case. Still open: the after-questions are correct and include an unshown case, but are not JEE Advanced (they do not join the idea to another topic). |
