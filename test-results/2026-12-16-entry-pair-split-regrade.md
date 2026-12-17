# Re-grade: entry/pair split against signal register 4, 16 December 2026

Draft test, not a regime. Nothing here changes spec v0.5.1 or regime 9.

**Question:** do the pair rules (`pairs/*.yaml`, the boundaries OWASP's own text draws between neighbouring risks) reduce grader disagreement, and so manual review, on real vendor evidence?

**Answer: on the grader test suite, yes; on real vendor evidence, no.**

- **Suite:** with the register unchanged and pair rules added, the graders scored 69/69. No regime 9 run did better than 68/69.
- **Real tools:** the same input sent more rows to a person (65 vs 55 of 210) and published fewer rows at *explained by vendor* or higher.

Hand review has not been done, so "fewer published" is not yet "more correct" or "less correct".

## Arms

All arms used the same rows, regime 9's graders (Beam A, Qwen3.8-27B B, via Opper), the same instructions (sha256 `27c5b69a…`) and a 32,768-token limit. Each ran 3 times on real tools with write=false. Nothing was written to Supabase.

| Arm | Spec | Grader input per entry |
|---|---|---|
| **Old** | `d3ac09b` (v0.5.1, register 4, live regime 9) | signal-register.md entry body |
| **Preview** (first try, confounded) | `49ef7a5` | `generate_grader_preview.py` render. It leaves out *Considered, not chosen* (14 entries), *Overlap* and *Read with this*. Pair rules appear only on rows with Proposed by. |
| **Parity** (the fair test) | `3732608` | The **same register entry body, byte for byte**, then the pair rules on **every** row. On rows without Proposed by, the pair files' "only the other risk's test met" line is left out, because the files mark that branch inactive. |

- **Routing:** overlap groups in both new arms add LLM02 and LLM09 (shared-mechanism pair) to the register's ASI02 and LLM03.
- **Rows:** 161 rows from 8 real tools (`yuntona-pipeline/data/tools/*.json`). 70 go to the graders: 30 vendor-mapped and 40 with Proposed by. The other 91 have no source text and code records them as *no evidence found*.
- **Measured spend:** $4.24 in total, summed from Opper's per-call cost.
  - Old: $0.38–0.40 per run
  - Preview: $0.44–0.46 per run
  - Parity: $0.45–0.50 per run
  - Suite gates: $0.14 (preview) and $0.17 (parity)

## Suite gate (1 run each)

| | Passed | Published wrong | Needless | §5 |
|---|---|---|---|---|
| Regime 9, old register (8 Dec, 3 runs) | 67, 67, 68 /69 | 0 | 1 each | passes |
| Preview | 63/69 | 0 | 2 | passes (at limit) |
| **Parity** | **69/69** | 0 | 0 | passes |

## Real tools (measured, 3 runs × 70 graded rows)

| | Old | Preview | Parity |
|---|---|---|---|
| Sent to a person, per run | 16, 18, 21 | 25, 18, 22 | 25, 18, 22 |
| Sent to a person, total /210 | **55** | 65 | **65** |
| — vendor-mapped rows /90 | 22 | 30 | 27 |
| — Proposed-by rows /120 | 33 | 35 | 38 |
| A/B disagree, any field | 40 | 50 | 51 |
| A/B disagree, outcome | 35 | 38 | 43 |
| — boundary risks*, outcome /108 | 24 | 24 | 29 |
| Published at ≥ explained | 54 | 41 | 41 |
| Published at ≥ explained in all 3 runs | 16 rows | 8 | 9 (all among the old 16) |
| Rows published with different answers between runs | 1 | 1 | 4 |
| Publish-or-person flips between runs | 20 | 22 | 25 |
| Maintainer's 5 decided rows, 15 row-runs | 13 match, 2 person | 15 match | 14 match, 1 person |

\* LLM01, LLM03, LLM07, LLM10, ASI01, ASI02, ASI07, ASI10. No arm ever published against the maintainer's 5 decisions.

The person count per run overlaps between arms (18 = 18, 21 vs 22). Only run 1 differs a lot (16 vs 25). Three runs cannot show that the increase is real. They do show that **no reduction appeared**.

## What the pair rules changed

- **Most common disagreements, parity:**
  - *explained* vs *explained [off by default]*: 8
  - *claimed only* vs *explained [off by default]*: 6
  - *Code A* vs *not covered*: 5
  - *Code A* vs *explained*: 5
  - *Code A* vs *explained [off by default]*: 4
- **Most common disagreements, old:**
  - *explained [off by default]* vs *wrong risk entry → LLM03*: 5
  - *explained* vs *explained [off by default]*: 4
  - *Code A* vs *not covered*: 4
- **Boundary splits fell; scrutiny splits rose.** Splits over which risk evidence belongs to (*wrong risk entry*) fell. Splits where one grader now questions whether the mechanism meets the signal at all rose: *Code A*, *not covered*, *claimed only*.
- **Example, Cequence ASI08** (published *explained* in 3/3 old runs; to a person in 3/3 parity runs). With the ASI04/06/07–ASI08 pair rules in view, one grader answers *Code A*: "the described mechanism protects against a non-responsive upstream and runaway loops, not fault propagation fanning out across agents". The other still answers *explained*. That may be the stricter grader being right, which is what the hand review is for.
- **The *off by default* mark is the largest single source of disagreement in every arm,** and pair rules do nothing for it. A mark-specific fix may cut more manual review than any boundary text.
- **Published answers that differ between old and parity:**
  - Keycard ASI07: *wrong risk entry → ASI03* (old) vs *Code A* (parity)
  - nono LLM06: *explained* vs *Code A*
  - Uber ADR LLM03: *Code A* vs *not covered*
  - Cequence LLM06 and Straiker ASI02: the *off by default* mark comes and goes

## Limits

- One grader pair. One suite run per new arm. Three real-tool runs per arm.
- Contamination: the register 4 wording for ASI01/ASI07/ASI10 came from 5 of these rows, and every arm carries it. No entry or pair file names any of the 8 tools.
- Hand review is not done. The blind sheet holds the 23 rows published at ≥ explained in any run of any arm.
- The preview arm is kept for the record only. It removed register content, so it does not test the hypothesis.

## Files

- Branch `regrade/entry-pair-split` (this repo):
  - `tools/entries.py` reads risks/ and pairs/.
  - `tools/pipeline.py` uses it when `YUNTONA_REGISTER_SOURCE=entries` (`YUNTONA_ENTRIES_RENDER=register-body` is the default, `preview` gives the first try). The default source is unchanged.
  - `tools/REGISTER_SOURCE` flips this branch's default.
  - `test_pipeline.py` passes with `YUNTONA_REGISTER_SOURCE=register`.
- `yuntona-pipeline`, branch `regrade/entry-pair-split`:
  - `data/regrade/all-tools.json`
  - `results/2026-12-16-entry-pair-regrade/`: every routed answer per arm and run, `comparison-*.json`, `compare.py`, both suite scores, and `blind-review-sheet.md`.
- Runs:
  - Suite: preview 49925864080, parity 49930652869
  - Old: 49926586295, 49928037254, 49928077450
  - Preview: 49926603982, 49928057765, 49928101958
  - Parity: 49930669801, 49930688606, 49930708114

---

# Addendum: tool profile test (17 December 2026)

**Question:** does giving graders a short, high-level description of what each tool is reduce manual review? The prompt was a review case where the evidence alone did not say what the tool was for.

**Answer: no reduction overall.** The profile made published answers the most stable of any arm, and it settled the Uber ADR pipeline-proposed rows. It also moved other vendor-mapped rows to a person. Net: 62 vs 55 of 210 to a person.

## Setup

- **Arm:** old register (signal-register.md, as at `d3ac09b`) plus a profile block, and nothing else. Spec `8729814`, branch `regrade/tool-profile`. Compared against the old arm's 3 runs above. Graders, instructions and rows were the same.
- **Profile:** the vendor's own one- to three-sentence self-description, verbatim, with a source label.
  - Open-source tools: the README at the pinned commit. Checked as a substring of that README.
  - Closed-source tools: the product page or docs home, retrieved 16 December 2026.
  - Shown above `Evidence:` as "context only, not evidence for any risk", and passed through `visible_text()`. grader-instructions.md is unchanged.
  - Profiles: `yuntona-pipeline` `data/regrade/tool-profiles.json`.
- **Verified:** with the profile block removed, the input is identical to the old arm's for all 70 rows. One exception: the ASI06 entry's issue link changed from `craftedbyfabio/` to `yuntona/` after the org move. That affects 3 rows, and the parity arm carries it too.
- **No suite gate:** the suite's vendors are invented, and writing profiles for them would break the verbatim rule.
- **Measured cost:** $0.39–0.42 per run, about the same as the old arm.

## Results (measured, 3 runs × 70 rows)

| | Old | Parity | Profile |
|---|---|---|---|
| Sent to a person, per run | 16, 18, 21 | 25, 18, 22 | 20, 23, 19 |
| Sent to a person, total /210 | **55** | 65 | **62** |
| — vendor-mapped /90 | 22 | 27 | 29 |
| — Proposed-by /120 | 33 | 38 | 33 |
| A/B disagree, any field | 40 | 51 | 43 |
| A/B disagree, outcome | 35 | 43 | **33** |
| — boundary risks, outcome /108 | 24 | 29 | 23 |
| Published at ≥ explained | 54 | 41 | 47 |
| Published at ≥ explained in all 3 runs | 16 | 9 | 11 |
| Rows published with different answers between runs | 1 | 4 | **0** |
| Publish-or-person flips | 20 | 22 | 23 |
| Supporting sentence not in evidence | 15 | 11 | 13 |
| Maintainer's 5 rows, 15 row-runs | 13 match, 2 person | 14, 1 | 14, 1 |

## Reading

- **Outcome disagreement didn't rise (33 vs 35), but rows to a person did (62 vs 55).** The extra person routes are mostly field-level splits (*off by default*, polarity) and one-grader check failures, spread across vendor-mapped rows. Per-run counts overlap (21 old vs 19–23), so three runs don't show the increase is real. They do show no reduction.
- **Graders did not quote the profile.** Supporting-sentence failures were 13 vs 15.
- **Where it helped, it was the case you described.** Uber ADR's pipeline-proposed rows settled:
  - ASI02 went from 2/3 runs to a person to 0/3, published *Code A* each time.
  - LLM03 went from 2/3 to 1/3.
  - Agent Governance Toolkit ASI08 and nono LLM03 also stopped going to a person.
- **Where it hurt:** with the profile in view, one grader started questioning rows the old arm published:
  - Uber ADR LLM01: 1/3 to a person → 3/3
  - Tenuo LLM01: 0/3 → 2/3
  - Tenuo ASI03: 0/3 → 2/3
  - AGT ASI02: 0/3 → 2/3
  - Straiker ASI02: 0/3 → 2/3
  
  Hand review would show whether that's the profile adding signal or adding anchoring.
