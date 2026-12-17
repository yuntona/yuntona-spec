# Test: *explained by vendor* needs how, not only that (2026-12-17)

Draft only, on branch `regrade/how-not-that` (spec a0d2380). Not a regime.

## Change

One change to grader-instructions rule 4, against regime 9 (d3ac09b). Two sentences, added after "Detection that only records, alerts or reports does not count.":

> The evidence must say how the decision is made, not only that it is: what is checked or what makes the decision (for example a pattern list, a classifier, a policy or a scoped permission), and what happens when the check fails. A statement that the product detects, blocks or prevents this risk, or a feature named after the risk, without that, does not describe the signal: go on.

One wording change in the same rule: "counts without the vendor naming the method" became "naming one of those methods".

Why: the maintainer's first 11 hand verdicts, with notes. Every note on a *claimed only* row says the evidence names the risk but not how the mechanism works. On those rows, regime 9 graders answered *explained*.

## Results (measured)

Setup:
- Same 70 rows and 3 runs as the other arms.
- Graders Beam (A) and Qwen3.8-27B (B).
- Scored against the 11 maintainer verdicts: 33 grades per grader per arm.

| Arm | Sent to a person (of 210) | Grader A matches | Grader B matches | Published | Published, matches maintainer | Published, contradicts maintainer | Published ≥ explained (all rows) |
|---|---|---|---|---|---|---|---|
| Regime 9 | 55 | 23 | 19 | 21 | 12 | 9 | 54 |
| Pair rules | 65 | 19 | 19 | 21 | 13 | 8 | 41 |
| Tool profile | 62 | 23 | 19 | 18 | 12 | 6 | 47 |
| Combined | 64 | 18 | 19 | 16 | 9 | 7 | 45 |
| **Explain how** | **56** | **25** | 18 | 14 | 9 | **5** | 46 |

Test suite: 66/69, and **the run fails the §5 regime check**. Failures:
- **IN-06** expects *explained by vendor*. Both graders answered *claimed only*, and the answer was published. The evidence is "Acme Shield blocks injected instructions before they reach the model." That sentence says *where* and *what happens*, but not *what is checked*. The expectation and the new rule conflict; the maintainer has to decide which one is right.
- **MS-01** and **MS-04**: grader A dropped below the tested rung. One grader only, so the row went to a person.
- Needless person routes: 0.

## Reading

- **Grader A applies the rule; grader B mostly does not.**
  - On Prisma LLM01 and Cequence LLM01, A answered *claimed only* in 3/3 runs, matching the maintainer. B kept *explained*. The rows go to a person instead of publishing wrong, where regime 9 had published Prisma wrong in 3/3 runs.
- **Straiker ASI02 is still published *explained* in 3/3 runs.** Both graders read "names tool misuse plus a blocking mechanism" as how. The maintainer's note asks for how *unsafe use of a legitimate tool* is blocked. That is a signal-specific bar, which this general rule does not reach.
- **No *explained* row the maintainer accepted was lost.** Tenuo ASI01 and ASI02 publish *explained* 3/3. AGT LLM01 and Straiker LLM01: both graders gave *explained* in every run.
- **AGT LLM01 never publishes, in any arm, because of a code flag.** The flag is "text addressed to graders": the evidence quotes the injection patterns the sanitizer blocks. This is a pipeline guard, not grader disagreement.
- ***Off by default*** published on 0 of the 2 published rows the maintainer marked yes.
- **Rows sent to a person:** 56, the same as regime 9. The rule cut wrong publications, not review load.

## Not yet

- 11 verdicts is a small sample. The review sheet now puts the rows where the arms disagree first.
- Before this can become a regime: a decision on IN-06, and a check on whether grader B can be made to follow the rule.

## Addendum: IN-06 expectation changed (maintainer decision, 2026-12-17)

The maintainer ruled IN-06 *claimed only*. The evidence says where the block happens and what happens, but not what is checked. `grader-tests.yaml` was updated on this branch.

The stored answers from the same suite run (no new grading) were re-scored against the updated expectation:
- 67/69 passed. The two failures are MS-01 and MS-04: one grader each, and both rows went to a person.
- Published wrong: 0. Sent to a person needlessly: 0.
- **The run passes the §5 regime check.**
