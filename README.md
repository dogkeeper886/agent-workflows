# agent-workflows

An agent carries a request from an Antigravity session to a merged pull request.
The agent works by its own ideas: it rewrites the request in its own words, grades its
own work done and reads *"merge it"* as approval. The merged work drifts from the
request, and its reasoning stays behind in the session log. This plugin carries the
request by four skills, `git-issue-file`, `git-issue-work`, `git-pr-open` and
`git-pr-merge`, each a short list of steps that stops for a person.

## The four skills

The plugin carries the reasoning from one session to the next in the session log, which
keeps how the agent read the request and thought it through. `git-issue-file` links the log
to the issue. `git-issue-work` reads it and starts with the whole reasoning, so you skip
explaining, correcting and guiding it again. `git-pr-open` checks the work against your
request in the log. `git-pr-merge` merges only the commit you confirmed and deletes the
branch, so the history stays clean.

![The four skills: git-issue-file, git-issue-work, git-pr-open and git-pr-merge carry your request through the session log to a merge](docs/diagrams/png/the-four-skills.png)

### git-issue-file

`git-issue-file` turns a request into an issue whose body is one SCQA intro, rewritten with
`sentence-rewrite` and aligned with `request-align` before it creates the issue. It copies the
session log, secrets masked, into the repo's git-ignored `.sessions/` and names the copy in an
issue comment, so the next agent on this machine reads the reasoning behind the request. When an
action on the log is blocked, it skips the log for a task that finishes in this session, and
tells you when the task needs another session.

    /agent-workflows:git-issue-file the parser drops trailing commas

### git-issue-work

`git-issue-work` reads the issue, its comments and its session log whole, then does the
work and reports the outcome.

    /agent-workflows:git-issue-work 42

### git-pr-open

`git-pr-open` reviews the work against what the issue asked. A failed review stops it with a
report; a passed review aligns the SCQA intro and each change's proof with `request-align`,
then commits, pushes and opens the pull request.

    /agent-workflows:git-pr-open

### git-pr-merge

`git-pr-merge` asks whether you reviewed and tested the pull request at its head commit,
aligns that commit and its proof against the issue with `request-align`, and merges that
commit only on your yes. It then confirms the merge, closes the issue and deletes the branch.

    /agent-workflows:git-pr-merge 43

## Install

Install the native Antigravity plugin from a local clone of this repository:

    agy plugin install ./plugins/agent-workflows

The plugin needs `gh` or `glab`, installed and authenticated, for every step that
touches an issue or a pull request.

## More skills

### Against drift

The agent works by its own ideas, especially when it writes. Its comments drift from
their lines until the next reader edits the logic wrongly. A skill written to hold the
agent to a task drifts too, because the agent writes it by its own ideas, and the drift
grows with every edit. These skills hold a comment and a skill to a short list of steps a
person can review.

![Against drift: comments and skills drift when the agent works by its own ideas, and comment-marker-review, skill-create and skill-review hold them to a short list of steps](docs/diagrams/png/against-drift.png)

- `comment-marker-review` rewrites a config file's comments as each value's options
  or range, so you change a value without reading the program behind it.
- `skill-create` keeps a skill to a name, one description and a flat numbered list of steps,
  checked by `check-skill.py`, so you review it in one read.
- `skill-review` checks a skill's structure with `skill-create`'s `check-skill.py`, reasons
  about its flow and related skills, and recommends the lightest fix for mechanical, grounding
  or boundary gaps.

### Reporting

- `response-revise` opens every report with the verdict and ends it with one next
  step, so you know what to do from the first line.
- `diagram-ascii-draw` redraws the previous response as ASCII diagrams, so you see a
  branch, a loop or a blocked step at a glance.

### Article writing

- `sentence-rewrite` puts each sentence's main character first, so you read a document
  once.
- `doc-visual-review` makes a document's point stand out and stand alone, so you find
  it at a glance.
- `sentence-review` marks each sentence's subject, action, bloat, negatives, hidden
  actions, order and unstated links, rewrites them and checks each rewrite against the
  input, so you see why each sentence changed.
- `diagram-svg-draw` draws each section past 111 words about a process, a structure
  or relationships as an SVG, and links its PNG under the section's first paragraph, so
  you see the shape before you read the words.

### Web UI

- `ui-flow-design` layers a UI's facts and actions from glance to detail and picks a
  layout pattern that fits the app, so the glance surfaces problems and next actions first.
- `ui-style-design` sets a small `rem` typography and spacing scale, an OKLCH or HSL
  surface ladder, optical balance and interactive states before styling views, so the UI
  stays calm and legible in every theme.
- `ui-visual-review` inspects rendered 100%-scale screenshots across states, themes and
  real data with vision and reports findings with `response-revise`, so broken visuals do
  not hide behind valid CSS.

### Code structure

- `code-structure-design` separates use cases and existing code by reason to change into
  the lightest modular layout, names each boundary in plain words and software engineering
  terms and confirms it in ASCII before coding.
- `code-refactor` locks a behavior baseline and splits, decouples and separates config
  from logic in small behavior-preserving steps, so cleanup does not break working code.

### Other

- `request-align` aligns your request, the agent's understanding, the proof and the exact
  output before each publish, so nothing lands before you check it.
- `readme-write` writes a README from the code with an SCQA opening, so a newcomer gets the
  point from the first paragraph.
- `readme-review` checks a README against the code, so the README you ship matches what
  it describes.
- `git-release-notes-write` writes a release's notes as what the current version does, what
  will become a problem, what it costs and what the release provides, so a user knows
  from the first paragraph why to upgrade.
- `test-case-design` draws the user's session from a repo's code as a decision tree and
  writes its suites and case names, so you review what to test before any script exists.
- `doc-audit` maps each Markdown and config file's purpose and what makes it stale or
  drift, then audits each against the repo, so you update or delete a stale file before
  the next agent follows it.
- `skill-name-propose` names a skill by its target, then its verb, so you find a skill by
  what it works on in a sorted list.
