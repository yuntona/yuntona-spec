# Re-grade: entry/pair split against signal register 4, 16 December 2026

Draft test, not a regime. Nothing here changes spec v0.5.1 or regime 9.

**Question:** do the per-risk entries (`risks/*.yaml`) and per-pair rules (`pairs/*.yaml`) on `draft/entry-pair-split` reduce grader disagreement at risk boundaries on real vendor evidence?

**Answer: no, not on this set.** Disagreement went up slightly. At outcome level on boundary risks it was unchanged. The new arm sent more rows to a person and published fewer rows at *explained by vendor* or higher. Hand review has not been done yet, so "fewer" is not the same as "more correct".

## Setup

| | Old arm | New arm |
|---|---|---|
| Spec | `d3ac09b` (v0.5.1, register 4, the live regime 9 commit) | `49ef7a5` (`regrade/entry-pair-split`, on top of `c89eb65`) |
| Grader input per entry | signal-register.md entry body | `generate_grader_preview.py` render of `shown_to_graders`. Pair rules appear only on rows with Proposed by (design decision 4). |
| Overlap groups (routing) | register Overlap notes: ASI02 and LLM03 | shared-mechanism pairs: ASI02 and LLM03, LLM02 and LLM09 |

- **Graders and instructions:** both arms used regime 9's graders, Beam A and Qwen3.8-27B B via Opper. Instructions are the same in both (sha256 `27c5b69a…`), with a 32,768-token limit.
- **Rows:** 161 rows from 8 real tools (`yuntona-pipeline/data/tools/*.json`). 70 go to the graders. The other 91 have no source text and code records them as *no evidence found*. Of the 70, 40 carry Proposed by.
- **Runs:** 3 per arm, with `grade-tool.yml` and write=false. Nothing was written to Supabase.
- **Measured cost:** $2.67 total, summed from Opper's per-call cost.
  - Old arm: $0.38–0.40 per run.
  - New arm: $0.44–0.46 per run, about +15%, even though its grader input is 1.9× the characters (14.3k vs 7.5k average).
  - Suite gate: $0.14.

## Suite gate (new arm, 1 run)

63/69 passed, 0 published wrong, 2 sent to a person needlessly (the limit is 2). **This passes §5, but only just.** Regime 9 on the old register scored 67–68/69 over 3 runs.

## Results (measured, 3 runs × 70 graded rows per arm)

| | Old | New |
|---|---|---|
| A/B disagree (any field) | 40 / 210 | 50 / 210 |
| A/B disagree on outcome | 35 / 210 | 38 / 210 |
| — boundary risks* (any field) | 28 / 108 | 31 / 108 |
| — boundary risks* (outcome) | 24 / 108 | 24 / 108 |
| Mark/polarity-only disagreements | 5 | 12 |
| Disagree, rows with Proposed by (pair rules shown in new arm) | 28 / 120 | 29 / 120 |
| Disagree, vendor-mapped rows (no pair rules in either arm) | 12 / 90 | 21 / 90 |
| Sent to a person | 55 | 65 |
| Published at ≥ explained, per run | 18, 19, 17 | 13, 14, 14 |
| Published at ≥ explained in all 3 runs | 16 rows | 8 rows (all among the old 16) |
| Rows published with different answers between runs | 1 | 1 |
| Publish-or-person flips between runs | 20 | 22 |
| *wrong risk entry* answers | 23 | 20 |
| Maintainer's 5 decided rows (15 row-runs) | 13 match, 2 to a person, 0 contradict | 15 match |

\* LLM01, LLM03, LLM07, LLM10, ASI01, ASI02, ASI07, ASI10.

Disagreement per run: old 12, 12, 16; new 21, 14, 15. The run-to-run spread is about as large as the gap between arms. Three runs cannot separate a small effect from noise. They do rule out a large drop.

## Reading

1. **Pair rules made no measurable difference where they were shown.** On Proposed-by rows, disagreement was 28 vs 29.
2. **The rise is on vendor-mapped rows, which see no pair rules (12 → 21).** What changed for them is the entry text. `render_entry` leaves out *read with this*, *considered not chosen* and *overlap*, which the old body carried, and the wording differs. Most of the extra disagreement is about the *off by default* mark, or *not covered (vendor states)* against *claimed only*. It is mostly not about the rung.
3. **The 8 rows that dropped out of the stable ≥ explained set mostly went to a person rather than being downgraded.**
   - Mark disagreement: ASI02 Straiker, LLM06 Cequence.
   - Supporting sentence failed the check in all 3 runs: ASI03 Tenuo.
   - Single-run person routes: AGT ASI02 and LLM03, nono ASI04, Cequence ASI08, Straiker LLM02.
4. **Two rows published different answers between arms:**
   - Keycard ASI07: *wrong risk entry → ASI03* (old) vs *Code A* (new).
   - Straiker LLM01: *explained [off by default]* (old) vs *explained* (new).
5. **One boundary row improved:** Prisma LLM10 split in 3/3 old runs and 1/3 new runs. When it published, it published *wrong risk entry → LLM03*.

## Confounds and limits

- **Two changes in one arm.** The new arm changes both the entry text and adds pair rules on Proposed-by rows. Point 2 suggests the entry text drives the result, but an ablation is needed to show it: the old register body plus pair rules.
- **Routing changed too.** LLM02 and LLM09 now count as the same mechanism when grader entries are compared. No row in this set triggered it.
- **Contamination.** The register 4 wording for ASI01/ASI07/ASI10 came from 5 of these rows, and both arms carry it. No entry or pair file names any of the 8 tools.
- **One grader pair, one suite run, three real-tool runs.** Hand review is not done. "Still matches my own review" is untested beyond the 5 decided rows.

## Files

- Branch `regrade/entry-pair-split` (this repo):
  - `tools/entries.py` builds grader input from risks/ and pairs/.
  - `tools/pipeline.py` uses it behind `YUNTONA_REGISTER_SOURCE`, default unchanged.
  - `tools/REGISTER_SOURCE` flips this branch's default to the entries.
  - `test_pipeline.py` passes with `YUNTONA_REGISTER_SOURCE=register`. It asserts the old register's text shape, so it fails on this branch's default by design.
- `yuntona-pipeline`, branch `regrade/entry-pair-split`:
  - `data/regrade/all-tools.json` holds the 8 tools in one file, with the tool slug in case_label.
  - `results/2026-12-16-entry-pair-regrade/` holds every routed answer, `comparison.json` and `compare.py`, plus `blind-review-sheet.md`: the 22 rows published at ≥ explained in any run of either arm, shuffled, with no arm shown.
- Runs:
  - suite 49925864080
  - old arm 49926586295, 49928037254, 49928077450
  - new arm 49926603982, 49928057765, 49928101958
