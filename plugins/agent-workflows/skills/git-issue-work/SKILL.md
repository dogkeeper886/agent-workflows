---
description: >-
  An agent works an issue by its own ideas. The agent starts before it reads
  the issue whole. The work reaches review in a state the reviewer has to
  guess. This skill asks the agent to work an issue by the steps below.
---

Work an issue:
1. Read the issue, its comments and any session log it links.
2. Do the work without asking the user, except by step 4 and before an action meant to change something outside the repo's folder.
3. Prove each change on the real artifact: run it, test it or capture its output, with the repo's `product-verify` skill when it has one.
4. When your understanding of the request shifts, comment on the issue with the `request-align` skill.
5. Report the outcome with the `response-revise` skill.
