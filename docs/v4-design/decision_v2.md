# edpipe 1.5: what it is and why (decision v2, 2026-12-07)

This replaces `decision_v1.md`. It was decided in conversation with the only user edpipe serves. Every line below is his decision or follows directly from his evidence.

## Who it is for
- **One learner, on every Windows and Mac machine he owns.** There are no options for strangers.
- **His profile, in his words:**
  - He is not good at reading between the lines, but he can outwork anyone.
  - Sometimes the exam is tomorrow and the syllabus is long. He does 6–7 of 12 sheets, from zero.
  - He has unbounded curiosity: neural nets and CUDA from plain maths, then the code, then things nobody has built.
  - He couldn't get a feel for some physics, and JEE chemistry was a nightmare.

**The evidence:** his 1-hour Gemini cram of tutorial 11 (`doubt_logs/tut11_gemini.md`). His hour went on:
- words nobody explained
- a step-by-step test he had to build himself over about 10 turns
- letters he couldn't tell were random or fixed
- shortcuts with no stated conditions
- work done before it was needed
- skipped steps

## The bar
- **The video beats a chatbot answer.** Fewer doubts left and less time, judged by the doubt replay (`bench/doubt_replay.md`) and his own results.
- **A loss is a defect to fix, never a verdict.**
- Any doubt he still has to ask an LLM after a video is a defect in that video.

## Two modes; he picks one
The first question is always **Cram or Long road?** Mode belongs to the request, not the subject: the same rain question can be either.

### Cram ("exam tomorrow")
- **Input:** any mix of sheets, previous-year questions (PYQs), a theory PPT, or bullet-point tutorials.
- **Order:** sheets and questions go in order of marks.
- **Theory is cut to what the questions need,** taught as dots, not slide by slide.
- **PYQs set the exam variants.**
- **"Got it" means:** "I can do this question tomorrow with new numbers, with full confidence." Mostly the same question with new numbers; marks are the goal.

**Every question:**
1. **Dots.** The solution as 3–6 named steps in plain words (e.g. "find the mean", "check whether it has t"), small enough for working memory. The dot list is shown at the start, filled in as the video goes, and left on screen at the end. One dot is one idea: three moves hidden in one line are a defect.
2. **The method comes before the computing.** When the sheet is a family of "test whether..." questions, the procedure, with its stop conditions and edge cases, is the first thing taught. Each question then runs it.
3. **Every term gets one plain sentence at the moment it first matters,** before its symbol: WSS, X(t), tau, autocorrelation.
4. **Every letter is labelled random or fixed** when it first appears. The video says why only random ones go inside E[ ].
5. **Every shortcut comes with its condition** ("E[AB] = E[A]E[B] only when A and B are independent or uncorrelated").
6. **Nothing is computed before the step that needs it.**
7. **No skipped steps.** Each written line changes one thing.
8. **Visuals only at the hard step** (e.g. X(t) as a bundle of random curves; the average as a slice across them at one t). Solving is plain algebra.
9. **1–2 exam variants after the solution,** from the PYQs when there are any. These are the twist an examiner would set, including a case that changed numbers can flip. Each is a short walk-through using the same dots. Nothing harder than that.
10. **A wrong move only when a real tempting mistake exists.** It is not forced on every new idea.

### Long road ("I want to own this")
- **Input:** a tiny specific question (one short video) or a whole topic (a series split where one idea depends on another).
- **"Got it" means:** he can replay the picture in his head, explain it to a 5-year-old, and solve JEE Advanced-level questions without stress.

**Every idea:**
1. **It is earned.** It starts with a problem he can't yet solve, and the maths arrives as the only way through. He develops the maths and the technology himself. Full rigour, nothing ornamental: every symbol is used, and every formula is derived, never handed over.
2. **One core picture,** held long enough to replay in his head.
3. **One kid-language sentence** ("it's like…") in addition to the maths, never instead of it.
4. **Code from scratch where it fits** (no libraries): hand calculation first, then code.
5. **Hard questions after the video,** never before, as proof he owns the idea. They go on the revision sheet.
6. **Each part starts from something he owns, by name,** taken from the "what I own" file.

**Chemistry** (either mode): striking animations, with heavy memorisation broken into a few patterns. Code can't check chemistry facts, so every non-computed fact carries its source.

## The flow (replaces step 0)
1. **Cram or long road?**
2. **His material.**
3. **Render options:**
   - 720p or 1080p
   - voice or no voice
   - all questions in one video, one video per question, or a chosen subset
4. **Baseline: a short series of tiny check questions,** never "do you know X?" (e.g. "what is d/dx of sin(x^2)?").
   - Cram: at most 3, or one tap for "starting from zero".
   - Long road: more, as needed.
   - Each check is asked once ever. The result goes into the "what I own" file, and later lessons skip known items.
5. **A short plan:** "assumed known" and "will teach", plus the dot lists. He edits it or says go.
6. Build, as in 1.3: solution in code → storyboard skeleton → one critique round → animations → gates → render.
7. **Optional review after the render:** what confused him, what was slow, what was ugly, any doubt he still had.

## Memory that survives updates and machines
- **`learner/owned.md`:** each idea he owns, the date, and how it was shown (check question, lesson). Read before every plan.
- **`learner/reviews/<date>_<lesson>.md`:** his reviews.
- **Both live in the edpipe GitHub repo**, inside the installed clone (`~/.edpipe/skill/learner/`). `scripts/edpipe_learner.py` commits and pushes them, so every machine pulls them, and the installer's update rebases on top of them instead of failing.
- **Every edpipe update starts by reading the open reviews.** Each review becomes a rule or a gate (not a one-off fix) and is marked done with the version that handled it.

## Unchanged
- The Manim look (dark, clean maths). "Whiteboard-era Alakh / Woo" means the teaching method only: an empty board, one line written as it is said, reasoning out loud, the hard part made doable, routine steps called easy.
- Maths is checked by code, and there are no mid-solution mistakes.
- Free offline voice (Kokoro).
- The visual grammar, the gates, and the critique round from 1.2–1.3.

## Benchmarks
- **The doubt replay (`bench/doubt_replay.md`)** runs on every release.
  - A fresh writer, who never sees the doubts, writes the script under the rules being tested.
  - A blind grader marks which of the learner's real doubts the script answers before he would have asked.
  - The arms are: chatbot answer, the previous release, and this release.
- **The human run on his next unseen sheet stays the result that counts:** half the questions by video, half by text.
- The AI exam test-takers hit a 100% ceiling on standard material, so they stay only as a smoke test.

## Not built (and why)
- **A category picker beyond the two modes:** he picks the mode, and the rest follows from it.
- **Whiteboard visuals, jokes or fake class questions:** he ruled them out.
- **Trying a question before the video solves it** (cram): he ruled it out.
- **Engineering for writing along:** he pauses on his own.
- **A doubt loop inside the pipeline:** leftover doubts go to an LLM, and the review records them.
