# v4: what to build (decision draft v1, after the Fable 5.2 high audit, 2026-12-07)

## Facts that frame everything
- **The tut15 blind benchmark has never been run.** Nothing shows that 1.2.0 beats plain text.
- **`docs/woo-study/rules.md` is untested.** There is no Alakh evidence in the repo.
- **v3 lost to plain text on three counts:** forced analogies, flat pacing, and "1-minute things took 5".

## Corrections, resolved
1. **"Teacher" means the Woo/Alakh personality, applied to every video.** It is a script layer, not a category:
   - say each decision aloud before the step ("I want X, so…")
   - voice the fear once, at the crux only
   - aim difficulty words at the material, never the learner
   - call routine steps easy
   - repeat one anchor phrase
   - give the target form before manipulating
   - give the crux a plain reason
   - make only short promises, paid off in about a minute

   Not transferable: humour, praise, energy, Hinglish, the relationship. It is capped at about 10% of narration words, in NEW sections only.
2. **No invented lengths.** Length is computed from the NEW concepts after the baseline is taken off.
   - Under about 15 min: one video.
   - Over: a series split at prerequisite boundaries, at most about 6 NEW concepts per video.

   Render only video 1. Each video ends with 2–3 gate questions answered in chat. These update the baseline, and the next video opens with a patch only for the skills that failed.
3. **The system chooses.** It infers the mode, depth and prerequisite list from the input, then shows a plan of at most 8 lines with an "assumed known" list and an "I'll teach" list. The student makes one edit or says go. The baseline is never hidden. This replaces SKILL.md step 0.

## Build order
0. Run the tut15 benchmark on 1.2.0: video vs text vs control.
1. The plan proposal, with inference folded in. This is a prompt-only change.
2. The brief schema: `depth`, plus `assumed` and `teach` lists. Length is computed.
3. The personality layer: about 10 lines in storyboard.md plus checklist items for the critic.
4. A practice ladder on the revision PDF. This tests the PW confound: is it personality or practice volume?
5. The series planner, only after steps 1–3 pass.
6. A diagnostic, only if gate data shows students accept wrong "assumed" lists.

## Do not build
- a category picker or 8-knob settings
- a doubt loop or doubt bank
- a facts check or theory mode (for now)
- own-teacher mimicry
- videos over the length cap
- batch-rendering a series
- an up-front toolkit section
- teach-back prompts
- a series style sheet
- jokes, fake class questions, long-loop hooks
- a mandatory self-check
- another large style study
- an Alakh spec without evidence

## Falsifiers
- **Plan proposal:** the baseline line is edited in most plans, or the gate shows prerequisites were missing.
- **Personality:** "on" is longer with no score gain, and the user can't pick it blind.
- **Practice vs personality:** the practice arm wins far transfer, which means the PW effect was volume, not personality.
