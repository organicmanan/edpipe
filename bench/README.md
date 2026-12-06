# bench: the blind exam benchmark

Does studying from an edpipe video let you solve questions you have not seen, and how long did it
take compared with studying from plain text? Protocol, pass bar and results log:
[`references/benchmark.md`](../references/benchmark.md).

```
bench/
  score.py                      scorer (Python stdlib only; Windows, macOS, Linux)
  tut15/variants.md             the unseen questions: hand this to the test-taker
  tut15/variants_solution.py    exact key, every answer asserted: never show to the test-taker
```

```bash
python bench/tut15/variants_solution.py        # check the key and print it (graders only)
python bench/score.py bench/tut15 --template   # blank answer file
python bench/score.py bench/tut15 answers.txt  # score, per-skill and near/far breakdown, results row
python bench/score.py bench/tut15 answers.txt --only=q1,q3,q5   # one crossover half
python bench/score.py bench/tut15 --selftest   # key -> 100%, decimals -> 100%, one wrong -> flagged
```

Answer file: `id = answer` per line, or a JSON object. Fractions are compared exactly; a decimal must
be right to its last typed digit and have 3+ places unless it is exact (`0.5` for 1/2 is fine,
`0.33` for 1/3 is not). A missing answer counts as wrong. Optional `arm`, `who`, `minutes`,
`release` lines are copied into the results row. Add `--no-key` to hide the right answers when the
same person will be tested again.

New sheet: `bench/<sheet>/variants.md` + `variants_solution.py` exposing
`KEY = {id: dict(skill, transfer, type, value)}` with `type` in `frac | int | vec | yn | set`.
