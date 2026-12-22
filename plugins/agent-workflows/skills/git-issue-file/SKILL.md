---
name: git-issue-file
description: >-
  An agent files an issue by its own ideas. The agent rewrites each request
  in its own words. The rewritten request shifts the intent before anyone
  notices. The shifted issue drops the reasoning behind it. A cold agent
  picks the issue up and builds the shifted intent. The session log that
  carries the reasoning can also carry a secret into a public repository. This
  skill asks the agent to file an issue by the steps below.
---

File an issue:
1. Open the issue with an SCQA opening structure: {context the reader already agrees with}. {the change that disrupts it}. {the issue it raises, stated or as its consequence}. {what resolves it}.
2. Rewrite the step 1 result with the `sentence-rewrite` skill.
3. Align the step 2 result with the user with the `request-align` skill before you create the issue.
4. Ensure the created issue holds only one section, the step 2 result.
5. Ensure the repo's `.gitignore` holds `.sessions/`.
6. Run `copy-session-log.py` beside this file on `$ANTIGRAVITY_APP_DATA_DIR/brain/$ANTIGRAVITY_CONVERSATION_ID/.system_generated/logs/transcript.jsonl` and `.sessions/$ANTIGRAVITY_CONVERSATION_ID.jsonl` to check `.gitignore`, copy the log and mask access tokens, emails, IPs, private hosts and local usernames.
7. Mask any remaining value in the copy that grants access or identifies a person, a device or a private network.
8. Name the copy's path in an issue comment.
9. When an action on the log is blocked and the task can finish in the current session, skip the log.
10. When an action on the log is blocked and the task needs to cross sessions, tell the user.
