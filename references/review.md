# The vision review (every section, in a loop, then one blind check)

The build gates catch what a machine can measure. They cannot see whether the picture is the
actual problem, whether the eye knows where to go, or whether a beginner could now answer the
question. A reviewer who looks at the frames can. So every section is reviewed by a fresh
sub-agent with vision, fixed, rendered again and reviewed again until its rubric passes, and the
finished video gets one blind check. Skip any of this only when the user says so.

What the build gates already hold, so no reviewer needs to hunt for it: see SKILL.md gates.

## The loop, per section

A section is one question (or one part of a long question): one clip.

1. **Render the section** as a fast draft (`-ql`). Its clip is `<Section>.mp4` in the folder the
   build prints on its `CLIPS:` line (inside `lessons/.edpipe_snapshot/<lesson>/media/`). The beat
   start times are in `lessons/<lesson>_voice.json` (`start` of each line, real voice timings).
2. **Extract the settled frames**, one per beat:

   ```
   python <skill>/scripts/frames.py <clip> --beats <beats.json> --out <review dir>/<Section>/round<k>
   ```

   `<beats.json>` is the list of beat start times in that clip, in seconds. If the build did not
   write one, leave `--beats` out: the script finds the scene changes itself (or use `--every 4`).
   It writes `page_NNN.png` (9 frames a page, each with its beat number and time printed under
   it), `frames/f_NNNN.png` and `manifest.json` (frame path, time, beat index).
3. **Write the transcript** to `<review dir>/<Section>/round<k>/transcript.txt`: every spoken
   line of the section, in order, each with its beat number and start time
   (`b03 0m24.0s  Row one. From state 1 ...`). These are the lines sent to the TTS, not a summary.
4. **Send a fresh sub-agent** the brief below. Never review your own section: you know what each
   screen was meant to say and you will read that. A new sub-agent every round, so it has not
   seen the earlier rounds.
5. **Fix** every rubric FAIL and every defect in groups W and R. Change the lesson code for that
   section only. If the fix changes what is taught or in what order, change the beat's `# SHOW:`
   comment and spoken line first, then its animations.
6. **Render that section again and nothing else.** The build re-renders only sections whose code
   changed; do not pass `--all`. Go to step 2 with `round<k+1>`.
7. **Stop** when the reviewer returns `SECTION: PASS`, or after **3 rounds**. After round 3,
   stop anyway: list what is still failing in the final report as a known limit. If rubric item
   1, 2 or 9 still fails after round 2, the fault is in the storyboard, not the code: rewrite
   that question's storyboard (`references/storyboard.md`) before the last round.

Sections are independent: review them in parallel, one sub-agent each.

Pass mark for a section: all eleven rubric items PASS, and no defect in group W or R. Group P
(polish) may remain if the final report lists it.

## The rubric

| # | Item | PASS means |
|---|---|---|
| 1 | Actual problem drawn | The picture is the object in the question with the question's own numbers, and the question itself is the first thing on screen |
| 2 | Picture transforms, not wipes | From one frame to the next the board keeps what was there and changes one part. The working stays visible up to the answer |
| 3 | One focus | In each frame one thing is new or lit, and the spoken line for that beat is about that thing |
| 4 | One colour per quantity | A quantity has the same colour in the picture, in the working and in the answer, in every frame; nothing is coloured to mean "look here" or "this changed" |
| 5 | Labels at the moment of use | Each label sits on the thing it names, first appears in the beat whose spoken line uses it, and is 8 words or fewer |
| 6 | Time matches declared difficulty | The section's length is within 15% of its budget, a section with no new concept is under 30 s, and the time goes to the declared new concepts |
| 7 | No analogy unless the sheet has one | No story, metaphor or everyday object that is not in the question |
| 8 | Every step has a reason | For every change between two frames, the transcript says why it is done |
| 9 | A beginner could now answer this question | From these frames and this transcript alone, the reviewer can reproduce the answer, and says which line would let a beginner do the same with new numbers |
| 10 | Numbers come from the picture | Each new number visibly flies out of the thing it counts or out of an earlier line; symbols replace their numbers in place. The question stays on screen; the picture keeps its zones; the camera stays still |
| 11 | The hard step has its shape | The tempting wrong move is said and shown failing on the picture; the answer is put back on the picture as a check; the hard result is held in silence; the result is read in words on the board |

## The reviewer's brief (give it word for word, with the placeholders filled in)

> You are reviewing one section of a narrated maths video. The viewer knows school maths, has no
> book, teacher or website, and must be able to answer this question in an exam after watching
> once.
>
> The question, word for word from the sheet:
> `<question text>`
>
> Declared new concepts for this question (ideas the video says it teaches here for the first
> time): `<new concepts, each light / medium / hard, or "none">`
> Time budget: `<budget>` s. Actual length of the section: `<length>` s.
> Ideas already taught earlier in the video: `<list, or "none">`
>
> Read, with the Read tool, every contact page in `<frames dir>` (`page_001.png`,
> `page_002.png`, ... in order, none skipped) and the transcript `<frames dir>/transcript.txt`.
> Open no other file. Each frame is the settled screen at the end of one beat; under it is the
> beat number and the time (`b03 0m24.1s`). The transcript gives the line spoken during each
> beat. Read them together: frame b03 with line b03.
>
> First solve the question yourself from the question text. Then score each item PASS or FAIL,
> with one sentence of evidence that names a beat:
>
> 1. **Actual problem drawn.** The question is the first thing on screen. The picture is the
>    object in the question (its matrix, circuit, graph, table) with the question's own numbers.
> 2. **Picture transforms, not wipes.** Each frame keeps the previous frame's board and changes
>    one part of it. The working is still visible when the answer appears. A frame that starts
>    again from an empty board is a FAIL unless the board was full.
> 3. **One focus.** In each frame one thing is new or lit, and that beat's spoken line is about
>    that thing. Two new things in one beat, or a line about something not on screen, is a FAIL.
> 4. **One colour per quantity.** Each quantity keeps one colour through the picture, the
>    working and the answer. A colour used to mean "look here" or "this just changed" is a FAIL.
> 5. **Labels at the moment of use.** Each label sits on the thing it names, appears in the beat
>    whose line first uses it, and is 8 words or fewer. A paragraph on screen is a FAIL.
> 6. **Time matches declared difficulty.** The actual length is within 15% of the budget. A
>    question with no new concept is under 30 s. Most of the time is spent on the declared new
>    concepts, not on reading out the question or on steps the viewer already knows. An idea the
>    transcript uses that a beginner would not know, and that is neither declared nor already
>    taught, is a FAIL.
> 7. **No analogy unless the sheet has one.** No story, metaphor or everyday object that is not
>    in the question.
> 8. **Every step has a reason.** For every change between two frames, the transcript says why.
>    "Then we get" with no reason is a FAIL. So is a beat with no spoken line, unless it is a
>    1–3 s hold right after a hard result.
> 9. **A beginner could now answer this question.** Using only what these frames and lines
>    taught, write the answer in three lines or fewer. Does it match your own solution and the
>    answer shown in the video? Name the one beat a beginner would most likely get lost at.
> 10. **Numbers come from the picture.** Each new number on screen visibly comes out of the thing
>    it counts or an earlier line (it flies from there). A number that just fades in is a FAIL
>    (the question text is exempt). Symbols replace their numbers in place, not in a second,
>    separate derivation. The question is on screen (dimmed is fine) in every frame until the
>    answer is boxed. Things keep their places; the camera does not move.
> 11. **The hard step has its shape.** For a section that teaches something new: the tempting
>    wrong move is said and shown failing on the picture, then crossed out; the answer is put
>    back on the picture and ticked; there is a short silent hold on the hard result; the result
>    is read in words while pointing at the board. Each one missing is a FAIL.
>
> Then list every defect, one per line: `group | beat | time | what exactly is on screen or
> spoken | what it should be`. Groups:
>
> - **W. Wrong.** A wrong number, formula or statement, on screen or spoken. A frame and its
>   line that disagree. An answer that differs from your solution.
> - **R. Cannot be read.** Text over other text or off the screen. Text too small to read on
>   the contact page at full size. A label pointing at the wrong thing. A picture whose numbers
>   disagree with the working beside it.
> - **P. Polish.** Typos, cramped margins, uneven spacing.
>
> Finish with one line: `SECTION: PASS` if all eleven items are PASS and there is no W or R
> defect, otherwise `SECTION: FAIL (<item numbers and defect count>)`.
>
> Report only real defects. Do not describe clean frames, do not praise, and do not ask for
> practice questions, extra examples, analogies, a recap or a hook: the video leaves those out
> on purpose. A frame caught slightly mid-motion is not a defect.

From round 2 on, add this paragraph after the list of ideas already taught:

> An earlier review of this section reported the defects below. They are claimed fixed. Check
> each one and say FIXED or STILL THERE, then review the whole section as above.
> `<defect lines from the last round>`

## The final blind check (once, on the finished video)

The loop tests each section with the question in hand. The blind check tests the claim the
whole video makes: that someone who watched it can answer the sheet.

1. Render the final video and run `frames.py` on it (with the joined beats file if there is
   one) into a **new, empty** folder. Put the full transcript in it as `transcript.txt`. Put a
   copy of the sheet's questions in it as `questions.txt`: questions only, no answers, no hints.
   Nothing else goes in that folder: no solution script, no storyboard, no lesson code.
2. Start a fresh sub-agent that has never seen the solutions, the storyboard, the lesson code or
   this conversation. Give it the brief below.
3. Mark its answers yourself against `<lesson>_solution.py`.
4. For each question it got wrong, could not answer, or answered "from my own knowledge": the
   video did not teach it. Fix that section, run it through the loop above once more, and send
   only those questions to a **new** blind sub-agent. One repeat. What still fails after that
   goes in the final report as a known limit.

### The blind brief (word for word)

> You are sitting an exam. Everything you are allowed to use is in the folder `<blind dir>`:
> the contact pages `page_NNN.png` of a study video (frames in order, each with its beat number
> and time under it), `transcript.txt` (what the video said during each beat) and
> `questions.txt`. Read all of them with the Read tool. Open no file outside that folder, run no
> code and search nothing.
>
> Study the pages and the transcript first, in order. Then answer every question in
> `questions.txt`. For each question give:
>
> 1. Your answer, with the working in a few lines.
> 2. The beats (`b17`, `b18`, ...) that taught you each step you used.
> 3. `FROM THE VIDEO` if every step came from the video, or `FROM MY OWN KNOWLEDGE: <which
>    step>` if you needed anything the video did not show or say. Be strict: a method you know
>    but the video never taught counts as your own knowledge.
> 4. Anything in the video that contradicted itself or that you could not read.
>
> If the video does not let you answer a question, say so and say what was missing. Do not
> guess, and do not fill gaps silently.

## Report honestly

The final message to the user says, per section: how many rounds it took, what the reviewers
found, what was fixed and what was left. Then the blind check: how many questions were answered
correctly from the video alone, and which were not.
