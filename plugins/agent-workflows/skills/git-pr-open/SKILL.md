---
name: git-pr-open
description: >-
  An agent opens a pull request by its own ideas. The agent that wrote the
  work grades it done. The self-graded work hides the gap between what was
  asked and what was built. The hidden gap reaches the person who reviews the
  pull request. This skill asks the agent to open a pull request by the steps
  below.
---

Open a pull request:
1. Read the issue, its comments and any session log it links.
2. List each task and decision from the issue, its comments and its session log.
3. Check each item on the list against the branch diff and status, and find what the change left behind.
4. When the review fails, stop and report with the `response-revise` skill.
5. Write the pull request's intro as an SCQA opening structure: {context the reader already agrees with}. {the change that disrupts it}. {the issue it raises, stated or as its consequence}. {what resolves it}.
6. Follow the intro with the answer's details as a list of topic: comment.
7. Review the words with the `sentence-rewrite` skill.
8. Review the look with the `visual-hierarchy-review` skill.
9. Align the intro and each change's proof with the user with the `request-align` skill.
10. Commit the work and push the branch.
11. Open the pull request.
