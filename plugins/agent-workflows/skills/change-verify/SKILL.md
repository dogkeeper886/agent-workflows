---
description: >-
  An agent that builds a change also grades it. The agent reads its own proof
  through the reasoning that produced it, and it passes a claim it never
  re-checked. The self-graded proof reaches the lead, and the lead checks the
  claim itself, which fills its context with code. This skill asks a fresh
  agent to re-check a change's proof against its bar by the steps below.
---

Verify a change:
1. Read the task, its bar, the worker's claim and its proof, and none of the worker's reasoning.
2. Re-run each command in the proof on the real artifact, and capture its output.
3. Read each file and line the claim cites, and check that it says what the claim says.
4. Check `git diff` against the task, and name each change the task did not ask for.
5. Judge each part of the bar PASS or FAIL, with the output or the line that decides it.
6. Report the verdict, PASS only when every part passes, with the `response-revise` skill.
