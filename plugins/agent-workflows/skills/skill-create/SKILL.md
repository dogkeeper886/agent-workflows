---
name: skill-create
description: >-
  An agent writes a skill by its own ideas. The agent fills a name, a
  description, a when-to-use and instructions section by section. The words
  grow with every edit. The grown words pass what a human can review. The
  number of skills multiplies the growth. The unreviewed skill drifts from its
  purpose, then turns useless. This skill asks the agent to create each skill
  to one schema by the steps below.
---

Create a skill:
1. Only `name` and `description` are frontmatter fields.
2. The description is an SCQA opening structure: {context the reader already agrees with}. {the change that disrupts it}. {the issue it raises, stated or as its consequence}. {what resolves it}.
3. The instruction area holds only a header and a flat numbered list.
4. The header holds the skill's purpose.
5. The list holds the steps, one action per step.
6. Run `check-skill.py` beside this file on the created `SKILL.md`, and fix every structural error it reports until it passes.
7. Advise the `skill-name-propose` skill next, which names the skill's folder.
8. Advise the `skill-review` skill next as an optional step, to check whether any step needs a guard beyond the prompt.
