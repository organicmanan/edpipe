# The blind exam benchmark

The build gates and the beginner review say whether a video is correct and readable. They do not say
whether it works. This does: **after studying, can the student solve unseen variants of the sheet's
questions, and how long did the studying take compared with plain text?** Files are in `bench/`.

## Arms

| Arm | Study material | Notes |
|---|---|---|
| **video** | the edpipe video of the sheet (plus its revision sheet) | pause and rewind allowed; all of it counts as time |
| **text** | one plain-text LLM answer (Gemini or similar) to "solve and explain this sheet", same question text | first answer, no follow-up questions |
| **control** | the question sheet only, no explanation | shows what the test-taker already knew |

## Who answers

- **Human (the result that counts).** One person cannot study the same questions twice, so cross
  over: odd questions by video and even by text on this sheet, swapped on the next sheet. Score each
  half with its own answer file: `--only=q1,q3,q5` and `--only=q2,q4,q6`. A full single-arm run is fine when two people are available.
- **Fresh AI agent (cheap, every release).** A new sub-agent per arm, with no access to the repo.
  video arm: only the video's frames (`--pages` check pages) and transcript. text arm: only the
  text answer. control arm: only the sheet. Then `variants.md`. Never the lesson code, a
  `*_solution.py`, or the key. Ask for an answer file only, no tools, no code execution.
  If the control agent scores above about 90%, the AI arms are at the ceiling and say nothing:
  use a weaker model or rely on the human run.

## Procedure

1. Start a timer. Study the arm's material until ready. Stop the timer: that is **study minutes**.
2. Close the material. Answer `bench/<sheet>/variants.md` closed book, 40 minutes at most, into a
   file from `python bench/score.py bench/<sheet> --template`. Fill in `arm`, `who`, `minutes`.
3. A grader (not the test-taker) runs `python bench/score.py bench/<sheet> answers.txt`, marks the
   *why* lines against the RUBRIC printed by `variants_solution.py` (reported apart, not in the
   score), and pastes the printed results row below.
4. A variant set is blind once per person. After a human has seen the key, write new variants.

## Pass bar

A release passes on a sheet when, for the same test-taker type, **video score >= text score and
video study minutes <= text study minutes**. Far-transfer score must not be lower than text either.
"100x better" is claimed only from human runs. A fail is a finding: the skill line with the lowest
score names the section of the video to fix.

## Results log

| Release | Sheet | Arm | Who | Study min | Score | Near / far | Why lines | Pass? |
|---|---|---|---|---|---|---|---|---|
| 1.0.0 | tut15 | video | not run | | | | | |
| 1.0.0 | tut15 | text | not run | | | | | |
| 1.0.0 | tut15 | control | not run | | | | | |
| 1.2.0 | tut15 | control | ai-haiku (fresh agent, sheet only) | 0 | 39/39 (100%) | 15/15, 24/24 | not marked | ceiling: the AI arms are uninformative for tut15 |
| 1.2.0 | tut15 | text | ai-haiku (fresh agent, Sonnet chatbot answer, 1,065 words) | 0 | 39/39 (100%) | 15/15, 24/24 | not marked | ceiling, as above; only a human run counts |

Known before this benchmark existed: in real exam preparation the 3.0.0 videos lost to plain text
(informal, not scored).

## Adding a sheet

1. `bench/<sheet>/variants.md`: per question of the sheet, one near variant (new numbers) and one far
   variant (new structure, same skill). Every part gets an id (`q3f.pi`) and a stated answer
   format. No answers in the file.
2. `bench/<sheet>/variants_solution.py`: compute every answer exactly (`fractions` or sympy), assert
   it two ways, and expose `KEY = {id: dict(skill, transfer, type, value)}`; copy the helpers from
   `bench/tut15/variants_solution.py`. Running it prints the key.
3. `python bench/score.py bench/<sheet> --selftest` must pass. Add three "not run" rows above.
