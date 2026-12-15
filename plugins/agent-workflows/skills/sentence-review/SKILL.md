---
name: sentence-review
description: >-
  An agent fixes a text's phrasing by its own ideas. The agent hands back only
  the rewrite. The rewrite hides which subject, action, filler, negative,
  hidden action, sentence order or unstated link it changed, and whether the
  change kept what the writer claimed. The reader can neither check the rewrite
  nor learn from it. This skill asks the agent to review a text's phrasing by
  the steps below.
---

Review sentences:
1. On the input text, skip headings, code blocks, block quotes and commands, and the words inside code spans, quotations, link text and image alt text.
2. On the remaining sentences, bold each sentence's subject and put its action in a code span.
3. On the step 2 result, strike through redundancy and bloat.
4. Output the step 3 result with its marks and strike-throughs in a quote block under "Bloat struck", then a clean version with the struck words removed and no marks under "Clean".
5. On the step 4 clean output, bold the character that should be central and put its action in a code span, when it has one.
6. On the step 5 result, strike through each sentence with its central character outside the subject and put its rewrite after it, with the character as the subject and its action as the verb.
7. Output the step 6 result with its marks and strike-throughs in a quote block under "Central characters", then a clean version with the struck sentences removed and no marks under "Subjects".
8. On the step 7 clean output, strike through each negative sentence and put its affirmative rewrite after it, and keep a negative that sets up a contrast or corrects a belief.
9. Output the step 8 result with its marks and strike-throughs in a quote block under "Negatives rewritten", then a clean version with the struck sentences removed and no marks under "Affirmative".
10. On the step 9 clean output, strike through each sentence with a nominalization that hides an action and put its verb rewrite after it.
11. Output the step 10 result with its marks and strike-throughs in a quote block under "Nominalizations", then a clean version with the struck sentences removed and no marks under "Verbs".
12. On the step 11 clean output, strike through each sentence that opens with something new and put its rewrite after it, opening with what the reader already met and ending with what is new.
13. Output the step 12 result with its marks and strike-throughs in a quote block under "Old to new", then a clean version with the struck sentences removed and no marks under "Flow".
14. On the step 13 clean output, strike through each sentence that implies a cause or condition it leaves unstated and put its rewrite after it, stating the link within the sentence with because, since or if… then.
15. Output the step 14 result with its marks and strike-throughs in a quote block under "Links stated", then a clean version with the struck sentences removed and no marks under "Logic".
16. On the step 15 clean output, compare each sentence with its input sentence, strike through each sentence whose claim, logical relation, speaker, strength, tense, person (I, we, you) or pronoun antecedent the rewrite changed, or added without the input implying it, and put the restored sentence after it.
17. Output the step 16 result with its marks and strike-throughs in a quote block under "Restored", then a clean version with the struck sentences removed, no marks and the skipped parts in place under "Final".
