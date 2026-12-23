---
name: code-refactor
description: >-
  Working code grows into long scripts and tangled modules where changing a
  prompt, setting or adapter forces edits across unrelated logic. An agent
  asked to refactor by its own ideas rewrites too much at once, mixes feature
  changes with cleanup or breaks working behavior without noticing. The broken
  change reaches the user with no proof that behavior stayed intact. This
  skill asks the agent to split, decouple and separate config from logic while
  preserving behavior by the steps below.
---

Refactor code safely:
1. Read the target code, its callers, its config and its tests or CI, and list the inputs, outputs, CLI or API contracts and side effects that must stay identical.
2. Lock a behavior baseline before editing: run existing tests or checks, or when none exist agree with the user on one to three smoke commands or inputs and record their current output and exit status.
3. When the code triggers live external side effects and you cannot run it safely for a baseline, stop and agree with the user on a safe dry run, test target or manual check before touching code.
4. Plan the refactor by reason to change, following an approved `code-structure-design` layout when one exists: pull editable config, prompts or schemas out of logic, split mixed responsibilities into focused modules with clear interfaces and isolate external I/O behind adapters, without mixing in new features or behavior changes.
5. Show the before and after module map and small step order in the session with the `diagram-ascii-draw` skill, and wait for the user to approve the plan before editing.
6. Apply the refactor one small step at a time, re-running the step 2 baseline check after each step and fixing any regression before moving on.
7. Compare the git diff and final outputs against the step 1 behavior list, removing orphans created by your refactor while leaving unrelated code untouched.
8. Report the outcome and baseline proof with the `response-revise` skill.
