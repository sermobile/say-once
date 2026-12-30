#!/usr/bin/env python3
"""Synchronize and validate the Say Once skill; no third-party dependencies."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "say-once"
SOURCES = ("ru/rules.md", "ru/limits.md")
SOURCE_URL = "https://github.com/sermobile/say-once/blob/main/"
LINK = re.compile(r"\]\(([^)\s]+)\)")

def read(path):
    return path.read_text(encoding="utf-8")

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))

def blob_sha(text):
    data = text.encode("utf-8")
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

def generated(source, content):
    # Preserve canonical text; resolve relative links against their original path.
    def link(match):
        target = match.group(1)
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith(("#", "//")):
            return match.group(0)
        return "](" + urljoin(SOURCE_URL + source, target) + ")"
    return "<!-- Generated from " + source + "; do not edit by hand. -->\n\n" + LINK.sub(link, content)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="read-only validation")
    mode.add_argument("--mark-reviewed", action="store_true", help="regenerate after manual semantic review")
    args = parser.parse_args()
    texts = {source: read(ROOT / source) for source in SOURCES}
    fingerprints = {source: blob_sha(text) for source, text in texts.items()}
    rules = [int(n) for n in re.findall(r"^## Правило (\d+):", texts[SOURCES[0]], re.M)]
    checklist = [int(n) for n in re.findall(r"^\| (\d+)\.", read(SKILL / "references/checklist.md"), re.M)]
    eval_path = SKILL / "evals/cases.json"
    evaluations = json.loads(read(eval_path))
    cases = evaluations["cases"]
    ids = [case["id"] for case in cases]
    covered = {n for case in cases for n in case["rules"]}
    problems = []
    if not rules or len(rules) != len(set(rules)):
        problems.append("Canonical rule numbers are empty or duplicated.")
    if sorted(rules) != sorted(checklist):
        problems.append("Checklist rule numbers do not match the book.")
    if len(ids) != len(set(ids)) or any(not c["prompt"] or not c["expected"] for c in cases):
        problems.append("Eval IDs must be unique and prompts/expectations nonempty.")
    if covered != set(rules):
        problems.append(f"Eval coverage mismatch: missing {sorted(set(rules)-covered)}, unknown {sorted(covered-set(rules))}.")
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    for source, content in texts.items():
        target = SKILL / "references" / Path(source).name
        expected = generated(source, content)
        if args.mark_reviewed:
            write(target, expected)
        elif not target.exists() or read(target) != expected:
            problems.append(f"Stale generated reference: {target.relative_to(ROOT)}")
    if args.mark_reviewed:
        evaluations["reviewed_source_blobs"] = fingerprints
        write(eval_path, json.dumps(evaluations, ensure_ascii=False, indent=2) + "\n")
    elif evaluations.get("reviewed_source_blobs") != fingerprints:
        problems.append("Source changed: review skill behavior and evals, then run --mark-reviewed.")
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    print(f"Say Once synchronization OK: {len(rules)} rules, {len(cases)} eval fixtures (not executed).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
