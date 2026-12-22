---
name: skill-review
description: >-
  A skill lists the steps an agent follows to carry out a task. Some steps beg
  the main agent to obey a rule, check its own output, handle untrusted input
  or hold back an external action without a separate check. Because context
  compaction, prompt injection or ordinary mistakes can make the agent skip
  those steps, begged rules fail silently, while hard restrictions fit only
  some steps. This skill asks the agent to review a skill for structure and
  prompt begging and recommend optional guards by the steps below.
---

Review a skill:
1. Read the target `SKILL.md` and any scripts, templates or hooks it already uses.
2. Run `skill-create`'s `check-skill.py` on the target `SKILL.md`, and check its SCQA description against the `skill-create` skill.
3. Identify each step that relies on prompt begging: asking the main agent to self-enforce a rule, verify its own output, handle untrusted input or hold back an external or irreversible action without a separate check.
4. For each begging step, name what breaks if skipped and when a check must fire: pre-read, pre-execution or post-execution.
5. Recommend a deterministic check or gate (script, hook, wrapper or permission boundary) when the rule is mechanically checkable or the action is irreversible.
6. Recommend an isolated subagent only when a deterministic check does not fit and verification context is self-contained in artifacts, or when read-only isolation is needed for untrusted input.
7. Recommend a human gate (`request-align` or explicit confirmation) when intent is ambiguous, context lives in chat or an irreversible action has no hook.
8. Recommend keeping the step as an agent prompt when automation is brittle, context loss hurts accuracy or cost outweighs risk.
9. Show the findings and recommendations in a table and report with the `response-revise` skill.
10. Align what you propose to change with the user using the `request-align` skill before editing the skill or adding any script or hook, and act only on what they agree to.
