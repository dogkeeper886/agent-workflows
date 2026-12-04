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
3. When a task names a change outside the repo's folder that the user's request doesn't name, align it with the user with the `request-align` skill before you hand it out.
4. Hand each task, in order, to a fresh `task-worker` agent with the issue's number, the task and its bar.
5. Hand each result's claim, proof and bar, without the worker's reasoning, to a fresh `change-verifier` agent, take its verdict as the check, and hand a task it fails back to its `task-worker` with what failed.
6. When an agent reports a shift in its understanding, comment on the issue with the `request-align` skill.
7. Post each verdict with its bar and its proof as an issue comment.
8. Loosen a bar only on the user's word.
9. Report the outcome with the `response-revise` skill.
