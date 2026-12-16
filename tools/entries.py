"""Grader input from risks/*.yaml + pairs/*.yaml (the entry/pair split), for a re-grade comparison.

DRAFT, comparison use only. tools/pipeline.py uses this only when YUNTONA_REGISTER_SOURCE=entries
(or tools/REGISTER_SOURCE says "entries"); the default stays signal-register.md.

The text sent to graders is exactly what tools/generate_grader_preview.py renders:
  - per entry: primary signal(s), does not clear, boundary, measurement condition, polarity note;
  - per pair: the fields in shown_to_graders, and only when the row has Proposed by (design decision 4).
Shared lines still come from signal-register.md: the split did not move them.
Overlap groups for routing come from pairs with relation shared-mechanism.
"""
import glob, os

import generate_grader_preview as G


def load(spec_dir):
    cwd = os.getcwd()
    os.chdir(spec_dir)
    try:
        risks, pairs = G.load_all()
    finally:
        os.chdir(cwd)
    entries = {}
    for rid, d in sorted(risks.items()):
        body = "\n".join(G.render_entry(d)[2:]).strip()  # drop the "## id title" heading and blank line
        pair_text, pair_text_absent = [], []
        for pid in d.get("pairs", []):
            if pid in pairs:
                block = G.render_pair_for(rid, pid, pairs[pid], True)
                pair_text += block
                # Rows without Proposed by: every field except the "only the other risk's test met"
                # line, whose Proposed-by-absent text the pair files mark inactive (not for graders).
                pair_text_absent += [l for l in block if not l.startswith("- Only the other risk's test met:")]
        entries[rid] = {
            "name": d["risk"]["title"],
            "body": body,
            "pairs_text": "\n".join(pair_text).strip(),
            "pairs_text_absent": "\n".join(pair_text_absent).strip(),
            "signals": [s["statement"] for s in d["primary_signals"]],
            "source": "entries",
        }
    shared_pairs = [p["pair"]["id"].split("|") for p in pairs.values()
                    if p["pair"].get("relation") == "shared-mechanism"]
    return entries, shared_pairs


def overlap_groups(shared_pairs):
    groups = {}
    for a, b in shared_pairs:
        group = frozenset({a, b} | groups.get(a, frozenset()) | groups.get(b, frozenset()))
        for m in group:
            groups[m] = frozenset(groups.get(m, frozenset()) | group)
    return groups
