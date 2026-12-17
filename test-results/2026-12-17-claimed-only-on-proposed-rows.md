# Draft test: *claimed only* on rows Yuntona mapped, 17 December 2026

Draft, not a regime. Based on regime 9 (`d3ac09b`). Branch `regrade/claimed-only` (`3c757c5`).

## Why

In the blind review, the maintainer judged Uber ADR LLM02 to be *claimed only*. The pipeline proposed the row, but the vendor's own text names the risk (data exfiltration as a use case) without describing the signal. The spec rules that answer out on any row with Proposed by in three places: grader-instructions rule 5, spec §151, and `check_answer()`. So no grader could give the correct answer.

## Change

- **Rule 5 (grader-instructions.md)** now allows *claimed only* when Proposed by is present, but only where the vendor's own text in the evidence names the risk or says the product addresses it. "Yuntona's match alone is not a claim."
- **`check_answer()`** no longer rejects *claimed only* on proposed rows. *Code B* is still rejected there.
- That is the only difference in the graders' instructions; the instructions hash changes. Spec §151 and the §11 checks list are not edited. Proposed text for both is below.

## Runs

- **Suite gate:** 1 run, 67/69, 0 published wrong, 1 needless (PS-02). Passes §5. None of the suite's 4 Proposed-by cases tests this rule.
- **Real rows:** the 40 pipeline-matched rows, 3 runs. Compared with the regime 9 arm's 3 runs on the same rows. Graders, instructions and evidence are the same apart from rule 5.
- **Measured cost:** $0.79 for the 3 runs plus $0.12 for the suite. Running total for all tests: $6.35.

## Results (measured, 40 rows × 3 runs = 120 row-runs)

| | Regime 9 | Claimed only allowed |
|---|---|---|
| Sent to a person | 33 (10, 9, 14) | 39 (15, 11, 13) |
| A/B disagree on outcome | 27 | 31 |
| *claimed only* answers | 0 | 26 |
| *Code A* answers | 122 | 106 |
| *wrong risk entry* answers | 23 | 14 |
| Published *claimed only* | 0 | 5 |
| Published at ≥ explained | 34 | 33 |
| Publish-or-person flips | 12 | 19 |

**The maintainer's motivating row, Uber ADR LLM02:**
- Regime 9 published *Code A* in 3/3 runs, unanimously. Against the maintainer's verdict, that is a wrong answer published with confidence.
- With the change, Beam still answers *Code A*; Qwen answers *claimed only* in 3/3 runs. So the row goes to a person in 3/3 runs.

## Reading

- **The splits weren't forced the way we thought.** Under regime 9, graders split *Code A* vs *explained* on only 3 of 120 row-runs. They mostly agreed on *Code A*. Where the vendor named the risk, that was a confident wrong answer, not a split.
- **Allowing *claimed only* turns some confident wrong publications into person routes.** One grader, mostly Qwen, now gives the answer the maintainer gave; Beam keeps answering *Code A*.
  - That raises reviews (33 → 39), but removes publications the maintainer disagrees with.
  - Whether that's a net gain depends on how many regime 9 *Code A* publications the maintainer marks *claimed only*. The review sheet now covers them.
- ***wrong risk entry* answers fell (23 → 14).** Some evidence that names the risk now reads as *claimed only* rather than being sent to another entry.

## Proposed spec text if adopted

- **§151:** "…*claimed only* is not a possible outcome" → "…the vendor has claimed nothing about this risk, unless its own text in the evidence names the risk or says the product addresses it; then the outcome can be *claimed only*."
- **§11 checks:** "*Claimed only* and *Code B* appear only when Proposed by was not given" → "*Code B* appears only when Proposed by was not given."

## Files

- Answers: `yuntona-pipeline` `results/2026-12-16-entry-pair-regrade/claimed-run{1,2,3}.routed.jsonl`, plus `suite-claimed-score.txt`.
- Runs: suite 50130917402; grading 50129674138, 50129974116, 50131279963.
