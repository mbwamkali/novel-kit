#!/usr/bin/env python3
"""Continuity checker for chapter files.

Reads tools/continuity-rules.json and scans every chapter for:
  - forbidden words (secrets, anachronisms, names held for later)
  - names used outside the viewpoints allowed to say them
  - leftover {{placeholders}}
  - a missing view marker (<!-- view: P --> near the top)
  - missing Inventions / Questions sections

The Inventions and Questions notes at the end of a chapter are not scanned
for words, because they discuss the rules on purpose.

Usage:  python3 tools/continuity_check.py [--rules PATH] [files...]
Exit code 1 if any error is found (warnings alone exit 0).
Standard library only.
"""
import argparse, glob, json, os, re, sys

VIEW_RE = re.compile(r"<!--\s*view:\s*([A-Za-z0-9+†]+)\s*-->")
PLACEHOLDER_RE = re.compile(r"\{\{[^}]*\}\}")


def word_re(word, case_sensitive):
    flags = 0 if case_sensitive else re.IGNORECASE
    return re.compile(r"(?<![\w'])" + re.escape(word) + r"(?![\w])", flags)


def split_notes(lines, markers):
    for i, line in enumerate(lines):
        if any(line.strip().startswith(m) for m in markers):
            return lines[:i], lines[i:]
    return lines, []


def file_allowed(path, allowed):
    name = os.path.basename(path).lower()
    return any(a.lower() in name for a in allowed or [])


def check(path, rules):
    errors, warnings = [], []
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    body, notes = split_notes(lines, rules.get("notes_start", []))

    view = None
    for line in lines[:10]:
        m = VIEW_RE.search(line)
        if m:
            view = m.group(1)
            break
    if view is None and rules.get("require_view_marker", True):
        warnings.append((0, "no view marker; add <!-- view: CODE --> under the title"))
    if rules.get("require_notes", True):
        text = "\n".join(lines)
        for m in rules.get("notes_start", []):
            if m not in text:
                warnings.append((0, f"missing {m} section"))

    for n, line in enumerate(lines, 1):
        for ph in PLACEHOLDER_RE.findall(line):
            errors.append((n, f"leftover placeholder {ph}"))

    forbidden = [(r, word_re(r["word"], r.get("case_sensitive", False))) for r in rules.get("forbidden", [])]
    restricted = [(r, word_re(r["name"], r.get("case_sensitive", True))) for r in rules.get("restricted_names", [])]
    for n, line in enumerate(body, 1):
        for r, rx in forbidden:
            if rx.search(line) and not file_allowed(path, r.get("allowed_in_files")):
                errors.append((n, f'forbidden word "{r["word"]}" ({r.get("why", "")})'))
        for r, rx in restricted:
            if not rx.search(line) or file_allowed(path, r.get("also_allowed_in_files")):
                continue
            if view is None:
                warnings.append((n, f'"{r["name"]}" appears and the chapter has no view marker'))
            elif view not in r.get("only_in_views", []):
                errors.append((n, f'"{r["name"]}" in a {view} chapter; allowed only in {", ".join(r["only_in_views"])} ({r.get("why", "")})'))
    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rules", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "continuity-rules.json"))
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    with open(a.rules, encoding="utf-8") as f:
        rules = json.load(f)
    root = os.path.dirname(os.path.dirname(os.path.abspath(a.rules)))
    files = a.files or sorted(glob.glob(os.path.join(root, rules.get("chapters_glob", "novel/chapters/[0-9]*.md"))))
    files = [p for p in files if not os.path.basename(p).startswith("00-")]
    if not files:
        print("No chapter files found.")
        return 0
    total_e = total_w = 0
    for p in files:
        errors, warnings = check(p, rules)
        rel = os.path.relpath(p, root)
        for n, msg in errors:
            print(f"{rel}:{n}: ERROR {msg}")
        for n, msg in warnings:
            print(f"{rel}:{n}: warning {msg}")
        total_e += len(errors)
        total_w += len(warnings)
    print(f"\n{len(files)} chapter(s) checked: {total_e} error(s), {total_w} warning(s).")
    return 1 if total_e else 0


if __name__ == "__main__":
    sys.exit(main())
