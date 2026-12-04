---
description: >-
  An agent that needs the real product, to prove a change or reproduce a bug,
  runs what it finds in the repo: a unit test, a build or a command it
  guesses. Nothing tells it which CI workflow or skill builds, runs and tests
  the product. The guess checks the code instead of the product, so the person
  runs the product to check every change. This skill asks the agent to write
  the repo's own `product-verify` skill by the steps below.
---

Write a repo's verification skill:
1. Check whether the repo holds `.claude/skills/product-verify/SKILL.md`, the skill this skill writes.
2. When it holds that skill, report that the repo is set up and stop.
3. When it lacks that skill, check which of build, run and test the repo needs.
4. When it needs none of them, report that the repo needs no verification and stop.
5. When the repo needs a build, find the CI workflow or the repo's skill that builds the product.
6. When the repo needs a run, find the CI workflow or the repo's skill that runs the product.
7. When the repo needs a test, find the CI workflow or the repo's skill that tests the product.
8. When you find neither for a part, ask the user how they do it.
9. Write `.claude/skills/product-verify/SKILL.md` with the `skill-schema-apply` skill: its description saying the skill tells any agent that needs the real product how to build, run and test it, and one step for each of build, run and test, each saying only how, linking the repo's CI workflow or skill when one exists, and leaving when to run it and what to test to the user.
10. Report the written skill with the `response-revise` skill, without running its steps.
