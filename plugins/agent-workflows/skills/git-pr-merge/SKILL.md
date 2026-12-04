---
description: >-
  An agent merges a pull request by its own ideas. The agent reads "merge it"
  as the approval. The assumed approval lands a result that no person
  checked against the request. A head that moved after the check lands with
  it. This skill asks the agent to merge a pull request by the steps below.
---

Merge a pull request:
1. Align the head commit and its proof against the issue, as its latest aligned comment revises it, with the `request-align` skill.
2. Merge pinned to the confirmed commit.
3. Confirm the merge on the remote default branch.
4. When the merge did not close the issue, close it.
5. Delete the branch on the remote and in the local copy.
6. Report the outcome with the `response-revise` skill.
