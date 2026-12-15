"""Split one OWASP risk markdown file into sections with stable ids.

Stable ids reuse signal-register.md's own citation convention instead of inventing one:
  LLM01:2026.description     the Description section, verbatim
  LLM01:2026 CE3              Common Examples item 3 (list-numbered or #### form)
  LLM01:2026 PM5              Prevention and Mitigation item 5
  LLM02:2026 PM T1.3           tiered Prevention (LLM02 only): tier 1, item 3
  LLM01:2026 SC9              Example Attack Scenario 9
  ASI02:2026 REF1             References item 1 (ASI only; LLM files have no References)
  LLM01:2026.types-of-prompt-injection   a heading this script doesn't special-case,
                               kept verbatim under its slugified title (LLM01 only, so far)

Both frameworks write "Common Examples..." and "Prevention and Mitigation..." sections
as either a flat numbered Markdown list ("1. **Label.** text") or `#### N. Label`
sub-headings, inconsistently across files (LLM03/04/06/08/09 use headers, the rest use
list items). LLM02's Prevention section nests a numbered list inside `#### Tier N`
headers. This module normalizes all three so the id a register citation uses
(`LLM01:2026 PM3`, `LLM02:2026 PM T1.3`) is exactly the id this module produces, with no
translation layer between register text and extracted upstream text.

Fetches via the GitHub REST API / raw.githubusercontent.com at a pinned commit, with a
local gitignored cache -- not via `git clone` (smart-HTTP pack transfer hangs over this
proxy; see memory). Never commits upstream text into this repo; the cache is scratch.

Usage:
  python3 tools/extract_owasp.py LLM LLM01_PromptInjection --sha 9253e38ade58e959b531c0c5c9a4842272c9cd0e
  python3 tools/extract_owasp.py ASI ASI02_ToolMisuseAndExploitation --sha 85444f0d5c90100d36a4b78091c7a393af838076
"""
import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

REPOS = {
    "LLM": ("GenAI-Security-Project/GenAI-LLM-Top10", "2026/final"),
    "ASI": ("GenAI-Security-Project/GenAI-Agent-Security-Initiative", "agentic-top-10/2026/final"),
}

CACHE_DIR = Path(__file__).parent.parent / ".cache" / "upstream"

SECTION_ALIASES = {
    "description": "description",
    "common examples of risk": "common_examples",
    "common examples of the vulnerability": "common_examples",
    "prevention and mitigation strategies": "prevention",
    "prevention and mitigation guidelines": "prevention",
    "example attack scenarios": "scenarios",
    "references": "references",
}
ITEM_PREFIX = {"common_examples": "CE", "prevention": "PM", "scenarios": "SC", "references": "REF"}

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.M)
LIST_ITEM_RE = re.compile(r"^\d+\.\s+", re.M)
TIER_RE = re.compile(r"^Tier\s+(\d+)\b", re.I)


def fetch(framework, stem, sha):
    """Return the raw file text, from the gitignored cache or raw.githubusercontent.com."""
    repo, path_prefix = REPOS[framework]
    cache_path = CACHE_DIR / sha / f"{stem}.md"
    if cache_path.exists():
        return cache_path.read_text()
    url = f"https://raw.githubusercontent.com/{repo}/{sha}/{path_prefix}/{stem}.md"
    with urllib.request.urlopen(url, timeout=20) as r:
        text = r.read().decode("utf-8")
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(text)
    return text


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def top_sections(body):
    """Split a file's body (after the H2 risk line) into {heading_text: section_body} by H3."""
    sections = {}
    matches = [m for m in HEADING_RE.finditer(body) if len(m.group(1)) == 3]
    for i, m in enumerate(matches):
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        sections[m.group(2).strip()] = body[start:end].strip(" \n-")
    return sections


def split_items(section_body):
    """Split a section into enumerated items, whether written as `#### N. Label` headings
    or as a flat `N. **Label.** text` Markdown list. Returns [(ordinal, title_or_None, text)]."""
    h4 = [m for m in HEADING_RE.finditer(section_body) if len(m.group(1)) == 4]
    if h4:
        items = []
        for i, m in enumerate(h4):
            start = m.end()
            end = h4[i + 1].start() if i + 1 < len(h4) else len(section_body)
            title = re.sub(r"^\d+\.\s*", "", m.group(2)).strip()
            items.append((i + 1, title, section_body[start:end].strip(" \n-")))
        return items
    marks = list(LIST_ITEM_RE.finditer(section_body))
    items = []
    for i, m in enumerate(marks):
        start = m.start()
        end = marks[i + 1].start() if i + 1 < len(marks) else len(section_body)
        items.append((i + 1, None, section_body[start:end].strip(" \n-")))
    return items


def split_prevention(section_body):
    """Prevention sections are flat except LLM02, which nests item lists inside `#### Tier N`
    headings. Returns either ("flat", [(ordinal, title, text), ...]) or
    ("tiered", {tier: [(ordinal, title, text), ...]})."""
    h4 = [m for m in HEADING_RE.finditer(section_body) if len(m.group(1)) == 4]
    tier_headers = [(m, TIER_RE.match(m.group(2))) for m in h4]
    if h4 and all(t for _, t in tier_headers):
        tiers = {}
        for i, (m, t) in enumerate(tier_headers):
            start = m.end()
            end = h4[i + 1].start() if i + 1 < len(h4) else len(section_body)
            tiers[int(t.group(1))] = split_items(section_body[start:end])
        return "tiered", tiers
    return "flat", split_items(section_body)


def extract(framework, stem, sha):
    raw = fetch(framework, stem, sha)
    h2 = HEADING_RE.search(raw)
    if not h2 or len(h2.group(1)) != 2:
        raise ValueError(f"{stem}: no H2 risk heading found")
    heading_text = h2.group(2).strip()
    m = re.match(r"((?:ASI|LLM)\d\d)(:(\d{4}))?[:\s]*(.*)", heading_text)
    risk_code, year, title = m.group(1), m.group(3) or "2026", m.group(4).strip()
    risk_id = f"{risk_code}:{year}"

    body = raw[h2.end():]
    sections = top_sections(body)

    result = {"risk_id": risk_id, "title": title, "sha": sha, "items": {}, "extra_sections": {}}
    result["items"][f"{risk_id}.description"] = sections.pop("Description", "").strip()

    for heading, section_body in sections.items():
        key = SECTION_ALIASES.get(heading.lower())
        if key is None:
            result["extra_sections"][f"{risk_id}.{slugify(heading)}"] = {
                "heading": heading, "text": section_body.strip(),
            }
            continue
        if key == "prevention":
            shape, data = split_prevention(section_body)
            if shape == "tiered":
                for tier, items in data.items():
                    for ordinal, item_title, text in items:
                        sid = f"{risk_id} PM T{tier}.{ordinal}"
                        result["items"][sid] = {"title": item_title, "text": text.strip()}
                continue
            items = data
        else:
            items = split_items(section_body)
        prefix = ITEM_PREFIX[key]
        for ordinal, item_title, text in items:
            sid = f"{risk_id} {prefix}{ordinal}"
            result["items"][sid] = {"title": item_title, "text": text.strip()}
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("framework", choices=["LLM", "ASI"])
    p.add_argument("stem", help="file stem, e.g. LLM01_PromptInjection")
    p.add_argument("--sha", required=True)
    args = p.parse_args()
    result = extract(args.framework, args.stem, args.sha)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
