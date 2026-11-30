---
description: >-
  A person finds a skill by its name, in one flat list sorted by first word.
  An agent names a skill by its own ideas, with the verb first or a new word
  for an action another skill already names. Skills for one target then
  scatter across the list, and one action hides under several words. The
  person reads every name to find one skill. This skill asks the agent to
  name a skill by the steps below.
---

Name a skill:
1. List the skills beside it.
2. Start with the target: the repo folder whose files it changes or checks, else the outside system it changes.
3. Add a part when the target alone leaves the name unclear.
4. End with one verb that matches the skill's header.
5. Reuse a sibling's verb for the same operation, such as `verify`.
6. Ask the user before adding a new target or verb.
7. Keep the name of a skill that has no target.
8. Show the user the name in a table of targets and verbs, and wait for their OK.
9. Rename the folder with `git mv`.
10. Correct each citation, shortened forms included, and leave history as it is.
