---
description: >-
  An agent proves a change by running what it finds in the repo: a unit test,
  a build or a command it guesses. Nothing tells it how the product starts,
  how its user reaches each feature or how to measure what the user gets. The
  guessed proof checks the code instead of the product, so the person runs
  the product to check every change. This skill asks the agent to write the
  repo's own `product-verify` skill by the steps below.
---

Write a repo's verification skill:
1. Check whether the repo holds `.claude/skills/product-verify/SKILL.md`, the skill this skill writes.
2. When it holds that skill, report that the repo is set up and stop.
3. When it lacks that skill, check which of build, run and test the repo needs.
4. When it needs none of them, report that the repo needs no verification and stop.
5. When the repo needs a run, find how the user runs the product, or the repo's skill for it.
6. When the repo needs a build, find how it builds the product, from its build scripts, CI and README.
7. Write `.claude/skills/product-verify/SKILL.md` with the `skill-schema-apply` skill: its description saying the skill tells any agent that needs the real product how to build, run and test it, and one step for each of build, run and test, each linking the repo's skill when one exists.
