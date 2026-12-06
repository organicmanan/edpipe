# Woo decomposition rules (v1, from 10 cards: S1–S5, T1–T5)
These are storyboard instructions for making hard-looking maths easy. They come from the cards in `cards/`. Each is written as "when X, do Y", with its evidence count out of 10. Classroom behaviour is deliberately excluded.

## Plan the decomposition before writing a single scene
1. **List what the learner already owns that has the same structure as the target.** Pick ONE anchor, in this order of preference:
   - **Proof or derivation:** the definition or formula already in use (T1 first principles, T2 index form, S2 rise/run, T3 the P(A|B) definition).
   - **New meaning for known symbols:** a sibling formula with the same shape (S3 the cosine rule's two forms).
   - **New idea:** an everyday quantity with felt meaning (S1 km/h, S4 "1 in 100", T4 money).
   - **Exam problem:** the meaning of the letters plus the learner's own earlier answers (S5, T5).

   Every one of the 10 videos starts from an owned thing (10/10). None starts from a definition of the new thing.
2. **Find the crux:** the one step that no known law performs. It may be an inserted term, a choice, an interpretation or a structural decision. Examples:
   - T1: add and subtract u(x+h)v(x)
   - S2: why cancelling h is legal
   - S5: choosing 3a + 18b = 13
   - T3: which tree stage goes first
   - S3: the same equation asks "how long?"
   - S4: look only inside the positives
   - T4: the gains shrink, so the value levels off
   - S1: ×3.6 = ×3600 ÷ 1000

   Give it 15–40% of the running time (10/10). Every other step is routine and gets one beat each, labelled as easy or known (9/10).
3. **Write the sub-goal chain:** 4–7 steps, each changing ONE thing (10/10). If a step has a known shortcut, split it into its single changes, then show the shortcut emerging (S1 ×3.6).
4. **Decide what to defer:**
   - The topic name, notation and general form come after the concrete cases (S1, S4, T4).
   - The reason for a trick comes after the payoff makes it visible (T1).
   - The meaning of an exam answer comes at the end (S5).
   - The harder part waits until the method has been checked on the easier one (T3).

   Deferral is present in 10/10.

## Make the hard step easy
5. **Shrink to the smallest clean instance first:**
   - $1 at 100% (T4)
   - 32 = 2⁵ (S3)
   - 1000 people (S4)
   - x² (S2)
   - a part whose answer is already given (T3 (a))
   - a product already expanded (T1)

   Clean means whole numbers and no calculator; one quantity varies at a time. Seen in 8/10.
6. **Swap to a form where the difficulty disappears:**
   - percentages → counts of people (S4)
   - a limit → a list of concrete cases with the gain shown (T4)
   - letters → named roles: S, r, t; "a time", "another time" (S3, S5)
   - a symbolic limit → a picture of a line with a hole (S2)
   - "given" → a box or branch you are standing in (S4, T3)
   - log form → index form, where a known law works (T2)
   - a vague criterion → two concrete tests (T5)

   Seen in 10/10. When a probability or rate is the obstacle, swap to counts.
7. **Before an ugly or illegal-looking step:**
   - Say it will look worse before it gets better.
   - Show a trusted parallel trick: T1 rationalising and completing the square, S2 an old limit with the same 0/0 shape.
   - Then do it.

   Seen in 3/10, always at a proof crux.
8. **Give the crux a plain reason, not insight.** For example: "choose convenient values", "it's adding zero", "you're standing in this box". Restate it in two or three representations (S3 ×3, T2 symbols, story and numbers). Seen in 7/10.
9. **State the target form before manipulating** ("I want Ce^(k·something)", "get rid of the lone h", "x in another base"). Exception: for an inserted-term trick, hold the reason back and let the factorised form reveal it (T1). Seen in 6/10.
10. **Argue every simplification aloud, in one line:**
    - $5 earns five $1s' interest, so study $1 (T4).
    - No counts, so use a tree, not a Venn (T3).
    - Find, not prove, so skip the nature test (T5).

    Seen in 5/10.
11. **If the topic word has a misleading everyday meaning, break it first with an absurd counterexample:** "exponential = fast" vs x^2000000 (T4); "a time is not a speed" (S1); "95% accurate sounds good" (S4). Seen in 3/3 eligible.

## Order and pace
12. **Representation order:**
    - **New idea:** story → numbers → words → picture. Symbols come late or never (S1, S4).
    - **Proof, exam or known symbols:** symbols → word labels on the symbols → small numbers → graph or story LAST, as the meaning check (S3, S5, T1, T2, T5).
13. **Step size:** 1–2 written lines per minute of working, and ~3 per minute only for pure rearrangement (T2). Never two changes in one line.
14. **Check against something already known, immediately after each result:**
    - a known answer: the T1 expansion, T3's 3%
    - a bracket: T2 between 3 and 4, S5 between 10 and 100
    - a felt magnitude: S1 "just over 10 m each second"

    Seen in 8/10.
15. **Then say what it means in plain words:**
    - S1: a school-zone speed
    - S5: two points fix a third
    - T2: a "short time"
    - T4: decay and cooling

    Seen in 8/10. End on that meaning or the next question, never on a recap list.

## How to predict a decomposition (for testing this file)
Given the problem as posed and its place in the series, use rule 1 for the anchor, rule 2 for the crux and rule 3 for the chain. Then use rule 5 for the simpler case, rule 6 for the swap, rule 4 for what is deferred, and rules 12–13 for the representation order and step size.
