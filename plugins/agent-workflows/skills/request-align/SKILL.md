---
description: >-
  An agent publishes an issue, a comment, a pull request or a merge, or hands
  out a task, by its own ideas. The agent publishes what it understood, and its
  understanding drifts from the request. Each publish carries the drift into
  the next. The user finds the drift only in the merged result. This skill asks
  the agent to align the request, its understanding and the result with the
  user before it publishes anything or hands out a task by the steps below.
---

Align the request, the understanding and the result:
1. Quote the user's request in their own words, from the session or its log.
2. State what you understood the request to ask, in one sentence.
3. State the result and its proof, or how you will prove the result when none exists yet.
4. Name each gap between the request, the understanding and the result.
5. Show the exact text, diff or commit you will publish or hand out.
6. Ask the user outright whether to publish or hand out as shown, and do it only on a yes.
7. When the user corrects the understanding or the text, revise it the way the calling skill wrote it, and align again from this skill's step 2.
8. After you publish or hand out what you showed, propose once a check or a skill edit that would have caught each misreading the user corrected.
