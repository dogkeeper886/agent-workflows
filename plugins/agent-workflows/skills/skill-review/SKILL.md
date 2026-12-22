---
name: skill-review
description: >-
  A skill lists steps for one task, and often works in a pair or flow with
  other skills. Reviewing a skill sentence by sentence misses the business
  logic across related skills, overlooks controls already in place and leads
  to weak or duplicate guards. Because vague checks stay vague and real
  handoff gaps go unseen, the workflow still drifts. This skill asks the
  agent to review a skill by reasoning about its flow, contracts and guards
  by the steps below.
---

Review a skill:
1. Read the target `SKILL.md`, its scripts and templates, and the sibling, paired, upstream or downstream skills it works with.
2. Run `skill-create`'s `check-skill.py` on the target `SKILL.md`, and check its SCQA description against the `skill-create` skill.
3. Map the skill's flow and business logic above its wording: its sources of truth, outputs, handoffs to or from related skills, and the invariants that must hold.
4. Find mechanical gaps where a step asks the agent to count, parse, mask, format or diff-check something a small script can verify deterministically.
5. Find grounding gaps where a review or validation step compares work against a source of truth vaguely instead of first extracting an explicit checklist or inventory from the source of truth, not from the work.
6. Find boundary gaps where an external or irreversible step can cause real harm if skipped.
7. For each real gap, pick the lightest fit: a deterministic script, an explicit checklist or inventory step, moving the check to a paired validator skill, or a hook or self-contained subagent only when lighter fits cannot hold.
8. Drop theoretical or low-value guards whose friction or maintenance outweighs the realistic risk, and keep those steps as prompts.
9. Drop any proposed guard that duplicates a control already in the flow or host (such as `request-align`, a paired validator skill, an existing script or sandbox prompts).
10. Show the mapped flow, each real gap and its recommended fit in a table and report with the `response-revise` skill.
11. Align what you propose to change with the user using the `request-align` skill before editing any skill or adding a script or hook, and act only on what they agree to.
