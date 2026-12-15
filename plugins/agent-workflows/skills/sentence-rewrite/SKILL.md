---
name: sentence-rewrite
description: >-
  An agent rewrites a document's phrasing by its own ideas. The agent reads past
  filler, buried central characters, hidden actions and unstated links, or
  applies one rule to every sentence until a sentence claims what the writer
  never wrote. The loose words cost the reader a second read, and the changed
  claim misleads them. This skill asks the agent to rewrite a document's
  phrasing by the steps below.
---

Rewrite sentences:
1. On the input text, skip headings, code blocks, block quotes and commands, and the words inside code spans, quotations, link text and image alt text.
2. On the remaining sentences, cut redundancy and bloat.
3. On the step 2 result, rewrite each sentence so its central character is the subject and its action is the verb.
4. On the step 3 result, rewrite each negative sentence in its affirmative form, and keep a negative that sets up a contrast or corrects a belief.
5. On the step 4 result, rewrite each sentence with a nominalization that hides an action, so the action is a verb.
6. On the step 5 result, rewrite each sentence to open with what the reader already met and end with what is new.
7. On the step 6 result, state each cause or condition the text implies but leaves unstated within a sentence, with because, since or if… then.
8. On the step 7 result, compare each sentence with its input sentence, and restore each claim, logical relation, speaker, strength, tense, person (I, we, you) and pronoun antecedent that the rewrite changed, or added without the input implying it.
9. Output the step 8 result with the skipped parts in place.
