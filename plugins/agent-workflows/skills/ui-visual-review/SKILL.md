---
name: ui-visual-review
description: >-
  A web UI succeeds only when human eyes read its hierarchy, grouping and
  states at real scale. An agent reviews a web UI by reading its HTML and CSS
  code, where valid rules hide competing focal points, cramped spacing, faint
  muted labels and overflowing real data. The broken visual reaches the user
  unnoticed. This skill asks the agent to inspect rendered screenshots at 100%
  scale with vision and report findings by the steps below.
---

Review a UI visually:
1. Capture or open rendered screenshots of the UI at 100% scale for its target viewports, covering the default view, key interactive states, every enabled theme and real or stress data such as long labels, zero and large counts, empty views and error states.
2. When no rendered view can be captured or supplied, stop and report `BLOCKED` with the `response-revise` skill instead of guessing from HTML or CSS.
3. Check focal point and hierarchy at 100% scale: verify one clear focal point stands out first, secondary metadata stays dimmed and no two elements compete.
4. Check grouping: verify every label, icon, button and section visibly belongs to its group, with inner gaps smaller than outer gaps and container padding.
5. Check breathing room and optical balance: spot cramped tension, bloated vertical button padding, uneven sibling row heights or card widths, and awkward border radius.
6. Check orientation and affordance: verify active location or selection, primary action, clickable controls and semantic status indicators read unambiguously at a glance.
7. Check surface depth and legibility: verify lighter surfaces consistently read as higher in each theme and every text element, muted label and badge stays crisp and readable.
8. Check dynamic data resilience: verify long strings, large numbers, dense lists, empty states and errors wrap or truncate cleanly without clipping or overlap.
9. Report with the `response-revise` skill, tying each finding to its screenshot, the step it failed and its smallest concrete fix.
