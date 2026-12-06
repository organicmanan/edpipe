# v4 design: questionnaire simulation v0, for audit

## Context
- **edpipe** turns STEM questions or topics into narrated Manim videos. It has free TTS and no live teacher. Its current questionnaire is in `SKILL.md` lines 31–37.
- **Benchmark:** `bench/tut15`, a Markov chains sheet with near/far transfer variants.
- **v3 failed the exam test.** Plain Gemini text beat the videos; the lesson was to get to the point, with depth set by difficulty.
- **A Woo study ran in `docs/woo-study/`.** It is now stopped. It produced `rules.md` (decomposition rules: anchor, crux, swap, defer, ladder).

What the user wants:
- Content that intimidates should become approachable, the way early Physics Wallah (Alakh Pandey, the whiteboard era) and Eddie Woo made it.
- Animation only where the mechanics need it. Algebra goes on the board.
- A spectrum from exam cram to deep understanding.

## The user's five scenarios, with the assistant's v0 answers
- **A. Tutorial sheet, aim: ace the exam, knows no prerequisites.**
  - A 3-question self-check finds the starting point.
  - Settings: recipe depth, visuals only at the crux, no "why", 3 ladder questions per question type, fast pace.
  - About 25 min: a 3-min toolkit (reading a matrix, row × column, "given"), then one recipe per question type.
  - Caveat: far-transfer questions will fail without the "why".
- **B. Same sheet, aim: depth, teach anyone, answer any doubt.**
  - First principles, generous visuals.
  - About a 90-min series: frog on lily pads, the matrix as a map, why P² counts 2-step paths, the sheet with a "why" layer, a doubt bank, teach-back prompts.
  - Caveat: "any doubt" needs a doubt follow-up loop.
- **C. A topic, "lecture like my actual teacher".**
  - Asks for the course or exam, and an upload of slides or notes for notation.
  - A standard lecture arc.
  - Caveat: we don't know their teacher.
- **D. Abstract topic ("how does an engine work").**
  - Narrow the scope (petrol 4-stroke by default).
  - Theory domain, numericals on request.
  - Caveats: theory needs a facts check, and Manim does schematics only.
- **E. A whole chapter (complex numbers).**
  - A map of 8 modules with their prerequisites.
  - Caveats: a series style sheet is needed; render module 1 first.

**Cross-cutting claims:**
- Students can't judge their own starting point, so a self-check beats asking.
- Prerequisites should be detected automatically and only the needed slice taught.
- A doubt loop and a facts check are needed.
- The questionnaire should stay short.
- **Settings:** depth, visuals, why, real-world, ladder, pace, baseline, length budget.
- **Categories:** the student chooses one (sheet / topic / exam / ...).

## The user's corrections after reading v0
1. "Teacher" in C means the Eddie Woo / Alakh Pandey personality, whatever the subject. It does NOT mean the student's own teacher.
2. Why a 90-min video in B without understanding the baseline again? Why not suggest multiple videos there too?
3. Why let the student choose a category? Why not choose it for them?
