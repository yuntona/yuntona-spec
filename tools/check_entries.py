"""Check risks/*.yaml and pairs/*.yaml against the draft schema (tools/entry_pair_schema.md).

Checks, in order:
  1. Schema shape -- required fields present, ids well-formed.
  2. Every source_text is a verbatim (whitespace-normalized) substring of the section its
     source_ref claims -- the register file for a `signal-register.md#...` ref, the
     relevant upstream item (via tools/extract_owasp.py, at the sha the entry names) for
     everything else. This is the anchoring check; a source_ref/source_text pair that
     doesn't resolve is a quarantine-worthy finding, not a warning.
  3. Every pair id a risk entry lists in `pairs` is referenced back by the other side.
  4. For the given risk ids, whether signal-register.md's "does not clear" and "overlap"
     lines for those risks are represented somewhere in the new YAML -- reports register
     lines that don't fit the schema, it does not invent a place for them.

Usage:
  python3 tools/check_entries.py risks/LLM01-2026.yaml risks/LLM03-2026.yaml pairs/LLM01-LLM03.yaml
  python3 tools/check_entries.py --all
"""
import argparse
import glob
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from extract_owasp import extract

REPO_ROOT = Path(__file__).parent.parent
STEMS = {
    "ASI01:2026": ("ASI", "ASI01_AgentGoalHijack"),
    "LLM01:2026": ("LLM", "LLM01_PromptInjection"),
    "LLM02:2026": ("LLM", "LLM02_SensitiveInformationDisclosure"),
    "LLM03:2026": ("LLM", "LLM03_ExcessiveAgency"),
    "LLM04:2026": ("LLM", "LLM04_SupplyChain"),
    "LLM05:2026": ("LLM", "LLM05_DataModelPoisoning"),
    "LLM06:2026": ("LLM", "LLM06_UnboundedConsumption"),
    "LLM07:2026": ("LLM", "LLM07_Misinformation"),
    "LLM08:2026": ("LLM", "LLM08_HiddenContextExposure"),
    "LLM09:2026": ("LLM", "LLM09_VectorAndEmbeddingWeaknesses"),
    "LLM10:2026": ("LLM", "LLM10_ImproperOutputHandling"),
    "ASI02:2026": ("ASI", "ASI02_ToolMisuseAndExploitation"),
    "ASI03:2026": ("ASI", "ASI03_IdentityAndPrivilegeAbuse"),
    "ASI04:2026": ("ASI", "ASI04_AgenticSupplyChainVulnerabilities"),
    "ASI05:2026": ("ASI", "ASI05_UnexpectedCodeExecutionRCE"),
    "ASI06:2026": ("ASI", "ASI06_MemoryAndContextPoisoning"),
    "ASI07:2026": ("ASI", "ASI07_InsecureInterAgentCommunication"),
    "ASI08:2026": ("ASI", "ASI08_CascadingFailures"),
    "ASI09:2026": ("ASI", "ASI09_HumanAgentTrustExploitation"),
    "ASI10:2026": ("ASI", "ASI10_RogueAgents"),
}


def norm(t):
    return re.sub(r"\s+", " ", t or "").strip()


class Report:
    def __init__(self):
        self.errors = []
        self.ok = []

    def check(self, label, condition, detail=""):
        if condition:
            self.ok.append(label)
        else:
            self.errors.append(f"{label}" + (f": {detail}" if detail else ""))

    def passed(self):
        return not self.errors


def load_yaml_files(paths):
    risks, pairs = {}, {}
    for p in paths:
        d = yaml.safe_load(open(p))
        if d.get("record_type") == "risk-entry":
            risks[d["risk"]["id"]] = (p, d)
        elif d.get("record_type") == "risk-pair":
            pairs[d["pair"]["id"]] = (p, d)
        else:
            raise ValueError(f"{p}: unknown record_type {d.get('record_type')!r}")
    return risks, pairs


def check_schema(path, d, report):
    rt = d.get("record_type")
    if rt == "risk-entry":
        for field in ("schema_version", "risk", "scope", "primary_signals", "does_not_clear", "pairs", "provenance"):
            report.check(f"{path}: has `{field}`", field in d)
        report.check(f"{path}: risk.id looks like <CODE>:2026", bool(re.match(r"^(LLM|ASI)\d\d:2026$", d.get("risk", {}).get("id", ""))))
        for sig in d.get("primary_signals", []):
            report.check(f"{path}: primary_signal {sig.get('id')} has cites", bool(sig.get("cites")))
    elif rt == "risk-pair":
        pair = d.get("pair", {})
        for field in ("relation", "rule", "decision_test", "when_tests_met", "examples", "shown_to_graders", "provenance"):
            report.check(f"{path}: pair has `{field}`", field in pair)
        report.check(f"{path}: pair.id is <A>|<B>", "|" in pair.get("id", ""))
        wtm = pair.get("when_tests_met", {})
        absent = (wtm.get("only_other_rows_test") or {}).get("proposed_by_absent")
        report.check(f"{path}: proposed_by_absent carries inactive_until", bool(absent and absent.get("inactive_until")))
        report.check(f"{path}: 'rule' not in shown_to_graders scope mismatch",
                     "proposed_by_absent" not in str(pair.get("shown_to_graders", [])))


def resolve_source_text(source_ref, text, upstream_sha, register_text, report, label):
    if source_ref.startswith("signal-register.md#"):
        report.check(label, norm(text) in norm(register_text), f"not found in signal-register.md ({source_ref})")
        return
    risk_id = source_ref.split(" ")[0].split(".")[0]
    if risk_id not in STEMS:
        report.check(label, False, f"no known upstream file for {risk_id} -- add it to tools/check_entries.py STEMS")
        return
    framework, stem = STEMS[risk_id]
    data = extract(framework, stem, upstream_sha)
    item = data["items"].get(source_ref) or data["extra_sections"].get(source_ref)
    if item is None:
        report.check(label, False, f"{source_ref} not found by tools/extract_owasp.py at {upstream_sha}")
        return
    haystack = item if isinstance(item, str) else item.get("text", "")
    report.check(label, norm(text) in norm(haystack), f"not a substring of {source_ref} at {upstream_sha}")


def check_verbatim(path, d, register_text, report):
    sha = d.get("risk", {}).get("upstream_sha")

    def walk(node, where):
        if isinstance(node, dict):
            # Any `<prefix>source_ref` / `<prefix>source_text` pair, not just the bare
            # names -- `register_source_ref`/`register_source_text` must be checked too,
            # not silently skipped because they're not spelled exactly `source_ref`.
            for key in list(node):
                if key.endswith("source_ref"):
                    text_key = key[: -len("source_ref")] + "source_text"
                    # Several entry-level fields (does_not_clear, boundary, measurement_condition,
                    # considered_not_chosen, overlap, read_with) pair a `register_source_ref`
                    # with a plain `statement` rather than their own `register_source_text` --
                    # there's nothing else to check against, so fall back to `statement`.
                    text = node.get(text_key, node.get("statement") if text_key not in node else None)
                    if text is not None:
                        item_sha = node.get("upstream_sha", sha)
                        resolve_source_text(node[key], text, item_sha, register_text, report,
                                             f"{path}: verbatim {where}.{key}")
            for k, v in node.items():
                walk(v, f"{where}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{where}[{i}]")

    walk(d, d.get("risk", {}).get("id", path))


def check_pair_cross_refs(risks, pairs, report):
    for pair_id, (ppath, pdata) in pairs.items():
        a, b = pair_id.split("|")
        for side in (a, b):
            if side in risks:
                rpath, rdata = risks[side]
                report.check(f"{rpath}: lists pair {pair_id}", pair_id in (rdata.get("pairs") or []))
            else:
                report.check(f"{ppath}: {side} has a risks/*.yaml entry", False, "no entry file for this side of the pair (ok if out of pilot scope, but then double-check it's expected)")


REGISTER_ENTRY_RE = re.compile(r"^### ((?:ASI|LLM)\d\d:2026) (.+?)\n(.*?)(?=^### |^---|\Z)", re.M | re.S)
BULLET_RE = re.compile(r"^- \*\*(Does not clear|Overlap|Boundary|Measurement condition|Considered, not chosen|Polarity)\.\*\* (.+)$", re.M)


def report_register_coverage(risk_ids, register_text, risks):
    """For each risk id, print whether each register bullet type has a home somewhere in the
    new YAML. Reports gaps; does not invent a home for them."""
    print("\n-- register line coverage (report only, not a pass/fail check) --")
    entries = {m.group(1): m.group(3) for m in REGISTER_ENTRY_RE.finditer(register_text)}
    field_map = {
        "Does not clear": "does_not_clear",
        "Overlap": "overlap",
        "Boundary": "boundary",
        "Measurement condition": "measurement_condition",
        "Considered, not chosen": "considered_not_chosen",
        "Polarity": "polarity",
    }
    for risk_id in risk_ids:
        body = entries.get(risk_id, "")
        _, d = risks.get(risk_id, (None, {}))
        for bullet_type, text in BULLET_RE.findall(body):
            field = field_map[bullet_type]
            present = bool(d.get(field))
            print(f"  {'covered' if present else 'NO HOME YET'}  {risk_id} {bullet_type} -> risks/*.yaml `{field}`"
                  + ("" if present else f"  (register text: {text[:70]}...)"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--all", action="store_true", help="check every risks/*.yaml and pairs/*.yaml")
    args = ap.parse_args()
    paths = sorted(glob.glob("risks/*.yaml") + glob.glob("pairs/*.yaml")) if args.all else args.paths
    if not paths:
        ap.error("give file paths or --all")

    register_text = (REPO_ROOT / "signal-register.md").read_text()
    risks, pairs = load_yaml_files(paths)
    report = Report()

    for path, d in list(risks.values()) + list(pairs.values()):
        check_schema(path, d, report)
    for path, d in risks.values():
        check_verbatim(path, d, register_text, report)
    for path, d in pairs.values():
        check_verbatim(path, d, register_text, report)
    check_pair_cross_refs(risks, pairs, report)

    for line in report.ok:
        print(f"OK    {line}")
    for line in report.errors:
        print(f"FAIL  {line}")
    print(f"\n{len(report.ok)} passed, {len(report.errors)} failed")

    report_register_coverage(list(risks.keys()), register_text, risks)

    sys.exit(0 if report.passed() else 1)


if __name__ == "__main__":
    main()
