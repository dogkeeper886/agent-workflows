---
description: >-
  A person finds a skill by its name, in one flat list sorted by first word.
  An agent names a skill by its own ideas: it takes the target from a folder,
  a tool or an abstract word, and ends with a verb the person has to look up.
  The name covers part of what the skill does, and skills for one target
  scatter across the list. The person reads every name to find one skill. This
  skill asks the agent to propose a name that a person reads easily and
  remembers, by the steps below.
---

Propose a skill's name:
1. List the skills beside it.
2. Find the skill's scope: the thing the user hands it or its steps work on, in every case the user brings.
3. Start the name with the target, the word people call that thing, in the singular.
4. Narrow a folder or a category to the thing itself, such as "docs" to "readme".
5. Widen a word that leaves out part of the scope, such as "github" to "git".
6. Replace an abstract word with the unit each step works on, such as "phrasing" with "sentence".
7. Replace a means with its purpose, such as "typography" with "visual hierarchy".
8. Set apart a word that means something else in another tool, such as "comment" as "comment marker".
9. Add a part when the target alone leaves the name unclear or siblings share the target.
10. End with one plain verb that covers every use and names an action, not a thing, such as "revise" over "brief".
11. Reuse a sibling's word for the same target or operation.
12. Show the user one skill's scope, target, part, verb and name, and wait for their OK before the next skill.
13. Offer a list of simple words when the user refuses one.
14. Draw the current and new names as `tree` output in two branches, sorted, names only.
15. Rename each folder with `git mv` on the user's OK.
16. Match the skill's header to its verb.
17. Correct each citation, shortened forms included, and leave history as it is.
