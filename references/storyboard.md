# The storyboard (every question, before any animation)

A video fails on paper first: wrong pacing, an analogy nobody asked for, a screen wiped six
times, a step with no reason. All of that is visible in the spoken lines and the plan of what
changes, and costs nothing to fix there. So for every question you write a storyboard, one fresh
sub-agent critiques it, you fix it, and only then do you write the animations.

The storyboard is **the first draft of the lesson file itself**, not a separate document: the
spoken lines are already the `self.voice(...)` calls, each beat's picture is a `# SHOW:` comment
above its line, and the animations are filled in later under the same lines, by beat number
(`--fill`), so the skeleton is never typed again and what the critic reads is what the viewer
will hear.

A **beat** is one change the viewer has to take in: one thing appears, moves, or changes colour,
with one spoken line. If you need "and" to describe what changes, it is two beats.

## What you write per question

`lessons/<lesson>.py`: the module docstring holds one header per question, then one section class
per question (or per part of a long one) whose `construct` is the beats, in order.

```python
"""<Lesson title>.

Q<n>
Question (word for word from the sheet): ...
Answer (from <lesson>_solution.py): ...
New concepts: <each idea this question needs that no earlier question taught, each light /
               medium / hard; "none" for a lookup>      Budget: <seconds, from the rule below>
Picture: <the one drawing of the actual problem that stays on the board, and its zones
          (question band on top, which part of area() holds the picture, which the working)>
Colours: <one colour per quantity, e.g. red = red balls and every count of them>
Wrong move: <the tempting wrong move a learner makes here, and what on the picture shows it fails;
             or "none: <why no learner would be tempted>" (then NO_WRONG on the section)>
Check: <where on the picture the answer is confirmed>
-- cram --
Dots: <the solution as 3-6 named steps in plain words: "find the mean", "does it have t?", ...>
Terms: <each word or symbol this viewer meets for the first time, with its one plain sentence>
Letters: <each letter: fixed (a constant) or random, and what it stands for>
Shortcuts: <each shortcut used, with the condition that makes it true here>
Variants: <1-2 exam twists (from previous-year questions when there are any), each answer>
-- long road --
Problem first: <the problem the viewer cannot solve yet, which makes the idea necessary>
Core picture: <the one picture that IS the idea, to be replayed in the head>
Kid line: <the idea in a five-year-old's words: "it's like ...">
Code: <the from-scratch code the idea becomes, or "none">
After: <2-3 hard questions with answers, for after the video>
"""
from edpipe_kit import *
from <lesson>_solution import ...          # every number comes from here


class S01_Q1_<Name>(LessonScene):
    SECTION = "..."
    NEW = ["...", "..."]                    # the new concepts above

    def construct(self):
        # SHOW: <what changes, one thing> <- <what on the board each new number or symbol comes from>
        with self.voice("<the exact spoken line>"):
            pass
        ...
        # HOLD: <the settled result the viewer looks at>
        self.hold()
```

Per beat:

- **`# SHOW:`** the one thing that is different from the beat before, and how (appears, moves
  from A to B, is boxed, dims), then `<-` and, for every new number or symbol, the thing on the
  board it is born from ("the 3 red balls", "the 3/5 above it"). "Typed" is not a source for a
  number; the question text is exempt. Mark the hard-step beats `# SHOW (WRONG):` and
  `# SHOW (CHECK):`. "Wipe" needs a reason.
- **`self.voice("...")`**: the exact narration, as it will be sent to the TTS, at most 25 words,
  one thought. Every number in it comes from the solution script (use an f-string).
- A hold is `self.hold()` with a `# HOLD:` comment, outside any voice line.

The question is the first beat: `self.ask(Q_TEXT, short=Q_SHORT, read=[...])` with its spoken
lines in `read`, so the skeleton already holds the question band.

Then check it: `bash <skill>/scripts/build_video.sh lessons/<lesson>.py --script`. In seconds
it reports every voice line too long for two caption lines, any text the voice cannot say, and
each section's length against its budget window (from the voice lines and holds; the animations
come later and run under their lines). It also starts synthesising the narration in the
background. Fix what it lists, then send the file to the critique.

### Time budget

Time follows difficulty, not fairness. Work it out, do not feel it:

| Part | Seconds |
|---|---|
| Question on screen and read out, answer stated at the end | 20 |
| Each routine step (an idea the viewer already has, or one taught earlier in this video) | 10 |
| Each new concept: light / medium / hard | 30 / 60 / 120 or more |

A question with no new concept is a lookup and stays under 30 s in total. The `--script` length
must be within 15% of this budget. If it is over, the question has a new concept you did not
declare (declare it, raise the budget) or a beat that repeats something already taught (cut it).
The build enforces a wider window per section, from `NEW = [...]`: at least 30·n and at most
45 + 75·n seconds for n new concepts (`budget()` in `scripts/edpipe_kit.py`).

### The hard step

The step a learner gets stuck on (usually a `hard` concept) gets this shape, in this order:

1. **The reduced case first.** The smallest version that still has the idea (two balls, not five;
   one loop, not three), so the idea is seen before the bookkeeping.
2. **Then the real case in 5 or more one-change beats.** One number, one arrow, one box per beat.
3. **The tempting wrong move, named and shown failing on the picture.** Say the move a learner
   would make ("tempting: 3 out of 5 again"), write it, and show on the picture why it is wrong
   (the bag has 4 balls now). Then cross it out (`wrong`). At most once per new idea, and only a
   move a learner would really make: an invented mistake wastes time and plants a wrong idea. When
   there is none, the section says why in `NO_WRONG = "..."` and skips this step.
4. **The result read in plain words**, pointing at the line it reads.
5. **The check on the picture.** Put the answer back on the picture and see it agree (6 green
   boxes of 20 is 3/10). Then tick it (`check`).
6. **A hold.** 1–3 s of silence (`hold`) on the settled result before anything else happens.

The build gates it: a section with `NEW` must call `check` and `hold`, and `wrong` unless
`NO_WRONG` says why there is no tempting mistake.

## Cram (exam tomorrow)

*Got it* is: "I can do this question tomorrow with new numbers, with full confidence." What a cram
viewer loses time on is not depth but holes: a word nobody explained, a letter whose role was never
said, a test he has to assemble himself, a shortcut with no condition, a number computed three
steps before it is used. Close every hole once, at the moment it opens, and the video is fast.

1. **Dots.** The solution is 3–6 named steps in plain words, few enough to hold in the head:
   "find the mean", "has it got t? stop", "find the autocorrelation", "only t1 - t2? WSS". On the
   board from the start (`d = self.dots([...])`, `self.play(d.show())`), lit as each is worked
   (`d.at(i)`), all full strength at the end (`d.done()`): the last frame is what he reproduces.
   One dot is one idea; three moves hidden in one line are a defect. Questions that share a method
   share the same dots, and the later ones say so ("same four dots").
2. **The method first, with its stops.** A family of "test whether ..." questions starts with the
   procedure: what to compute first, what result stops the test, what to do with an awkward case
   (a result with both t1 - t2 and t1 + t2 in it). Each question then runs it.
3. **A plain sentence before every symbol,** at the beat it first matters: what the object is ("X of t
   is not one curve: it is a whole bundle of possible curves, one per outcome"), what the test means
   ("wide-sense stationary: the average does not drift and the link between two times depends only
   on the gap"). A term he will need again is said again in one line, not assumed. That includes
   every term and abbreviation in the sheet's own title and headings, by the name the sheet uses
   (the sheet says "SSS, WSS": say what strict-sense and wide-sense each mean, and which one a
   question's "stationary" is).
4. **Fixed or random, said.** "lambda is a fixed number; Y is the random one, so we average over
   Y." That one sentence answers "why do we integrate with respect to y" before it is asked.
5. **Shortcuts with all their conditions.** "E of A B splits into E A times E B because A and B are
   uncorrelated, and only then", and "it is zero only because E A is zero as well". A shortcut
   said with half its conditions plants the wrong rule ("uncorrelated means E of A B is zero").
6. **Compute when needed.** No E[A²] before the step that uses it. If the test may stop at the
   mean, the mean comes first and the rest only if it passes.
7. **No skipped steps.** Each written line changes one thing; an integral is set up (what is
   averaged, over what, with which density) before it is evaluated.
8. **Pictures only at the hard step** (the bundle of curves; the average as a slice across them at
   one time). The rest is clean algebra on the board.
9. **The key move, in one line, after each answer:** "the whole question was: a squared sum is a
   grid of R at the gaps". It is the line that answers "why couldn't I see that?", and the one
   to remember when the numbers change.
10. **1–2 exam variants after the answer,** each a short run of the same dots: the twist an
    examiner would set (another time, another moment, a case where changed numbers flip the
    result). From the previous-year questions when there are any. Nothing harder than that. Say
    what the method cannot do when that is the obvious next question ("a third moment needs more
    than the mean and R: the exam will not ask it").
11. **The toolkit at the end, never up front:** the identities and integrals the sheet used, on one
    card in the last section (`method("Toolkit", [...])`) and on the revision sheet
    (`note("toolkit", ...)`). Never a lecture before the first question.

## Long road (own it)

*Got it* is: he can replay the picture in his head, explain it to a five-year-old, and solve hard
(JEE Advanced-level) questions without stress. The danger here is ornamental maths: formulas shown,
never needed.

1. **Problem first.** Each idea opens on a problem he cannot yet solve ("which of these 1,000
   weights do I blame for the error?"). The idea arrives as the only way through.
2. **He builds it.** Derive, never hand over: every symbol is introduced because the problem forced
   it, every step said with its reason, full rigour. A formula that is never used is cut.
3. **One core picture per idea,** simple enough to replay with eyes closed, held on screen (`hold`).
   It is the argument, not an illustration: every case the video covers (here, rain from above,
   from in front, from behind) is the same picture changed, and each case's conclusion is read off
   it. A case that needs a different picture, or a fraction read off the board instead, means the
   core picture is the wrong one: find the one that stretches.
4. **One kid line per idea** ("it's like ..."), said after the picture, mapped back to the maths.
   It is in addition to the maths, never instead of it. It must stay true in every case the video
   shows: test it against each edge case before writing it. A kid line that gives the wrong answer
   on a case the video just crossed out teaches the mistake back.
5. **Code from scratch where it fits:** a hand calculation with tiny numbers first, then the same
   thing in plain code (no libraries), each line pointing to the maths it computes.
6. **Starts from what he owns, by name** (`learner/owned.md`): "you already own the chain rule".
7. **Hard questions after the video** (`After:` in the header, on the revision sheet with
   `note("practice", ...)`), never before. A question he solves goes into the owned file. Hard means
   JEE Advanced level: each needs at least two steps and joins the idea to something else (an angle,
   an optimisation, a limit, a second idea he owns), and at least one is a case the video never
   showed. A one-step plug-in is a check question, not a hard one. Each has its worked answer,
   computed in the solution script.
8. A topic is a series split where one idea needs another, at most about 6 new concepts per video.

## Chemistry and other fact-heavy material (either mode)

Striking animations of the actual thing (the molecule, the orbital, the electrons moving in the
reaction), and memorisation broken into a few patterns: "these 40 reactions are 4 moves". Every
fact that code cannot compute comes from `FACTS` in the solution file with its source.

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
11. **Every number comes from the solution script, and on screen from the picture** (the `<-`
    part of each `# SHOW:`).
12. **The question stays on screen**, dimmed while working, until the answer is boxed.
13. **Fixed zones, still camera.** The question, the picture and the working each have a place and
    keep it. Move the picture, not the camera.
14. **The hard step has its shape** (see "The hard step"): reduced case, one-change beats, the
    wrong move failing on the picture (when a real one exists), the result in words, the check on
    the picture, a hold.
15. **Equation and picture change in the same beat.** A ball leaves and the fraction changes in
    the same row.
16. **The mode's own rules:** "Cram" or "Long road" above: dots, plain sentence before every
    symbol, fixed or random said, shortcuts with conditions, nothing computed early, variants
    (cram); problem first, derived not handed, core picture, kid line, code, questions after
    (long road).

## A filled example

```python
"""Markov chains, sheet 2.

Q3
Question: A Markov chain on states 1 to 5 has transition matrix
          P = [[0.5,0.5,0,0,0],[0.3,0.7,0,0,0],[0,0.4,0,0.6,0],[0,0,0.5,0,0.5],[0,0,0,0,1]].
          Find the communicating classes. Which states are recurrent and which are transient?
Answer: {1,2} recurrent, {3,4} transient, {5} recurrent (absorbing).
New concepts: "communicate" = each state can reach the other (medium);
              no exit from a class -> recurrent, an exit -> transient (medium)
Budget: 20 + 10 (matrix to arrows, routine) + 60 + 60 = 150 s
Picture: the five states as circles, one arrow per non-zero entry of P. Question band on top;
         area().cols(0.3, 0.7): matrix parked left, diagram right; the class line under the diagram.
Colours: teal = class {1,2}, orange = class {3,4}, violet = {5}. An arrow keeps its class's colour.
Wrong move: "3 reaches 2, so 3 and 2 communicate" - fails: no arrow out of 2 leaves the teal class.
Check: the dot, started at 3, ends in teal or at 5 and never comes back to orange.
"""
from edpipe_kit import *
from markov2_solution import P


class S03_Q3_Classes(LessonScene):
    SECTION = "Q3: classes"
    NEW = ["communicate", "recurrent vs transient"]

    def construct(self):
        # SHOW: question, then the matrix under it <- the sheet
        self.ask(Q3, short=Q3_SHORT, read=["Question three. Five states, and this transition matrix.",
                                           "Split the states into classes, then say which are recurrent and which are transient."])
        # SHOW: matrix slides left; five circles appear <- the 5 row labels of P
        with self.voice("Draw it. One circle for each state."):
            pass
        # SHOW: box on row 1; its two 0.5 entries fly out and become arrows 1->1, 1->2 <- row 1 of P
        with self.voice("Row one. From state 1, half the time you stay, half the time you go to 2."):
            pass
        # SHOW: (same beat, held) the two new arrows
        with self.voice("Every non-zero entry is one arrow."):
            pass
        # SHOW: the box slides down rows 2 to 5, each drops its arrows <- each entry of P
        with self.voice("Same for the other rows. Two arrows from 2, two from 3, two from 4, and one loop on 5."):
            pass
        # SHOW: a dot goes 1->2, then 2->1 <- arrows 1->2, 2->1
        with self.voice("Start at 1. I can get to 2. From 2 I can get back."):
            pass
        # SHOW: label "communicate" between 1 and 2
        with self.voice("When each state can reach the other, we say they communicate."):
            pass
        # SHOW: teal ring round 1 and 2; "{1,2}" written in teal on the class line <- the ringed circles
        with self.voice("So 1 and 2 form one class."):
            pass
        # SHOW: dot 3->4->3; orange ring; "{3,4}" written <- the ringed circles
        with self.voice("3 and 4 reach each other too. A second class."):
            pass
        # SHOW (WRONG): dashed ring round 2, 3 and 4 <- arrow 3->2
        with self.voice("Tempting: 3 reaches 2, so put 2, 3 and 4 in one class."):
            pass
        # SHOW (WRONG): dot tries every arrow out of 2, all land in teal; dashed ring crossed out
        with self.voice("But can 2 get back to 3? Every arrow from 2 lands on 1 or 2. No. One way only is not enough."):
            pass
        # SHOW: violet ring round 5; "{5}" written <- the ringed circle
        with self.voice("State 5 only goes to itself. A class of one."):
            pass
        # SHOW: teal ring's edge boxed, dot hopping inside; label "no exit -> recurrent" <- arrows out of 1, 2
        with self.voice("Now recurrent or transient. Look at the teal class. No arrow leaves it."):
            pass
        with self.voice("Once you are in, you stay in, so you return again and again. That is recurrent."):
            pass
        # SHOW: exits 3->2 (0.4) and 4->5 (0.5) boxed; dot leaves along 0.4; "has exit -> transient"
        with self.voice(f"The orange class has two exits. {P[2][1]} from state 3, and {P[3][4]} from state 4."):
            pass
        with self.voice("Every visit risks leaving, and nothing comes back. That is transient."):
            pass
        # SHOW: label "no exit -> absorbing" on the violet ring <- the loop on 5
        with self.voice("State 5 has no exit, so it is recurrent. A single state that keeps you is called absorbing."):
            pass
        # SHOW: the three words written under their class names; the line boxed <- the ring labels
        with self.voice("Answer. 1 and 2 recurrent, 3 and 4 transient, 5 recurrent."):
            pass
        # SHOW (CHECK): a dot starts at 3, wanders, ends at 5; tick beside the class line <- the diagram
        with self.voice("Check: start at 3 and let it run. It leaves orange and never comes back."):
            pass
        # HOLD: the boxed class line
        self.hold()
        # SHOW: strip under it, "arrows -> both-way groups -> exit?" <- the three steps just done
        with self.voice("In the exam: draw the arrows, group the states that reach each other both ways, "
                        "then ask one question of each class. Is there an exit?"):
            pass
```

Why this passes: the question is beat 1 and stays on top; the picture is the question's own chain
in fixed zones; nothing is wiped (the matrix is parked, the diagram stays, the answer is built from
the class names already on the board); every number and set comes from something on the board;
"communicate", "recurrent" and "transient" are each named after the viewer has watched the thing
happen with this chain's numbers; the tempting wrong class fails on the picture; the answer is
checked by a run of the chain and held; each class keeps its colour into the answer, and emphasis
is a box, never a colour; the two new concepts get most of the beats.

`--script` numbers every empty beat on its `pass` line (`pass  # @12`). When the critique is done,
fill in the animations by number, without retyping the skeleton: write only the new code to a fill
file, one block per beat, and put it in place with `build_video.sh lessons/<id>.py --fill <file>
--check`:

```python
#@ top
def wire(a, b):                 # helpers for this video, put before the first section
    return Line(a, b, stroke_width=3)
#@ 12
z0 = MathTex(r"75\,\Omega", font_size=26).next_to(wires, DOWN)
self.play(FadeIn(z0))           # plays while beat 12's line is spoken
#@ 12 after
self.hold()                     # after beat 12's with-block
```

Code at column 0; it is indented to fit. A marker is a line of its own, exactly `#@ 12`, `#@ 12
after` or `#@ top` (anything close to one is refused, never taken as code). Nothing is written
unless every block fits and the lesson still parses; a filled beat keeps its `# @12`. Run
`--script` after the critique's fixes so new beats get numbers. A beat with nothing new to show (a line that only
continues the one before) stays `pass`. Fixes after that are small Edit-tool changes in the lesson.
Do not rewrite the lines unless a gate or the critique asks for it.

## The critique (one fresh sub-agent, one round, before the animations)

Never critique your own storyboard: you read what you meant. The mechanical rules (line length,
captions, budget window, symbols before their definition, the question on screen, wrong/check/hold,
wipes, overlaps) are held by `--script` and `--check`; the numbers are held by the solution
script's asserts. The critic judges only what a machine cannot: whether a beginner can follow.

Start one fresh sub-agent with only the brief below, the sheet and the lesson file (all its
questions at once). It does not get your notes or this conversation. Then:

1. Fix every **BLOCKER** with its replacement (or a better one that answers the same objection),
   and each **POLISH** item that costs one line. Change only the beats it names.
2. Run `--script` again.
3. A section that had **3 or more BLOCKERs** goes to one more fresh sub-agent (same brief, that
   section only). Fix its BLOCKERs and stop. Nothing gets a third look: list anything still open
   in the final report.

### The brief (give it word for word, with the placeholders filled in)

> You are checking the script of a narrated maths video before it is animated. The viewer knows
> `<the brief's baseline>`, has no book, teacher or website, and must be able to answer every
> question on the sheet in an exam after watching once. Mode: `<cram | long road>` (cram: they must
> redo these questions with new numbers tomorrow; long road: they must own the idea, explain it
> simply and solve hard questions on it). The sheet is `<sheet path>`. The script
> is `<lesson path>`. Read both with the Read tool. Open no other file.
>
> The script is Python, but read it as a storyboard: the docstring gives each question's answer,
> declared new concepts, picture, colours, tempting wrong move and check; each section's beats are
> in order, each a `# SHOW:` comment (what changes on screen `<-` what on the board each new
> number comes from) and the exact spoken line in `self.voice("...")`. `self.hold()` is a short
> silence. Line length, timing and layout are checked by machine: do not report them.
>
> First solve each question yourself. Then, per section, answer only these questions (the seventh only for a long-road script):
>
> 1. **Untaught idea.** Does a spoken line use an idea, word or symbol this viewer would not know,
>    that is neither declared nor taught in an earlier beat?
> 2. **No reason.** Is there a step whose spoken line does not say why it is done ("then we get")?
> 3. **No origin.** Does a number, formula or symbol appear with no source on the board, or a
>    general formula or symbol before the same thing was done with this question's numbers?
> 4. **Weak wrong move.** For each new concept: is the tempting wrong move one a learner would
>    really make, and does the `# SHOW (WRONG)` make it fail on the picture, not just say so?
> 5. **Lost.** Reading only the spoken lines and the `# SHOW:` comments, could the viewer now
>    answer this question, and the same question with different numbers, alone? If not, name the
>    first beat where they get lost.
> 6. **Doubts left.** Play the viewer: a beginner who cannot read between the lines. List every
>    question they would still have to ask someone, such as: what does this word mean; which letter
>    is random and which fixed; why do we average over this letter; does this shortcut always hold;
>    why compute this now; what do I do after this result; what if the result has both kinds of
>    term. Each such question the script does not answer before it arises is a BLOCKER.
> 7. **Long road only.** Is every case the video covers read off the same core picture? Is the kid
>    line still true in every case shown (try it on each)? Are the after-questions really hard (two
>    or more steps, joining the idea to something else, at least one new case), with answers? Each
>    "no" is a BLOCKER.
>
> Report at most 6 defects per section, the most serious first, one per line:
> `BLOCKER | POLISH  section  beat (quote its first words)  what is wrong  the replacement line(s)`
> A BLOCKER is one that would leave the viewer unable to answer the question; everything else is
> POLISH. Give replacement text that can be pasted in, not advice.
>
> Finish with one line per section: `S0n: OK` or `S0n: <k> BLOCKER`. Report only defects. Do not
> praise, do not restate the script, do not ask for practice questions, extra examples, analogies,
> a recap or a hook beyond what the header declares (cram variants, long-road kid line and
> after-questions): the video leaves the rest out on purpose.
> Ask for nothing harder than the sheet in a cram video.
