---
name: ui-flow-design
description: >-
  Human attention is limited, so a user wants the problem or next action first.
  An agent designs a UI by its own ideas: it puts every fact on one screen,
  forces one fixed layout onto every app, shows full detail on every click and
  repeats a fact wherever it fits. The facts flood the screen, and the user
  hunts for what matters. This skill asks the agent to layer a UI's facts and
  actions from glance to detail, pick a layout pattern that fits the app and
  confirm the flow before building by the steps below.
---

Design a UI's flow:
1. List each fact and user action the view must support.
2. Group the facts and actions by kind.
3. Give each fact one layer: glance, preview, detail or alternate view.
4. Fold each healthy or routine fact into a count or an indicator, so the glance surfaces problems and pending actions first.
5. Pick a layout pattern that fits the app with the user, such as a list with a detail pane, a tree or table with a drawer, or a topology with a filter lens, instead of forcing one fixed layout.
6. Place primary actions where users expect them, and keep each fact in one layer only.
7. Draw the flow and layer split in the session with the `diagram-ascii-draw` skill.
8. Wait for the user to approve the flow before building it.
