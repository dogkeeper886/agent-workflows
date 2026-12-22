#!/usr/bin/env python3
"""Check Markdown section word counts (>111 words) and prose-only diff preservation.

Usage:
  python3 check-sections.py count <doc.md> [--threshold 111]
  python3 check-sections.py diff <doc.md> [before.md]
"""
import argparse
import difflib
import re
import subprocess
import sys

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")
FENCE = re.compile(r"^\s*(```|~~~)")
IMAGE_LINK = re.compile(r"^!\[[^\]]*\]\(docs/diagrams/png/[^)\s]+\.png\)$")


def count_sections(path, threshold):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()

    sections = []
    stack = []
    in_fence = False

    for n, line in enumerate(lines, 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            m = HEADING.match(line)
            if m:
                level = len(m.group(1))
                title = m.group(2).strip()
                while stack and stack[-1]["level"] >= level:
                    stack.pop()
                sec = {"line": n, "level": level, "title": title, "words": 0}
                sections.append(sec)
                stack.append(sec)
                continue
        if IMAGE_LINK.match(line.strip()):
            continue
        words = len(line.split())
        if words and stack:
            for sec in stack:
                sec["words"] += words

    over = [s for s in sections if s["words"] > threshold]
    if not over:
        print(f"{path}: no sections past {threshold} words")
        return 0
    for s in over:
        hashes = "#" * s["level"]
        print(f"{path}:{s['line']}: {hashes} {s['title']} ({s['words']} words)")
    return 0


def check_diff(path, before_path):
    if before_path:
        with open(before_path, encoding="utf-8", errors="replace") as f:
            before = f.read().splitlines()
        with open(path, encoding="utf-8", errors="replace") as f:
            after = f.read().splitlines()
        diff_lines = list(difflib.unified_diff(before, after, n=0))
    else:
        r = subprocess.run(
            ["git", "diff", "--unified=0", "--", path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
        )
        if r.returncode != 0:
            print(f"{path}: git diff failed: {r.stderr.strip()}", file=sys.stderr)
            return 1
        diff_lines = r.stdout.splitlines()

    errors = []
    for line in diff_lines:
        if line.startswith(("+++", "---", "@@", "diff ", "index ")):
            continue
        if line.startswith("-"):
            content = line[1:]
            if content.strip():
                errors.append(f"removed or edited original text: {content!r}")
        elif line.startswith("+"):
            content = line[1:]
            if content.strip() and not IMAGE_LINK.match(content.strip()):
                errors.append(f"added non-diagram text: {content!r}")

    if errors:
        for err in errors:
            print(f"{path}: {err}")
        return 1
    print(f"{path}: ok")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Check section word counts and diagram-link diffs.")
    sub = parser.add_subparsers(dest="cmd")

    p_count = sub.add_parser("count", help="List sections past threshold words (including subsections)")
    p_count.add_argument("doc")
    p_count.add_argument("--threshold", type=int, default=111)

    p_diff = sub.add_parser("diff", help="Verify only docs/diagrams/png image links were added")
    p_diff.add_argument("doc")
    p_diff.add_argument("before", nargs="?", default=None)

    args = parser.parse_args()
    if args.cmd == "count":
        sys.exit(count_sections(args.doc, args.threshold))
    elif args.cmd == "diff":
        sys.exit(check_diff(args.doc, args.before))
    else:
        parser.print_help(sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
