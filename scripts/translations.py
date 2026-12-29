#!/usr/bin/env python3
"""Check that every Markdown document has an up-to-date French translation beside it.

    scripts/translations.py                     check everything
    scripts/translations.py --stamp a.fr.md …   record that these translations are up to date

English is the primary language; `name.md` is translated in `name.fr.md` (docs/conventions.md,
section Languages). The first line of a French file is a comment holding a fingerprint of the English
file it was translated from. When the English file changes, the fingerprint no longer matches and the
check fails until the French file has been brought up to date and stamped again.

The script compares structure (headings, table rows, code blocks), not wording: a stamp is a
statement by whoever updated the translation, so stamp only what was actually updated.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Agent instructions are loaded by tools under these exact names and stay English only.
ENGLISH_ONLY = ("AGENTS.md", "CLAUDE.md", ".agents/", ".claude/")
# Written in both languages by `mise run build`; nothing to stamp, both come from the same data.
GENERATED = re.compile(r"^projects/[^/]+/plans/")

MARKER = re.compile(r"^<!-- Translation of (?P<source>\S+) \(sha256:(?P<hash>[0-9a-f]{12})\)\. .* -->$")
MARKER_TEXT = ("<!-- Translation of {source} (sha256:{hash}). English is the source: edit it first, "
               "then update this file and run `mise run translations --stamp {path}`. -->")


def documents() -> list[str]:
    """Tracked and untracked-but-not-ignored Markdown files, as repo-relative posix paths."""
    out = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "--", "*.md"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.split("\n")
    return sorted(p for p in out if p and (ROOT / p).is_file() and not p.startswith(ENGLISH_ONLY))


def french_of(source: str) -> str:
    return source[:-3] + ".fr.md"


def fingerprint(source: str) -> str:
    return hashlib.sha256((ROOT / source).read_bytes()).hexdigest()[:12]


def shape(text: str) -> dict[str, object]:
    """What a faithful translation keeps: heading levels in order, table rows, code blocks."""
    headings, rows, fences, in_code = [], 0, 0, False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            fences += 1
        elif not in_code:
            if match := re.match(r"(#{1,6}) ", line):
                headings.append(len(match.group(1)))
            elif stripped.startswith("|"):
                rows += 1
    return {"heading levels": headings, "table rows": rows, "code block fences": fences}


def shape_problems(source: str, french: str) -> list[str]:
    en = shape((ROOT / source).read_text(encoding="utf-8"))
    fr = shape((ROOT / french).read_text(encoding="utf-8"))
    out = []
    for what in en:
        if en[what] != fr[what]:
            a, b = en[what], fr[what]
            if isinstance(a, list):
                a, b = f"{len(a)} ({'-'.join(map(str, a))})", f"{len(b)} ({'-'.join(map(str, b))})"
            out.append(f"{french}: {what} differ from {source}: {a} in English, {b} in French")
    return out


def switch_problems(source: str, french: str) -> list[str]:
    out = []
    en_name, fr_name = Path(source).name, Path(french).name
    if f"[Français]({fr_name})" not in (ROOT / source).read_text(encoding="utf-8"):
        out.append(f"{source}: no language switch line linking to {fr_name}")
    if f"[English]({en_name})" not in (ROOT / french).read_text(encoding="utf-8"):
        out.append(f"{french}: no language switch line linking to {en_name}")
    return out


def check() -> list[str]:
    docs = documents()
    sources = [p for p in docs if not p.endswith(".fr.md")]
    problems = [f"{p}: no English file {p[:-6]}.md beside it"
                for p in docs if p.endswith(".fr.md") and p[:-6] + ".md" not in sources]
    for source in sources:
        french = french_of(source)
        if french not in docs:
            hint = "run `mise run build`" if GENERATED.match(source) else "translate it"
            problems.append(f"{source}: no French translation {Path(french).name} ({hint})")
            continue
        problems += switch_problems(source, french)
        problems += shape_problems(source, french)
        if GENERATED.match(source):
            continue
        first = (ROOT / french).read_text(encoding="utf-8").split("\n", 1)[0]
        marker = MARKER.match(first)
        if not marker:
            problems.append(f"{french}: no translation marker on its first line (stamp it once it is up to date)")
        elif marker["source"] != Path(source).name:
            problems.append(f"{french}: marker names {marker['source']}, expected {Path(source).name}")
        elif marker["hash"] != fingerprint(source):
            problems.append(f"{french}: out of date — {source} changed since it was translated")
    return problems


def stamp(paths: list[str]) -> list[str]:
    problems = []
    for arg in paths:
        french = Path(arg).resolve().relative_to(ROOT).as_posix()
        source = french[:-6] + ".md"
        if not french.endswith(".fr.md") or not (ROOT / source).is_file():
            problems.append(f"{arg}: not a French translation with an English file beside it")
            continue
        if GENERATED.match(french):
            problems.append(f"{arg}: generated by the build, not stamped")
            continue
        if found := shape_problems(source, french):
            problems += found
            continue
        text = (ROOT / french).read_text(encoding="utf-8")
        first, _, rest = text.partition("\n")
        body = rest if MARKER.match(first) else text
        line = MARKER_TEXT.format(source=Path(source).name, hash=fingerprint(source), path=french)
        (ROOT / french).write_text(line + "\n" + body, encoding="utf-8")
        print(f"stamped {french}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--stamp", nargs="+", metavar="FILE.fr.md",
                        help="record that these French files match their English files as they are now")
    args = parser.parse_args()
    problems = stamp(args.stamp) if args.stamp else check()
    for problem in problems:
        print(problem)
    if problems:
        print(f"{len(problems)} translation problem(s).")
        return 1
    if not args.stamp:
        print("Translations: every document has an up-to-date French file.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
