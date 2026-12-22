#!/usr/bin/env python3
"""Check SKILL.md files against the skill-create schema.

Frontmatter must open and close with '---' and hold only 'name' and
'description', both non-empty. The instruction area must hold only one header
line and one flat, sequential numbered list (1., 2., ...), with no nested
lists, extra headings or loose paragraphs. Does not check folder names.

Usage: python3 check-skill.py <SKILL.md> [SKILL.md ...]
Prints each error as <file>:<line>: <message>, and exits 1 when there is any.
"""
import re
import sys

ALLOWED_FIELDS = ("name", "description")
FIELD_LINE = re.compile(r"^([A-Za-z0-9_-]+):(.*)$")
BLOCK_SCALAR = re.compile(r"^[>|][+-]?$")
STEP_LINE = re.compile(r"^(\d+)\. (\S.*)$")
LIST_LIKE = re.compile(r"^(?:\d+\.|[-*+])\s")


def strip_quotes(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def check(path):
    errors = []
    with open(path, errors="replace") as f:
        lines = f.read().splitlines()

    if not lines or lines[0].strip() != "---":
        return [(1, "file must start with YAML frontmatter delimited by '---'")]

    fm_end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if fm_end is None:
        return [(1, "frontmatter is missing closing '---'")]

    seen = {}
    has_value = {}
    current_key = None

    for idx in range(1, fm_end):
        n = idx + 1
        line = lines[idx]
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in (" ", "\t"):
            if current_key is None:
                errors.append((n, "indented line before any frontmatter field"))
            else:
                has_value[current_key] = True
            continue
        m = FIELD_LINE.match(line)
        if not m:
            errors.append((n, "malformed frontmatter line"))
            current_key = None
            continue
        key, raw_val = m.groups()
        current_key = key
        if key in seen:
            errors.append((n, f"duplicate frontmatter field '{key}' (repeats line {seen[key]})"))
            continue
        seen[key] = n
        val = raw_val.strip()
        if BLOCK_SCALAR.match(val):
            has_value[key] = False
        else:
            has_value[key] = bool(strip_quotes(val).strip())
        if key not in ALLOWED_FIELDS:
            errors.append((n, f"unexpected frontmatter field '{key}'; only 'name' and 'description' are allowed"))

    for key in ALLOWED_FIELDS:
        if key not in seen:
            errors.append((1, f"missing frontmatter field '{key}'"))
        elif not has_value.get(key):
            errors.append((seen[key], f"frontmatter field '{key}' has no value"))

    body = [(i + 1, lines[i]) for i in range(fm_end + 1, len(lines))]
    while body and not body[0][1].strip():
        body.pop(0)
    while body and not body[-1][1].strip():
        body.pop()

    if not body:
        errors.append((fm_end + 1, "instruction area is empty; expected a header and a flat numbered list"))
        return sorted(errors)

    header_n, header_line = body[0]
    if header_line[0] in (" ", "\t") or LIST_LIKE.match(header_line):
        errors.append((header_n, "instruction area must open with a single header line"))

    expected_step = 1
    steps_found = 0
    for n, line in body[1:]:
        if not line.strip():
            continue
        m = STEP_LINE.match(line)
        if not m:
            if line[0] in (" ", "\t"):
                errors.append((n, "nested list or indented continuation; the instruction area holds only a flat numbered list"))
            else:
                errors.append((n, "expected a numbered step ('1. ...'); the instruction area holds only one header and a flat numbered list"))
            continue
        step_num = int(m.group(1))
        if step_num != expected_step:
            errors.append((n, f"expected step {expected_step}, got {step_num}"))
        expected_step = step_num + 1
        steps_found += 1

    if steps_found == 0:
        errors.append((header_n, "instruction area has no numbered steps"))

    return sorted(errors)


def main():
    if not sys.argv[1:]:
        print("Usage: python3 check-skill.py <SKILL.md> [SKILL.md ...]", file=sys.stderr)
        sys.exit(2)
    failed = False
    for path in sys.argv[1:]:
        try:
            errors = check(path)
        except OSError as exc:
            print(f"{path}: {exc}")
            failed = True
            continue
        for n, message in errors:
            print(f"{path}:{n}: {message}")
        if errors:
            failed = True
        else:
            print(f"{path}: ok")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
