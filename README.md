# agent-workflows

An agent carries a request from a Claude Code session to a merged pull request.
The agent works by its own ideas: it rewrites the request in its own words, grades its
own work done and reads *"merge it"* as approval. The merged work drifts from the
request, and its reasoning stays behind in the session log. This plugin carries the
request by four skills, `file-issue`, `do-task`, `open-pr` and `land-pr`, each a short
list of steps that stops for a person.

## The four skills

The plugin carries the reasoning from one session to the next in the session log, which
keeps how the agent read the request and thought it through. `file-issue` links the log
to the issue. `do-task` reads it and starts with the whole reasoning, so you skip
explaining, correcting and guiding it again. `open-pr` checks the work against your
request in the log. `land-pr` merges only the commit you confirmed and deletes the
branch, so the history stays clean.

![The four skills: file-issue, do-task, open-pr and land-pr carry your request through the session log to a merge](docs/diagrams/png/the-four-skills.png)

### file-issue

`file-issue` turns a request into an issue whose body is one SCQA intro, rewritten with
`rewrite-phrasing`. It copies the session log, secrets masked, into the repo's git-ignored
`.sessions/` and names the copy in an issue comment, so the next agent on this machine reads
the reasoning behind the request. When an action on the log is blocked, it skips the log for
a task that finishes in this session, and tells you when the task needs another session.

    /agent-workflows:file-issue the parser drops trailing commas

### do-task

`do-task` reads the issue, its comments and its session log whole, then does the work and
reports the outcome.

    /agent-workflows:do-task 42

### open-pr

`open-pr` reviews the work against what the issue asked. A failed review stops it with a
report; a passed review commits, pushes and opens the pull request with an SCQA intro.

    /agent-workflows:open-pr

### land-pr

`land-pr` asks whether you reviewed and tested the pull request at its head commit, and
merges that commit only on your yes. It then confirms the merge, closes the issue and
deletes the branch.

    /agent-workflows:land-pr 43

## Install

The plugin installs from this repository, which is its own marketplace:

    /plugin marketplace add dogkeeper886/agent-workflows
    /plugin install agent-workflows@agent-workflows

The plugin needs `gh` or `glab`, installed and authenticated, for every step that
touches an issue or a pull request.

## More skills

### Against drift

The agent works by its own ideas, especially when it writes. Its comments drift from
their lines until the next reader edits the logic wrongly. A skill written to hold the
agent to a task drifts too, because the agent writes it by its own ideas, and the drift
grows with every edit. These skills hold a comment and a skill to a short list of steps a
person can review.

![Against drift: comments and skills drift when the agent works by its own ideas, and reviewing-script-comments and skill-structure hold them to a short list of steps](docs/diagrams/png/against-drift.png)

- `reviewing-script-comments` rewrites a config file's comments as each value's options
  or range, so you change a value without reading the program behind it.
- `skill-structure` keeps a skill to one description and a list of steps, so you review
  it in one read.

### Reporting

- `reporting-outcomes` opens every report with the verdict and ends it with one next
  step, so you know what to do from the first line.
- `draw-ascii-diagrams` redraws the previous response as ASCII diagrams, so you see a
  branch, a loop or a blocked step at a glance.

### Article writing

- `rewrite-phrasing` puts each sentence's main character first, so you read a document
  once.
- `reviewing-typography` makes a document's point stand out and stand alone, so you find
  it at a glance.
- `studying-phrasing` marks each sentence's subject, action, bloat, negatives and hidden
  actions, then rewrites them, so you see why each sentence changed.
- `draw-svg-diagrams` draws each section past 111 words about a process, a structure
  or relationships as an SVG, and links its PNG under the section's first paragraph, so
  you see the shape before you read the words.

### Other

- `gen-readme` writes a README from the code with an SCQA opening, so a newcomer gets the
  point from the first paragraph.
- `review-readme` checks a README against the code, so the README you ship matches what
  it describes.
- `write-release-notes` writes a release's notes as what the current version does, what
  will become a problem, what it costs and what the release provides, so a user knows
  from the first paragraph why to upgrade.
- `outline-test-cases` draws the user's session from a repo's code as a decision tree and
  writes its suites and case names, so you review what to test before any script exists.
- `audit-docs` maps each Markdown and config file's purpose and what makes it stale or
  drift, then audits each against the repo, so you update or delete a stale file before
  the next agent follows it.
- `design-visual-flow` layers a visual's facts from a glance to detail and folds what is
  fine into counts, so the glance shows you only the problems.
- `remove-stale-files` deletes what earlier versions of this plugin left behind, so an
  old file stops answering the next agent.
