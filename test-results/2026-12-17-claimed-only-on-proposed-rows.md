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

---

# Addendum: combined arm (17 December 2026)

**Arm:** register entry body, pair rules on every row, tool profile, and *claimed only* allowed on proposed rows. Spec `447fdcf`, branch `regrade/combined`.
- Verified by diff: grader input differs from regime 9 only by the pair-rules and profile blocks, and the instructions only by rule 5.
- 3 runs on all 70 rows, plus a suite gate. Measured cost: $0.44–0.55 per run and $0.18 for the suite. Running total: $7.99.

**Suite gate:** 66/69, 0 published wrong, 0 needless. Passes §5. It tests the pair rules and *claimed only* only, since suite rows have no profiles.

## All 70 rows (210 row-runs, measured)

| | Regime 9 | Parity | Profile | Combined |
|---|---|---|---|---|
| Sent to a person | **55** | 65 | 62 | 64 (22, 21, 21) |
| A/B disagree on outcome | 35 | 43 | **33** | 46 |
| — boundary risks | 24 | 29 | **23** | 28 |
| Published at ≥ explained | 54 | 41 | 47 | 45 |
| Published answers changing between runs | 1 | 4 | **0** | 3 |
| Publish-or-person flips | 20 | 25 | 23 | 23 |

| By row kind: sent to a person | Regime 9 | Parity | Profile | Claimed only | Combined |
|---|---|---|---|---|---|
| 40 pipeline-matched rows (/120) | **33** | 38 | **33** | 39 | 36 |
| 30 vendor-placed rows (/90) | **22** | 27 | 29 | — | 28 |

## Reading

- **The combination doesn't add up to the best of its parts.** It sends as many rows to a person as parity, and its outcome disagreement is the highest of any arm (46).
- **On pipeline rows it sits between *claimed only* (39) and regime 9 (33).** Graders answered *claimed only* 19 times. Uber ADR LLM02 went to a person in 3/3 runs: twice split *Code A* vs *claimed only*, once both said *claimed only* but one supporting sentence failed the check.
- **Keycard ASI07** published *Code A* in 3/3 runs. The maintainer's verdict is *wrong risk entry → ASI03*.
- **On review load, regime 9 is still lowest on this set.** Accuracy is decided by the review sheet, which now holds 52 rows: 2 Cequence pipeline rows the combined arm split on were added at the end.
