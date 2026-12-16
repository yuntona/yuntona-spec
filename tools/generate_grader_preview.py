"""Preview the grader-facing text the new risks/*.yaml + pairs/*.yaml would produce.

PREVIEW ONLY. Not wired to tools/pipeline.py's grader_input(), signal-register.md, or
anything that grades. Exists so the diff from the entry/pair split can be read as grader
input, not just as YAML.

Entry-level fields shown mirror grader-instructions.md's "What you are given" list
(primary signal, does not clear, boundary, measurement condition, polarity note) --
NOT considered_not_chosen, overlap or read_with, none of which that list names, even
though the live
tools/pipeline.py:grader_input() currently leaks all of them by dumping the whole register
entry body. That gap between documented and actual grader input already exists in the live
system; this preview doesn't inherit it or try to fix it -- flagging it is as far as this
tool goes.

Pair-level content is filtered through `shown_to_graders`, and a pair's `rule`,
`decision_test` and `when_tests_met` are shown ONLY for the Proposed-by-present case, per
design decision 4 -- the Proposed-by-absent branch never reaches generated grader text
regardless of `shown_to_graders`, which is why it's omitted below rather than printed and
marked inactive.

Usage:
  python3 tools/generate_grader_preview.py LLM01:2026 LLM03:2026 > tools/preview/LLM01-LLM03.preview.md
"""
import glob
import sys

import yaml


def load_all():
    risks, pairs = {}, {}
    for path in glob.glob("risks/*.yaml"):
        d = yaml.safe_load(open(path))
        risks[d["risk"]["id"]] = d
    for path in glob.glob("pairs/*.yaml"):
        d = yaml.safe_load(open(path))
        pairs[d["pair"]["id"]] = d
    return risks, pairs


def render_entry(d):
    out = [f"## {d['risk']['id']} {d['risk']['title']}", ""]
    out += ["**Primary signal.**"]
    for sig in d["primary_signals"]:
        out += [sig["statement"], ""]
    dnc = d.get("does_not_clear")
    if dnc:
        out += ["**Does not clear.**", dnc["statement"], ""]
    boundary = d.get("boundary")
    if boundary:
        out += ["**Boundary.**", boundary["statement"], ""]
    mc = d.get("measurement_condition")
    if mc:
        out += ["**Measurement condition.**", mc["statement"], ""]
    polarity = d.get("polarity")
    if polarity:
        out += ["**Polarity note.**", polarity["statement"], ""]
    return out


def render_pair_for(risk_id, pair_id, pdata, proposed_by):
    other = [r for r in pair_id.split("|") if r != risk_id][0]
    out = [f"### Pair rule with {other} ({pair_id})", ""]
    if not proposed_by:
        out += ["*(Proposed by absent on this row -- the pair rule below is not sent to "
                "the grader; it stays inactive until a regime change. See "
                "when_tests_met.only_other_rows_test.proposed_by_absent.)*", ""]
        return out
    pair = pdata["pair"]
    shown = set(pair["shown_to_graders"])
    if "rule" in shown:
        out += ["**Rule.**", pair["rule"], ""]
    if "decision_test" in shown:
        out += ["**Decision test.**"]
        for t in pair["decision_test"]:
            out += [f"- {t['id']} ({t['risk']}): {t['question']}"]
        out += [""]
    if "when_tests_met" in shown:
        wtm = pair["when_tests_met"]
        out += ["**When tests are met.**",
                f"- Both met: {wtm['both']}",
                f"- Only this row's test met: {wtm['only_this_rows_test']}",
                f"- Only the other risk's test met: {wtm['only_other_rows_test']['proposed_by_present']}",
                f"- Neither met: {wtm['neither']}", ""]
    if "examples" in shown:
        ex = pair["examples"]
        out += ["**Examples (illustrations only -- never citable as evidence).**"]
        # Keys are derived generically, not hardcoded to a fixed set, so this renders
        # both a distinct-mechanisms pair's "<code>_only"/"both" shape (llm01_only,
        # asi02_only, both, ...) and a shared-mechanism pair with no legitimate
        # narrower split (just "shared") without assuming either shape in advance.
        code_to_side = {s.split(":")[0].lower(): s for s in pair_id.split("|")}
        for key, val in ex.items():
            if key == "note":
                continue
            if key == "both":
                label = "Both"
            elif key == "shared":
                label = "Shared (clears both rows from one quote)"
            elif key.endswith("_only") and key[: -len("_only")] in code_to_side:
                label = f"{code_to_side[key[:-len('_only')]]} only"
            else:
                label = key.replace("_", " ").capitalize()
            out.append(f"- {label}: \"{val['quote']}\" -- {val['why']}")
        out.append("")
    return out


def main():
    risk_ids = sys.argv[1:]
    if not risk_ids:
        sys.exit("usage: generate_grader_preview.py <risk_id> [<risk_id> ...]")
    risks, pairs = load_all()
    for proposed_by in (True, False):
        print(f"# Preview -- Proposed by {'present' if proposed_by else 'absent'}")
        print()
        for rid in risk_ids:
            if rid not in risks:
                sys.exit(f"no risks/*.yaml entry for {rid}")
            print("\n".join(render_entry(risks[rid])))
            for pair_id in risks[rid].get("pairs", []):
                if pair_id in pairs:
                    print("\n".join(render_pair_for(rid, pair_id, pairs[pair_id], proposed_by)))
        print("\n---\n")


if __name__ == "__main__":
    main()
