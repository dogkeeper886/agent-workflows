---
name: ui-style-design
description: >-
  Most web UIs are text, surfaces and controls that users scan for hierarchy,
  grouping and state. An agent styles a UI component by component: it picks
  random pixel sizes, hardcoded hex colors, equal gaps between unrelated groups
  and uniform padding around text controls. The screen feels cramped and flat,
  secondary text competes with the point, and light and dark modes lose surface
  depth. This skill asks the agent to set a small, consistent visual system and
  optical layout rules before styling views by the steps below.
---

Design a UI's style:
1. Confirm the runtime choices with the user or inherit them from the repo: target density, theme mode, primary brand hue and existing CSS or component framework, adapting to existing tokens instead of replacing them.
2. Set a `rem` typography scale with one base size of 14px or 16px and at most two or three steps, let line height supply natural text breathing room, and style elements by visual priority rather than HTML tag level.
3. Set a `rem` spacing scale in 0.25rem steps that collapses to three or four working tokens, starting with generous whitespace and tightening only where needed.
4. Define semantic color tokens in OKLCH, or HSL when constrained: a three-step neutral surface ladder where lighter always reads as higher in both dark and light modes, primary and muted text shades that avoid harsh pure extremes, one primary brand color and semantic status colors with low chroma on surfaces.
5. Separate elevated or interactive surfaces with subtle borders, a light top highlight and layered short and long shadows instead of heavy borders everywhere.
6. Enforce grouping and optical balance on every view and control: keep inner spacing smaller than outer spacing and container padding, give horizontal text controls two to three times wider horizontal than vertical padding, equalize sibling row heights and card widths with flex or grid, and match nested border radius to padding.
7. Style every interactive and data state explicitly: active or selected, hover, keyboard focus, disabled, loading, empty and error.
8. Check text and control contrast across every enabled theme against WCAG AA (4.5:1 for normal text and 3:1 for large text and UI controls), especially muted labels and primary actions, and replace any ad-hoc hex or pixel values in the views you style with the defined tokens.
