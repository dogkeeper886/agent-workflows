---
name: skill-name-propose
description: >-
  A person finds a skill by its name, in one flat list sorted by first word.
  An agent names a skill by its own ideas: it takes the target from a folder,
  a tool or an abstract word, ends with a verb the person has to look up, or
  replaces a name that already works. The name covers part of what the skill
  does, and skills for one target scatter across the list. The person reads
  every name to find one skill. This skill asks the agent to keep a name that a
  person reads easily and remembers, or propose one, by the steps below.
---

Propose a skill's name:
1. List the skills beside it.
2. Find the skill's scope: the thing the user hands it or its steps work on, in every case the user brings.
3. Read the skill's family: the siblings that share its first word, and the flow its verb is a step of.
4. Start the name with the target, the word people call that thing, in the singular.
5. Narrow a folder or a category to the thing itself when no other word in the name names it, such as "docs" to "readme".
6. Widen a word that leaves out part of the scope, such as "github" to "git".
7. Replace an abstract word with the unit each step works on, such as "phrasing" with "sentence".
8. Replace a means with its purpose, such as "typography" with "visual hierarchy".
9. Set apart a word that means something else in another tool, such as "comment" as "comment marker".
10. Add a part when the target alone leaves the name unclear or siblings share the target.
11. End with one plain verb that covers every use and names an action, not a thing, such as "revise" over "brief".
12. Reuse a sibling's word for the same target or operation.
13. Recommend one outcome: keep the name, or rename it when you can name the step it fails and how that misleads the person.
14. Show the user one skill's scope, target, part, verb, outcome and name, and wait for their OK before the next skill.
15. Keep the current name when the user refuses the change.
16. Offer a list of simple words when the user refuses one word.
17. Draw the current and new names as `tree` output in two branches, sorted, names only.
18. Rename each folder with `git mv` on the user's OK.
19. Match the skill's header to its verb.
20. Correct each citation, shortened forms included, and leave history as it is.
21. Run `scripts/check-names.sh` from the repo root when the repo has one, and fix every unresolved citation it reports.
