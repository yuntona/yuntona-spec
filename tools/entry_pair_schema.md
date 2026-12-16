# risks/*.yaml and pairs/*.yaml — draft schema (v0.3)

Status: draft. All ten LLM Top 10 2026 entries are built (LLM01-LLM10). ASI entries are being
built next, iterating ASI01 to ASI10, LLM↔ASI pairs sourced from the LLM repo's own
`Appendix_A_Related_Framework_Mappings.md` (not the outdated Agentic-repo appendix -- see
below), ASI-internal pairs from each ASI risk's own upstream text. Not wired to anything that
grades.

## Decisions made on the three items the brief left open

- **Overlap's home: pair files**, as a new relation type (`shared-mechanism`, alongside
  `distinct-mechanisms-can-co-occur`). An overlap mark names another risk by number, same
  as `read_with` — cross-risk content belongs in a pair file, written once and referenced
  from both sides, not duplicated per entry. See the `overlap[]` row below — the pilot's
  first instance (LLM03 ↔ ASI02) is now built as `pairs/ASI02-LLM03.yaml`, once
  `risks/ASI02-2026.yaml` existed to reference it from both sides.
- **Commit snippets, not full upstream text.** The cited items are already preserved inline
  in `risks/*.yaml`; that *is* the provenance record. `tools/check_entries.py` verifies
  every `source_text` against upstream fetched fresh at the pinned sha (via
  `tools/extract_owasp.py`), not against a locally committed mirror — checking against the
  canonical source is the stronger anchor, and a committed copy would let drift between it
  and the real upstream text go unnoticed. `tools/extract_owasp.py`'s fetch cache
  (`.cache/upstream/`) stays local and gitignored; it's a speed convenience, not a record.
- **`proposed_by_absent` generator behavior: confirmed as built.** The pair rule's text
  (`rule`, `decision_test`, `when_tests_met`) is never emitted for a Proposed-by-absent row;
  `tools/generate_grader_preview.py` prints an inactive-marker line in its place instead.
  This matches design decision 4 exactly — kept in the YAML, left out of generated text —
  and needed no new field or format once confirmed.

## `risks/<ID>.yaml` — record_type: risk-entry

One master entry per risk. Supersedes, for this risk, the corresponding `###` section of
`signal-register.md` — but `signal-register.md` itself is untouched in this pilot; this is
a parallel draft.

| Field | Source | Notes |
| --- | --- | --- |
| `risk.id` | upstream H2 heading, normalized | `LLM01:2026`, always `:2026` even for ASI, matching the register's own convention (upstream ASI headings omit the year) |
| `risk.title` | upstream H2 heading | |
| `scope` | upstream `### Description`, verbatim | `source_ref` is `<ID>.description`; the register doesn't cite Description by number, so there's no per-item ordinal here |
| `primary_signals[]` | register `**Primary signal.**` bullet | `statement` is the register's own synthesis, copied verbatim *from the register*, not from upstream — it is not itself OWASP text. `cites[]` holds the upstream items the statement draws on (register's `**Cites.**` bullet), each with its own verbatim upstream `source_text`. **This is wider than the brief's draft schema**, which gave `primary_signals[]` a single flat `source_ref`/`source_text` pair; real entries cite more than one upstream item (LLM01 cites three), so a list-of-cites was needed to keep every `source_text` verbatim against its own specific citation rather than collapsing three into one. Flagging this as a deviation to confirm, not a unilateral change. The list already
handled a register "Second primary signal" bullet (LLM09 -- "a quote describing
either signal reaches On-signal") as a second list entry, with its own
`register_source_ref`/`cites[]`, no schema change needed. |
| `does_not_clear` | register `**Does not clear.**` bullet | One verbatim statement, copied from the register as a whole (it is register prose referencing several PM items inline, not a clean list of separate clauses). `examples[]` is left empty for both pilot risks — the register has no approved illustrative quotes for either, and inventing some would mean authoring new content rather than extracting it. Flagged as an open gap, not filled. |
| `boundary` | register `**Boundary.**` bullet | **Not in the brief's draft schema at all.** Added because `grader-instructions.md`'s "What you are given" explicitly lists Boundary as shown to graders, and the existing `tools/pipeline.py` dumps the whole register entry body — Boundary included — into `grader_input()` today. Dropping it would silently narrow what graders see relative to the current system. |
| `measurement_condition` | register `**Measurement condition.**` bullet, when present | LLM01 has one; LLM03 doesn't. Optional field. Also not in the brief's draft schema; same rationale as `boundary`. |
| `considered_not_chosen` | register `**Considered, not chosen.**` bullet, when present | LLM03 has one; LLM01 doesn't. Optional. Not in the brief's draft schema. |
| `polarity` | register `**Polarity.**` bullet, when present | LLM02 has one (first entry built that does). Optional. Not in the brief's draft schema, but unlike `considered_not_chosen`/`overlap`/`read_with` it is *not* an excluded field — `grader-instructions.md` line 104 lists "polarity note" explicitly in "What you are given," and it gates the aggravates/mitigates split and the off-by-default/only-in-some-deployments marks downstream. `tools/check_entries.py`'s `BULLET_RE` and `tools/generate_grader_preview.py`'s `render_entry()` both handle it now. |
| `overlap[]` | register `**Overlap.**` bullet, when present | Decided home is a pair file (see above). First instance (`LLM03:2026 ↔ ASI02:2026 PM4`) is built: `pairs/ASI02-LLM03.yaml`, `relation: "shared-mechanism"`, recorded with `home: "pair file"`/`pair_id` on both entries' own `overlap[]` fields. |
| `pairs[]` | derived | Only pairs whose *other* risk also has an entry file in this pilot, and only where a real cross-reference was found in the register and/or upstream text for both sides — not fabricating pair ids to files that aren't there, and not assuming a pair exists just because both entries happen to be built. (An earlier draft of this row and of a comment in `risks/LLM01-2026.yaml` wrongly claimed an LLM01 ↔ LLM02 cross-reference; checked again once LLM02's entry was built — neither risk's register text nor upstream text names the other. No such pair. Corrected.) |
| `provenance` | — | `{authored_by: "Yuntona", status: "draft", reviewed_at: null, tested_in_regime: null}` |
| `read_with` | register `**Read with this.**` bullet, when present | **Not in the brief's draft schema or design decisions at all.** LLM01 has one, pointing at LLM03 — this is exactly pair-file material (design decision says cross-entry framing belongs in the pair's `rule`), so it is *not* duplicated into this field; it's folded into `pairs/LLM01-LLM03.yaml`'s `rule` instead, and recorded here as a one-line pointer so the register text isn't silently dropped from the entry either. |

## `pairs/<A>-<B>.yaml` — record_type: risk-pair

Matches the brief's draft schema as given, field-for-field. No additions were needed here —
the pair file already had room for a `rule`, `decision_test`, `when_tests_met`, `examples`,
and `shown_to_graders`.

`shown_to_graders` lists which of this file's *own* top-level keys reach grader-facing text;
`proposed_by_absent` is kept in the YAML but is never included in generated text regardless
of `shown_to_graders`, per design decision 4.

### Open gaps found, not resolved

- **`SL-*` citations don't resolve.** The register's `does_not_clear` lines cite ids like
  `SL-HITL` (LLM01) and `SL-ENC` (LLM02) that aren't sections of the risk's own upstream
  file — checked directly, no match. Presumably a cross-document "Safeguard Library" that
  lives elsewhere in the LLM Top 10 repo (not located). `statement` text still carries these
  ids verbatim since it's copied whole from the register; `cites[]` only lists what actually
  resolves. Not fixed; flagged in both entries.
- **The Agentic Top 10's own cross-references use the *2025* LLM numbering, not 2026.**
  ASI03's and ASI10's upstream text (pinned sha `85444f0d5c90100d36a4b78091c7a393af838076`)
  name `LLM01:2025`, `LLM02:2025`, `LLM06:2025` — but `LLM06:2025` (Excessive Agency) is
  `LLM03:2026` in our pinned LLM repo; the 2025→2026 edition renumbered it. Any cross-
  framework pair built from ASI text has to translate the edition first, or it will silently
  cite the wrong 2026 risk. Not yet an issue for any pair built so far since none cross into
  ASI by number; will be the moment one does.

### Pair relation types (so far)

- `distinct-mechanisms-can-co-occur` — each risk's own signal must be independently
  present; a quote naming one doesn't imply the other. Used by every pair but two:
  LLM01-LLM02, LLM01-LLM03, LLM01-LLM05, LLM01-LLM09, LLM01-LLM10, LLM02-LLM08,
  LLM03-LLM08, LLM03-LLM10, LLM04-LLM05, LLM04-LLM07, LLM05-LLM09, LLM07-LLM10,
  ASI01-LLM01, ASI01-LLM03.
- `shared-mechanism` — the same control legitimately satisfies both entries' signals;
  a quote for one counts as a quote for either, per grader-instructions.md rule 2
  ("code proposes both"). First instantiated by `pairs/LLM02-LLM09.yaml`, built from
  LLM02's own upstream text ("Mechanisms are owned by LLM09:2026... This entry owns
  the regulatory consequence"), *not* from a register "Overlap" bullet -- LLM02's
  register entry has no Overlap line. Classifying this one as shared-mechanism rather
  than distinct-mechanisms was a judgment call, flagged as such where it's built.
  Second instance, `pairs/ASI02-LLM03.yaml`: this one *is* a genuine register
  "Overlap" mark, symmetric on both entries (`LLM03:2026 overlap` names ASI02:2026
  PM4; `ASI02:2026 overlap` names LLM03:2026 PM7). Unlike LLM02-LLM09, there's no
  legitimate narrower framing here that clears one risk but not the other -- the
  register calls them "the same mechanism" outright -- so its `examples` has a
  single `shared` key instead of a `<code>_only`/`both` pair.
  `generate_grader_preview.py`'s `render_pair_for()` was generalized to render
  either shape (it previously assumed every pair had exactly two `<code>_only` keys
  plus `both`, derived from `pair_id`, and crashed on `shared`).

### Retrofit gap: pair-file quotes weren't checked by code -- now closed

Every pair's `rule`/`decision_test` quotes a short upstream fragment inline, in prose,
to ground the pair -- but `check_entries.py`'s verbatim check only ever fires on a
`*source_ref`/`*source_text` pair, and no pair file had one before the LLM Top 10 pass.
That meant the four pairs built first (`LLM01-LLM03`, `LLM01-LLM10`, `LLM03-LLM10`,
`LLM07-LLM10`) had hand-typed OWASP quotes in their `rule` text that were never
checked by code -- a real gap against the hard rule that source text must be
extracted and checked by code, never typed by a model. Retrofitted (2026-12-16):
`LLM01-LLM10`, `LLM03-LLM10`, `LLM07-LLM10` each got a `cites[]` list for the quotes
their `rule` already used. `LLM01-LLM03` got no `cites[]` -- checked, and its `rule`
never quotes OWASP text in quotation marks; its actual grounding already lives in,
and is already checked against, `risks/LLM01-2026.yaml`'s own `read_with` field.

Pair files have no single `risk.upstream_sha` the way entries do, so
`check_verbatim()`'s sha lookup (which only ever read `d["risk"]["upstream_sha"]`)
crashed on a pair's `cites[]` until fixed to also accept a per-cite `upstream_sha`
override -- the same mechanism already used for LLM03's cross-repo ASI02 cite. Every
pair-file `cites[]` entry needs its own explicit `upstream_sha`; there's no entry-level
default to fall back to.
