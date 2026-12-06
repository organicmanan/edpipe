# The storyboard (every question, before any Manim)

A video fails on paper first: wrong pacing, an analogy nobody asked for, a screen wiped six
times. All of that is visible in a table of beats and costs nothing to fix there. So for every
question you write a storyboard, a fresh sub-agent critiques it, you fix it, and only then do
you write the lesson code. No storyboard, no code.

A **beat** is one change the viewer has to take in: one thing appears, moves, or changes colour,
with one spoken line. If you need "and" to describe what changes, it is two beats.

## What you write per question

Save as `<lesson>_storyboard.md`, one block per question, in sheet order.

```
## Q<n>
Question (word for word from the sheet): ...
Answer (from <lesson>_solution.py): ...
New concepts: <each idea this question needs that no earlier question in this video taught;
               "none" for a lookup>   each marked light / medium / hard
Time budget: <seconds, from the rule below>      Storyboard total: <sum of the seconds column>
Picture: <the one drawing of the actual problem that stays on the board, and its zones
          (where the question, the picture and the working live)>
Colours: <one colour per quantity, e.g. red = red balls and every count of them>
Wrong move: <the tempting wrong move a learner makes here, and what on the picture shows it fails>
Check: <where on the picture the answer is confirmed>

| beat | on screen | what changes | comes from | spoken line | eye goes to | seconds |
```

Columns:

- **on screen**: everything visible when the beat has settled. This is what the reviewer's frame
  will show, so write it so a frame can be checked against it.
- **what changes**: the one thing that is different from the beat before, and how (appears,
  moves from A to B, is boxed, dims). "Nothing" is not a beat, except a hold. "Wipe" needs a reason.
- **comes from**: for every new number or symbol, the thing on the board it is born from ("the 3
  red balls", "the 3/5 above it"). "Typed" is a FAIL for a number; the question text is exempt.
- **spoken line**: the exact narration, as it will be sent to the TTS. Every number in it comes
  from the solution script.
- **eye goes to**: the single place the viewer should be looking. If you cannot name one place,
  the beat has two foci: split it.
- **seconds**: at least (words in the spoken line ÷ 2.5) plus the animation time.

### Time budget

Time follows difficulty, not fairness. Work it out, do not feel it:

| Part | Seconds |
|---|---|
| Question on screen and read out, answer stated at the end | 20 |
| Each routine step (an idea the viewer already has, or one taught earlier in this video) | 10 |
| Each new concept: light / medium / hard | 30 / 60 / 120 or more |

A question with no new concept is a lookup and stays under 30 s in total. The storyboard total
must be within 15% of the budget. If it is over, the question has a new concept you did not
declare (declare it, raise the budget) or a beat that repeats something already taught (cut it).
A hold (1–3 s of silence right after a hard result) counts as its own row.
This rule is for planning. The build enforces a wider window per section, from `NEW = [...]`:
at least 30·n and at most 45 + 75·n seconds for n new concepts (`budget()` in
`scripts/edpipe_kit.py`). The storyboard total must also fall inside that window.

### The hard step

The step a learner gets stuck on (usually a `hard` concept) gets this shape, in this order:

1. **The reduced case first.** The smallest version that still has the idea (two balls, not five;
   one loop, not three), so the idea is seen before the bookkeeping.
2. **Then the real case in 5 or more one-change beats.** One number, one arrow, one box per beat.
3. **The tempting wrong move, named and shown failing on the picture.** Say the move a learner
   would make ("tempting: 3 out of 5 again"), write it, and show on the picture why it is wrong
   (the bag has 4 balls now). Then cross it out (`wrong`). Once per new idea, not more.
4. **The result read in plain words**, pointing at the line it reads.
5. **The check on the picture.** Put the answer back on the picture and see it agree (6 green
   boxes of 20 is 3/10). Then tick it (`check`).
6. **A hold.** 1–3 s of silence (`hold`) on the settled result before anything else happens.

The build gates the last three: a section with `NEW` must call `wrong`, `check` and `hold`.

## The rules the storyboard is held to

1. **Question first.** Beat 1 shows the question, in the sheet's words. No teaser, no hook, no
   title card before it.
2. **Draw the actual problem.** The picture is the thing in the question (this matrix, this
   circuit, this curve), with the question's own numbers. No analogy unless the sheet uses one.
3. **The picture turns into the working.** Each step is a change to what is already on the
   board. The board keeps the working. A wipe is allowed only when the board is full or a new
   part of the question starts, and the storyboard says which.
4. **Numbers first, then symbols, in place.** Do it with this question's numbers, then name it,
   then (only if the sheet needs it) turn each number into its symbol where it stands. No second,
   separate symbolic derivation.
5. **One colour per quantity.** A quantity keeps one colour from its first appearance to the
   answer, in the picture, in the working and in the labels. Colour never marks "look here" or
   "just changed": that is a box, a dim or a position.
6. **Labels on the thing, at the moment of use.** A label sits on or beside what it names and
   appears in the beat that first uses it. On-screen prose is 8 words or fewer per label. The
   explaining is done by the voice.
7. **Motion only where change is the idea.** Something moves because the maths moves (a state
   hops, a term carries over). Nothing moves for decoration.
8. **One focus at a time.** One change per beat, one place to look.
9. **Time follows difficulty.** See the budget rule. Flat time per question is a defect.
10. **Every step has a reason, said aloud.** No step arrives with "then we get".
11. **Every number comes from the solution script, and on screen from the picture** (the "comes
    from" column).
12. **The question stays on screen**, dimmed while working, until the answer is boxed.
13. **Fixed zones, still camera.** The question, the picture and the working each have a place and
    keep it. Move the picture, not the camera.
14. **The hard step has its shape** (see "The hard step"): reduced case, one-change beats, the
    wrong move failing on the picture, the result in words, the check on the picture, a hold.
15. **Equation and picture change in the same beat.** A ball leaves and the fraction changes in
    the same row.

## A filled example

```
## Q3
Question: A Markov chain on states 1 to 5 has transition matrix
          P = [[0.5,0.5,0,0,0],[0.3,0.7,0,0,0],[0,0.4,0,0.6,0],[0,0,0.5,0,0.5],[0,0,0,0,1]].
          Find the communicating classes. Which states are recurrent and which are transient?
Answer: {1,2} recurrent, {3,4} transient, {5} recurrent (absorbing).
New concepts: "communicate" = each state can reach the other (medium);
              no exit from a class -> recurrent, an exit -> transient (medium)
Time budget: 20 + 10 (matrix to arrows, routine) + 60 + 60 = 150 s     Storyboard total: 163 s
Picture: the five states as circles with one arrow per non-zero entry of P. Zones: question on top
         (one line, dimmed), diagram centre, matrix parked small bottom-left, board line at the bottom.
Colours: teal = class {1,2}, orange = class {3,4}, violet = {5}. An arrow keeps its class's colour.
Wrong move: "3 reaches 2, so 3 and 2 communicate" - fails: no arrow out of 2 leaves the teal class.
Check: the dot, started at 3, ends in teal or at 5 and never comes back to orange.
```

| beat | on screen | what changes | comes from | spoken line | eye goes to | seconds |
|---|---|---|---|---|---|---|
| 1 | Question text at the top, the 5×5 matrix P under it | Question and matrix appear | question text | "Question three. Five states, and this transition matrix. Split the states into classes, then say which are recurrent and which are transient." | The question, then the matrix | 12 |
| 2 | Question shrinks to one dimmed line at the top. Matrix on the left, five numbered circles on the right | Matrix slides left, circles appear | circles: the 5 row labels of P | "Draw it. One circle for each state." | The circles | 5 |
| 3 | As 2, box on row 1, arrows 1→1 and 1→2 marked 0.5 | Box on row 1; its two non-zero entries fly out and become two arrows | each 0.5: its entry in row 1 | "Row one. From state 1, half the time you stay, half the time you go to 2. Every non-zero entry is one arrow." | Row 1, then the two new arrows | 12 |
| 4 | Matrix and the full diagram: 2→1 0.3, 2→2 0.7, 3→2 0.4, 3→4 0.6, 4→3 0.5, 4→5 0.5, 5→5 1 | The box slides down rows 2 to 5, each drops its arrows | each label: its entry in P | "Same for the other rows. Two arrows from 2, two from 3, two from 4, and one loop on 5." | Each row as it is boxed | 12 |
| 5 | Matrix parked small bottom-left. Path 1→2→1 lit teal, label "communicate" between 1 and 2 | A dot goes 1→2, then 2→1; then the label appears | the dot's path: arrows 1→2, 2→1 | "Start at 1. I can get to 2. From 2 I can get back. When each state can reach the other, we say they communicate." | The dot, then the label | 13 |
| 6 | As 5, teal ring round 1 and 2. Board line: "{1,2}" in teal | Ring drawn; "{1,2}" written | "{1,2}": the two ringed circles | "So 1 and 2 form one class." | The ring | 5 |
| 7 | Orange ring round 3 and 4. Board line: "{1,2}  {3,4}" | Dot goes 3→4→3; ring; "{3,4}" written | "{3,4}": the ringed circles | "3 and 4 reach each other too. A second class." | The orange ring | 6 |
| 8 | As 7, dashed teal-orange ring round 2, 3 and 4 | The wrong ring is drawn | arrow 3→2 | "Tempting: 3 reaches 2, so put 2, 3 and 4 in one class." | Arrow 3→2 | 6 |
| 9 | As 8, the arrows out of 2 boxed in turn, all ending in teal; the dashed ring crossed out and dimmed | Dot tries every arrow from 2 and stays in teal; cross | the arrows out of 2 | "But can 2 get back to 3? Every arrow from 2 lands on 1 or 2. No. One way only is not enough." | The arrows out of 2 | 12 |
| 10 | Violet ring round 5. Board line: "{1,2}  {3,4}  {5}" | Ring; "{5}" written | "{5}": the ringed circle | "State 5 only goes to itself. A class of one." | State 5 | 6 |
| 11 | Teal ring's edge boxed, dot hopping inside it. Label on the ring: "no exit → recurrent" | Dot hops 1,2,2,1,1,2; label appears | the arrows out of 1 and 2 | "Now recurrent or transient. Look at the teal class. No arrow leaves it. Once you are in, you stay in, so you return again and again. That is recurrent." | The edge of the teal ring | 18 |
| 12 | Arrows 3→2 (0.4) and 4→5 (0.5) boxed. Label on the orange ring: "has exit → transient" | Dot hops 3,4,3, then leaves along the 0.4 arrow; label appears | the two exit arrows | "The orange class has two exits. 0.4 from state 3, and 0.5 from state 4. Every visit risks leaving, and nothing comes back. That is transient." | The two exit arrows | 18 |
| 13 | Label on the violet ring: "no exit → absorbing" | Label appears | the loop on 5 | "State 5 has no exit, so it is recurrent. A single state that keeps you is called absorbing." | State 5 | 8 |
| 14 | Board line boxed: "{1,2} recurrent   {3,4} transient   {5} recurrent" | The three words are written under their class names; box drawn | the three labels on the rings | "Answer. 1 and 2 recurrent, 3 and 4 transient, 5 recurrent." | The boxed line | 8 |
| 15 | As 14, a dot starts at 3, wanders, ends at 5; tick beside the board line | Dot runs; tick | the diagram | "Check: start at 3 and let it run. It leaves orange and never comes back." | The dot, then the tick | 8 |
| 16 | As 15 | Nothing (hold) | | (silence) | The boxed line | 2 |
| 17 | As 16, plus a strip under it: "arrows → both-way groups → exit?" | Strip appears | the three steps just done | "In the exam: draw the arrows, group the states that reach each other both ways, then ask one question of each class. Is there an exit?" | The strip | 12 |

Why this passes: the question is beat 1 and stays on top; the picture is the question's own chain
in fixed zones; nothing is wiped (the matrix is parked, the diagram stays, the answer is built from
the class names already on the board); every number and set comes from something on the board;
"communicate", "recurrent" and "transient" are each named after the viewer has watched the thing
happen with this chain's numbers; the tempting wrong class fails on the picture (beats 8–9); the
answer is checked by a run of the chain (15) and held (16); each class keeps its colour into the
answer, and emphasis is a box, never a colour; no label is over 8 words; the two new concepts get
the most time (beats 5 to 13).

## Critique checklist (run it yourself before you send the storyboard out)

- [ ] Beat 1 is the question in the sheet's words. Nothing comes before it.
- [ ] The picture is the object in the question with the question's numbers. No analogy the sheet does not use.
- [ ] Every beat changes exactly one thing, and "eye goes to" names exactly one place.
- [ ] Every beat's "on screen" contains the previous beat's, unless the row gives a reason for the wipe. At most one wipe per question part.
- [ ] Every technical word and symbol is used with numbers in an earlier or the same beat before it is named.
- [ ] Each colour means one thing from first use to the answer box.
- [ ] Every label is 8 words or fewer, sits on the thing it names, and appears in the beat that uses it.
- [ ] Every motion shows a change in the maths. Delete the rest.
- [ ] Every spoken line gives the reason for the step. The only silent beats are holds after a hard result.
- [ ] Every new number has a "comes from" on the board. Symbols replace numbers in place.
- [ ] The question is on screen in every beat until the answer is boxed.
- [ ] Each new concept has a wrong-move beat that fails on the picture, a check beat on the picture and a hold.
- [ ] Seconds ≥ words ÷ 2.5 on every row. The total is within 15% of the budget.
- [ ] Every declared new concept has its own beats. No undeclared concept appears in a spoken line.
- [ ] A lookup question is under 30 s. The hardest question on the sheet has the largest total.
- [ ] Every number matches the solution script. The answer beat matches the sheet's printed answer if there is one.
- [ ] The last beats state the answer, and a viewer could redo the question from the board as it stands then.

## The critique (a fresh sub-agent, before any code)

Never critique your own storyboard: you read what you meant. Start a fresh sub-agent with only
the brief below, the sheet and the storyboard. It does not get the lesson plan, your notes or
this conversation. Fix every FAIL it reports, then send the changed questions to a **new** fresh
sub-agent. Stop when a critique returns no FAIL, or after 3 rounds; after 3, list what is still
open in the final report. Then write the Manim, one scene step per beat, in the same order.

### The brief (give it word for word, with the placeholders filled in)

> You are checking the storyboard of a narrated maths video before it is built. The viewer knows
> school maths, has no book, teacher or website, and must be able to answer every question on the
> sheet in an exam after watching once. The sheet is `<sheet path>`. The storyboard is
> `<storyboard path>`. Read both with the Read tool. Open no other file.
>
> For each question the storyboard gives the question, the answer, the declared new concepts, a
> time budget, the picture and its zones, the colour of each quantity, the tempting wrong move,
> where the answer is checked on the picture, and a table of beats: beat | on screen | what
> changes | comes from | spoken line | eye goes to | seconds. "Comes from" names the thing on the
> board each new number or symbol is born from. A beat is one change with one spoken line; a hold
> is a short silent beat.
>
> Check every question against these rules. For each rule answer PASS or FAIL. For every FAIL
> give the question, the beat number, what is written there, and what to write instead.
>
> 1. Beat 1 shows the question in the sheet's words. Nothing comes before it: no teaser, hook or
>    title card.
> 2. The picture is the actual object in the question (its matrix, circuit, graph, table) with
>    the question's own numbers. There is no analogy or story unless the sheet itself has one.
> 3. Each beat changes what is already on the board. The working stays visible. A wipe is a FAIL
>    unless the row says the board is full or a new part of the question starts.
> 4. Numbers first, then symbols: a term, symbol or general formula appears only after the viewer
>    has seen the same thing done with this question's numbers.
> 5. Each colour means one thing from its first use to the answer.
> 6. Every on-screen label is 8 words or fewer, sits on the thing it names, and appears in the
>    beat that first uses it. Explanation is in the spoken line, not on the screen.
> 7. Something moves only when the maths changes. Decorative motion is a FAIL.
> 8. One focus: each beat changes one thing and names one place for the eye.
> 9. Time follows difficulty. Budget = 20 s for the question and answer + 10 s per routine step
>    + 30 / 60 / 120 s or more per light / medium / hard new concept. A question with no new
>    concept is under 30 s. The total of the seconds column is within 15% of the budget. Each
>    row has at least (words in the spoken line ÷ 2.5) seconds. Across the sheet, harder
>    questions get more time. An idea used in the spoken lines that the viewer would not know
>    and that is not declared as a new concept is a FAIL.
> 10. Every step has its reason in the spoken line. "Then we get" with no reason is a FAIL. A
>     silent beat is a FAIL unless it is a hold of 1–3 s right after a hard result.
> 11. Recompute every number yourself from the sheet. A wrong number, or an answer that differs
>     from the sheet's printed answer, is a FAIL.
> 12. Every new number on screen has a "comes from" naming the thing on the board it is born
>     from. A number that just appears is a FAIL (the question text is exempt). A symbol replaces
>     its number in place; a second, separate symbolic derivation is a FAIL.
> 13. Each new concept has: a beat naming the tempting wrong move and showing on the picture why
>     it fails; a beat putting the answer back on the picture as a check; a hold after the hard
>     result. A missing one is a FAIL.
> 14. The question is on screen (it may be dimmed) in every beat until the answer is boxed.
>     Colour means one quantity; a colour used to mean "look here" or "this changed" is a FAIL.
>
> Then, for each question, answer in two sentences: reading only the spoken lines and the "on
> screen" column, could the viewer now answer this question, and a similar one with different
> numbers, alone? If not, which beat loses them?
>
> Finish with one line: `STORYBOARD: PASS` if there is no FAIL, otherwise `STORYBOARD: FAIL (<n>)`.
> Report only defects. Do not praise, do not restate the storyboard, do not suggest practice
> questions, extra examples or analogies.
