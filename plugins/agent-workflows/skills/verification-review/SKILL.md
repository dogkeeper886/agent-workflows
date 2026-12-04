---
description: >-
  A repo's `product-verify` skill describes the product as it was when the
  skill was written. The code moves on: a command is renamed, a feature is
  added, a build step changes. The stale skill fails on a feature that still
  works, or passes one that no longer exists, and the agent trusts its proof.
  This skill asks the agent to keep a repo's verification skill current by
  the steps below.
---

Review a repo's verification skill:
1. Read the repo's `product-verify` skill, its feature list and its driver.
2. List what changed in the code since the skill's folder last changed, from `git log`.
3. Run the driver on each feature in the list, ask the user before each marked step, and mark each feature whose steps fail or measure something else.
4. Find each feature the code adds that the list lacks, and each one the list keeps that the code removed.
5. Update the skill, the feature list and the driver to match the code, and run each feature you changed again.
6. Report each feature's state and each change with the `response-revise` skill.
