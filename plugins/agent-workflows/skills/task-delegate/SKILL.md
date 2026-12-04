---
description: >-
  An agent works an issue in the session that holds the request. A long issue
  fills that session with code, build output and test output, and the agent
  that builds each change also grades it. The goal drifts as the context
  fills, and the self-graded proof hides the drift until the user checks it.
  This skill asks the agent to hold the request and hand each task to a fresh
  agent by the steps below.
---

Delegate an issue's tasks:
1. Read the issue, its comments and any session log it links.
2. Split the issue into tasks, each with a bar: the output, test result or measurement that proves the task done.
3. Hand each task, in order, to a fresh agent with the issue's number, the task and its bar, and ask it to work the task with the `git-issue-work` skill, report its proof and any shift in its understanding to you, and publish nothing.
4. Check each result's proof against its bar, and hand a task that misses its bar back to its agent with what missed it.
5. When an agent reports a shift in its understanding, comment on the issue with the `request-align` skill.
6. Post each verdict with its bar and its proof as an issue comment.
7. Loosen a bar only on the user's word.
8. Report the outcome with the `response-revise` skill.
