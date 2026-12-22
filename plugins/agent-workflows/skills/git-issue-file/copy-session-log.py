#!/usr/bin/env python3
"""Verify .sessions/ is git-ignored, copy an Antigravity transcript and mask sensitive values.

Usage: python3 copy-session-log.py <src.jsonl> <dst.jsonl> [--repo-root <dir>] [--user <name>]
Exits 0 on success and prints a summary; exits 1 if .gitignore lacks .sessions/,
the source cannot be read or the masked output is not valid JSONL.
"""
import argparse
import getpass
import json
import os
import re
import subprocess
import sys

PATTERNS = [
    (
        re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z0-9 ]*PRIVATE KEY-----"),
        "[REDACTED_PRIVATE_KEY]",
    ),
    (
        re.compile(
            r"\b(?:ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|ghu_[A-Za-z0-9]{20,}|"
            r"ghs_[A-Za-z0-9]{20,}|ghr_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
            r"glpat-[A-Za-z0-9_-]{16,}|sk-[A-Za-z0-9]{16,}|AIza[0-9A-Za-z_-]{20,}|"
            r"AKIA[0-9A-Z]{16}|xox[baprs]-[0-9A-Za-z-]+)\b"
        ),
        "[REDACTED_TOKEN]",
    ),
    (
        re.compile(r"(?i)\b(Bearer|Basic)\s+[A-Za-z0-9._~+/=-]{8,}"),
        r"\1 [REDACTED_TOKEN]",
    ),
    (
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
        "[REDACTED_EMAIL]",
    ),
    (
        re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"),
        "[REDACTED_IP]",
    ),
    (
        re.compile(r"\b(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}\b"),
        "[REDACTED_MAC]",
    ),
    (
        re.compile(
            r"\b[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.(?:local|internal|lan|corp|home|arpa)\b"
            r"(?!\.(?:json|ya?ml|toml|conf|env|md|txt|ini)\b)"
        ),
        "[REDACTED_HOST]",
    ),
]

HOME_PATH = re.compile(r"/(home|Users)/([A-Za-z0-9._-]+)")
GENERIC_USERS = {"root", "user", "users", "home", "admin", "runner"}


def find_repo_root(explicit):
    if explicit:
        return explicit
    r = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True,
    )
    if r.returncode == 0 and r.stdout.strip():
        return r.stdout.strip()
    return os.getcwd()


def has_sessions_ignore(repo_root):
    gitignore = os.path.join(repo_root, ".gitignore")
    if not os.path.isfile(gitignore):
        return False
    with open(gitignore, errors="replace") as f:
        for raw in f:
            line = raw.strip()
            if line in (".sessions/", ".sessions", "/.sessions/", "/.sessions"):
                return True
    return False


def mask_text(text, extra_users):
    total = 0
    users = set(u for u in extra_users if u and len(u) >= 2 and u.lower() not in GENERIC_USERS)

    for _, found_user in HOME_PATH.findall(text):
        if len(found_user) >= 2 and found_user.lower() not in GENERIC_USERS:
            users.add(found_user)

    text, n = HOME_PATH.subn(r"/\1/[REDACTED_USER]", text)
    total += n

    for pat, repl in PATTERNS:
        text, n = pat.subn(repl, text)
        total += n

    for user in sorted(users, key=len, reverse=True):
        text, n = re.subn(r"\b" + re.escape(user) + r"\b", "[REDACTED_USER]", text)
        total += n

    return text, total


def main():
    parser = argparse.ArgumentParser(description="Copy and mask a session transcript.")
    parser.add_argument("src", help="Source transcript.jsonl path")
    parser.add_argument("dst", help="Destination path inside .sessions/")
    parser.add_argument("--repo-root", default=None, help="Repository root containing .gitignore")
    parser.add_argument("--user", action="append", default=[], help="Extra username to mask")
    args = parser.parse_args()

    root = find_repo_root(args.repo_root)
    if not has_sessions_ignore(root):
        print(f"error: {os.path.join(root, '.gitignore')} does not ignore .sessions/", file=sys.stderr)
        sys.exit(1)

    try:
        with open(args.src, encoding="utf-8", errors="replace") as f:
            raw = f.read()
    except OSError as exc:
        print(f"error: cannot read {args.src}: {exc}", file=sys.stderr)
        sys.exit(1)

    users = list(args.user)
    try:
        users.append(getpass.getuser())
    except Exception:
        pass

    masked, count = mask_text(raw, users)
    lines = [line for line in masked.splitlines() if line.strip()]
    for idx, line in enumerate(lines, 1):
        try:
            json.loads(line)
        except ValueError as exc:
            print(f"error: line {idx} is not valid JSON after masking: {exc}", file=sys.stderr)
            sys.exit(1)

    dst_dir = os.path.dirname(os.path.abspath(args.dst))
    if dst_dir and not os.path.isdir(dst_dir):
        os.makedirs(dst_dir)
    with open(args.dst, "w", encoding="utf-8") as f:
        f.write(masked)

    print(f"ok: {args.dst} (lines={len(lines)}, replacements={count})")


if __name__ == "__main__":
    main()
