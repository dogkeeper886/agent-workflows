---
name: readme-review
description: >-
  An agent reviews a README by its own ideas. The agent checks the README's
  claims line by line against its sibling docs. The code moves on, and the
  README's story drifts from what the project now solves. The reader follows
  a README that describes an older project. This skill asks the agent to
  review a README by the steps below.
---

Review a README:
1. Study the project from its code, build files and config, and read its existing docs only as claims to check.
2. List each real use case, command, function and behavior from the code in a scratchpad file, along with an SCQA opening structure for the project: {context the reader already agrees with}. {the change that disrupts it}. {the issue it raises, stated or as its consequence}. {what resolves it}.
3. Compare every claim and omission in the README against the scratchpad file.
4. Stop and report with the `response-revise` skill when the drift is high.
5. Save a revise evaluation in the scratchpad file when the drift is low.
6. Review the words with the `sentence-rewrite` skill.
7. Draw the diagrams with the `diagram-svg-draw` skill.
8. Review the look with the `visual-hierarchy-review` skill.
9. Report with the `response-revise` skill, including the saved evaluation.
