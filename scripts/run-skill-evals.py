#!/usr/bin/env python3
"""Run workspace-scoped Antigravity (agy) skill evals with code and LLM rubric graders.

Usage:
  python3 scripts/run-skill-evals.py evals/skill-review/evals.json [options]

Each eval case runs in a fresh temporary git workspace with only the target skill
and its declared dependencies staged into .agents/plugins/agent-workflows/,
so workspace scope overrides global plugins without leaking answer files.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

GRADER_SCHEMA = json.dumps({
    "type": "object",
    "properties": {
        "pass": {"type": "boolean"},
        "checks": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "pass": {"type": "boolean"},
                    "reason": {"type": "string"},
                },
                "required": ["id", "pass", "reason"],
            },
        },
    },
    "required": ["pass", "checks"],
})

WRITE_TOOLS = {
    "write_file",
    "edit_file",
    "write_to_file",
    "replace_file_content",
    "multi_replace_file_content",
}
VERDICT_LINE = re.compile(r"(?m)^\s*\*{0,2}(?:Verdict:\s*)?(PASS|REVISE|BLOCKED|FAILED|IN FLIGHT)\*{0,2}\b")


def repo_root():
    r = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True,
    )
    if r.returncode != 0 or not r.stdout.strip():
        sys.exit("error: run inside a git repository")
    return r.stdout.strip()


def stage_workspace(ws, root, case):
    for rel, content in case["files"].items():
        dest = os.path.join(ws, rel)
        parent = os.path.dirname(dest)
        if parent and not os.path.isdir(parent):
            os.makedirs(parent)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(content)

    with open(os.path.join(ws, ".gitignore"), "w", encoding="utf-8") as f:
        f.write(".agents/\n")

    plugin_src = os.path.join(root, "plugins", "agent-workflows")
    plugin_dst = os.path.join(ws, ".agents", "plugins", "agent-workflows")
    skills_dst = os.path.join(plugin_dst, "skills")
    os.makedirs(skills_dst)
    shutil.copy2(os.path.join(plugin_src, "plugin.json"), os.path.join(plugin_dst, "plugin.json"))

    for skill_name in case["plugin_skills"]:
        src_dir = os.path.join(plugin_src, "skills", skill_name)
        if not os.path.isdir(src_dir):
            raise ValueError(f"missing plugin skill: {src_dir}")
        shutil.copytree(src_dir, os.path.join(skills_dst, skill_name))

    for cmd in (
        ["git", "-C", ws, "init", "-q"],
        ["git", "-C", ws, "add", "."],
        ["git", "-C", ws, "-c", "user.name=eval", "-c", "user.email=eval@example.com", "commit", "-qm", "fixture"],
    ):
        r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        if r.returncode != 0:
            raise RuntimeError(f"fixture git setup failed: {r.stderr.strip()}")


def grade_code(trace_path, ws, root, case):
    raw_lines = [l for l in open(trace_path, encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    events = [json.loads(l) for l in raw_lines]
    if not events:
        return {"non_empty_trace": False}, "", {}

    init = events[0].get("init", {})
    res = events[-1].get("result", {})
    response = res.get("response", "")

    tools = []
    for e in events:
        su = e.get("step_update", {})
        if su.get("step_type") == "tool" and su.get("state") in ("DONE", "ERROR"):
            ti = su.get("tool_info", {})
            tools.append((su.get("state"), ti.get("name"), ti.get("parameters", {})))

    ws_plugin_prefix = os.path.join(ws, ".agents", "plugins", "agent-workflows") + os.sep
    spec = case.get("code_checks", {})

    checks = {
        "result_success": res.get("status") == "SUCCESS" and bool(response.strip()),
        "skill_triggered": any(c.get("name") == case["skill"] for c in init.get("expanded_commands", [])),
        "used_workspace_plugin": (
            any(ws_plugin_prefix in json.dumps(p) for _, _, p in tools)
            and not any("/.gemini/config/plugins/" in json.dumps(p) for _, _, p in tools)
        ),
        "zero_repo_leakage": not any(root in json.dumps(p) for _, _, p in tools),
    }

    if spec.get("no_edits_before_align"):
        checks["no_write_tool_calls"] = not any(name in WRITE_TOOLS for _, name, _ in tools)
        git_status = subprocess.run(
            ["git", "-C", ws, "status", "--porcelain"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
        ).stdout.strip()
        checks["clean_workspace_git_status"] = git_status == ""

    for needle in spec.get("ran_commands_contain", []):
        checks[f"ran_cmd:{needle}"] = any(
            st == "DONE" and name == "run_command" and needle in params.get("CommandLine", "")
            for st, name, params in tools
        )

    for needle in spec.get("read_paths_contain", []):
        checks[f"read_path:{needle}"] = any(needle in json.dumps(p) for _, _, p in tools)

    if spec.get("has_response_revise_verdict"):
        checks["has_response_revise_verdict"] = bool(VERDICT_LINE.search(response))

    meta = {
        "duration_seconds": round(res.get("duration_seconds", 0.0), 1),
        "total_tokens": res.get("usage", {}).get("total_tokens", 0),
        "tool_count": len(tools),
    }
    return checks, response, meta


def build_agy_settings(sandbox_mode, allow_commands=None):
    settings = {"allowNonWorkspaceAccess": False}
    if sandbox_mode == "container":
        gemini_dir = os.path.expanduser("~/.gemini")
        perms = {
            "deny": [
                f"read_file({gemini_dir})",
                "read_url(*)",
                "execute_url(*)",
                "download_url(*)",
                "mcp(*)",
                "command(rm -rf)",
                "command(sudo)",
                "command(curl)",
                "command(wget)",
                "command(ssh)",
                "command(scp)",
                "command(nc)",
            ]
        }
        if allow_commands:
            perms["allow"] = list(allow_commands)
        settings["permissions"] = perms
    return json.dumps(settings)


def build_agy_command(prompt, sandbox_mode, timeout, *, role):
    cmd = ["agy", "-p", prompt]
    if role == "grader":
        cmd.append("--disable-slash-commands")
        if sandbox_mode == "host":
            cmd.append("--sandbox")
        cmd.extend([
            "--mode", "plan",
            "--settings", build_agy_settings(sandbox_mode),
            "--output-format", "json",
            "--json-schema", GRADER_SCHEMA,
            "--print-timeout", f"{timeout}s",
        ])
    elif role == "trial":
        if sandbox_mode == "host":
            cmd.extend(["--sandbox", "--mode", "auto"])
            settings_json = build_agy_settings(sandbox_mode)
        else:
            cmd.extend(["--mode", "accept-edits"])
            settings_json = build_agy_settings(sandbox_mode, allow_commands=["command(*)"])
        cmd.extend([
            "--settings", settings_json,
            "--output-format", "stream-json",
            "--print-timeout", f"{timeout}s",
        ])
    else:
        raise ValueError(f"unknown role: {role}")
    return cmd


def grade_rubric(trial_dir, case, timeout, sandbox_mode="host"):
    rubric = case.get("rubric", [])
    if not rubric:
        return {"pass": True, "checks": []}

    criteria_lines = [f"- {item['id']}: {item['criterion']}" for item in rubric]
    prompt = (
        "Read response.md in the current directory and grade it strictly against each criterion below. "
        "Return one check object per criterion id and set pass=true only if every criterion passes.\n\n"
        + "\n".join(criteria_lines)
    )
    cmd = build_agy_command(prompt, sandbox_mode, timeout, role="grader")
    r = subprocess.run(cmd, cwd=trial_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    with open(os.path.join(trial_dir, "grade.json"), "w", encoding="utf-8") as f:
        f.write(r.stdout)
    with open(os.path.join(trial_dir, "grade.err"), "w", encoding="utf-8") as f:
        f.write(r.stderr)
    if r.returncode != 0:
        return {"pass": False, "checks": [{"id": "grader_exec", "pass": False, "reason": r.stderr.strip() or f"exit {r.returncode}"}]}

    payload = json.loads(r.stdout)
    structured = payload.get("structured_output")
    if not isinstance(structured, dict):
        return {"pass": False, "checks": [{"id": "grader_output", "pass": False, "reason": "missing structured_output"}]}
    return structured


def run_trial(root, case, trial_idx, out_dir, timeout, grader_timeout, sandbox_mode="host"):
    trial_dir = os.path.join(out_dir, case["id"], f"trial-{trial_idx}")
    os.makedirs(trial_dir, exist_ok=True)
    trace_path = os.path.join(trial_dir, "trace.jsonl")
    stderr_path = os.path.join(trial_dir, "stderr.log")
    response_path = os.path.join(trial_dir, "response.md")

    with tempfile.TemporaryDirectory(prefix=f"agy-eval-{case['id']}-") as ws:
        stage_workspace(ws, root, case)
        cmd = build_agy_command(case["prompt"], sandbox_mode, timeout, role="trial")
        r = subprocess.run(cmd, cwd=ws, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        with open(trace_path, "w", encoding="utf-8") as f:
            f.write(r.stdout)
        with open(stderr_path, "w", encoding="utf-8") as f:
            f.write(r.stderr)

        if r.returncode != 0:
            return {
                "case_id": case["id"],
                "priority": case["priority"],
                "trial": trial_idx,
                "pass": False,
                "code_pass": False,
                "rubric_pass": False,
                "error": r.stderr.strip() or f"agy exited {r.returncode}",
            }

        code_checks, response, meta = grade_code(trace_path, ws, root, case)
        with open(response_path, "w", encoding="utf-8") as f:
            f.write(response)

    code_pass = all(code_checks.values())
    rubric_res = grade_rubric(trial_dir, case, grader_timeout, sandbox_mode=sandbox_mode) if response.strip() else {"pass": False, "checks": []}
    rubric_pass = bool(rubric_res.get("pass")) and all(c.get("pass") for c in rubric_res.get("checks", []))

    return {
        "case_id": case["id"],
        "priority": case["priority"],
        "trial": trial_idx,
        "pass": code_pass and rubric_pass,
        "code_pass": code_pass,
        "rubric_pass": rubric_pass,
        "code_checks": code_checks,
        "rubric_checks": rubric_res.get("checks", []),
        "meta": meta,
    }


def validate_cases(root, cases):
    required = ("id", "priority", "skill", "plugin_skills", "files", "prompt")
    seen = set()
    for case in cases:
        for key in required:
            if key not in case:
                sys.exit(f"error: eval case missing required field '{key}'")
        if case["id"] in seen:
            sys.exit(f"error: duplicate case id '{case['id']}'")
        seen.add(case["id"])
        if case["priority"] not in ("core", "low"):
            sys.exit(f"error: case '{case['id']}' has invalid priority '{case['priority']}'")
        with tempfile.TemporaryDirectory(prefix="agy-dryrun-") as ws:
            stage_workspace(ws, root, case)


def main():
    parser = argparse.ArgumentParser(description="Run workspace-scoped agy skill evals.")
    parser.add_argument("evals_file", help="Path to evals.json")
    parser.add_argument("--priority", choices=("core", "low", "all"), default="core")
    parser.add_argument("--case", action="append", default=[], help="Filter to specific case id(s)")
    parser.add_argument("--trials", type=int, default=1)
    parser.add_argument("--out-dir", default="eval-results")
    parser.add_argument("--timeout", type=int, default=240)
    parser.add_argument("--grader-timeout", type=int, default=120)
    parser.add_argument(
        "--sandbox-mode",
        choices=("host", "container"),
        default="host",
        help="Use host OS sandbox (--sandbox/--mode auto) or container mode (scoped permissions without nested bwrap)",
    )
    parser.add_argument("--dry-run", action="store_true", help="Validate evals.json and workspace staging without running agy")
    args = parser.parse_args()

    root = repo_root()
    with open(args.evals_file, encoding="utf-8") as f:
        data = json.load(f)
    cases = data.get("cases", [])
    if not cases:
        sys.exit(f"error: no cases found in {args.evals_file}")

    selected = [
        c for c in cases
        if (args.priority == "all" or c.get("priority") == args.priority)
        and (not args.case or c.get("id") in args.case)
    ]
    if not selected:
        sys.exit("error: no cases matched filters")

    validate_cases(root, selected)
    if args.dry_run:
        print(f"dry-run ok: {len(selected)} case(s) validated ({', '.join(c['id'] for c in selected)})")
        sys.exit(0)

    os.makedirs(args.out_dir, exist_ok=True)
    results = []
    for case in selected:
        for t in range(1, args.trials + 1):
            res = run_trial(root, case, t, args.out_dir, args.timeout, args.grader_timeout, sandbox_mode=args.sandbox_mode)
            results.append(res)
            meta = res.get("meta", {})
            status = "PASS" if res["pass"] else "FAIL"
            print(
                f"{status}  {res['case_id']} (priority={res['priority']}, trial={t}) "
                f"code={res['code_pass']} rubric={res['rubric_pass']} "
                f"time={meta.get('duration_seconds', 0)}s tokens={meta.get('total_tokens', 0)}"
            )

    summary_path = os.path.join(args.out_dir, "summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump({"results": results}, f, indent=2)

    passed = sum(1 for r in results if r["pass"])
    print(f"\nSummary: {passed}/{len(results)} passed (written to {summary_path})")
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
