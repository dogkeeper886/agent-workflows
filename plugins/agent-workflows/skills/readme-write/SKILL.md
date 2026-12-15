---
name: readme-write
description: >-
  An agent writes a README by its own ideas. The agent copies the existing
  docs and fills the sections README convention lists. The copied claims are
  stale before the README ships, and the conventional sections bury the point
  under setup. The newcomer reads the whole README to find what the project
  solves. This skill asks the agent to write a README by the steps below.
---

Write a README:
1. Study the project from its code, build files and config, and read its existing docs only as claims to check.
2. Open the README with an SCQA opening structure: {context the reader already agrees with}. {the change that disrupts it}. {the issue it raises, stated or as its consequence}. {what resolves it}.
3. Give the answer's main character the first section, and open it with how the answer resolves the issue.
4. Give each side answer's main character the second, third and each later section, in the order the reader needs them, and open a section with its own SCQA opening structure when it resolves a different issue.
5. Review the words with the `sentence-rewrite` skill.
6. Draw the diagrams with the `diagram-svg-draw` skill.
7. Review the look with the `visual-hierarchy-review` skill.
8. Report with the `response-revise` skill.
