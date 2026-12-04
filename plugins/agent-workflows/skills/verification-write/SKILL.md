---
description: >-
  An agent proves a change by running what it finds in the repo: a unit test,
  a build or a command it guesses. Nothing tells it how the product starts,
  how its user reaches each feature or how to measure what the user gets. The
  guessed proof checks the code instead of the product, and the person runs
  the product to check every change. This skill asks the agent to write the
  repo's own `product-verify` skill by the steps below.
---

Write a repo's verification skill:
1. Find what the user runs to get the product, such as a command, a server, an app or a library, and how they install it.
2. Find how the repo builds and starts that product the way the user gets it, from its build scripts, CI and README.
3. List each feature in the words its user calls it, with the steps that reach it and what it returns, in `.claude/skills/product-verify/features.md`.
4. Write a driver script in `.claude/skills/product-verify/` that builds, starts, drives and stops the product the same way each time, and prints each value it measures.
5. Mark in the driver and the feature list each step that changes something outside the repo's folder, such as stopping a service or claiming a device.
6. Run the driver on each feature, ask the user before each marked step, and keep only the steps that ran.
7. Write `.claude/skills/product-verify/SKILL.md` with the `skill-schema-apply` skill, its steps starting the product, driving a feature from the list with the driver, reading what it prints and asking the user before each marked step.
8. Report the skill, the driver and each feature's run with the `response-revise` skill.
