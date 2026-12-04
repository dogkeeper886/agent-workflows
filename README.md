# agent-workflows

An agent carries a request from a Claude Code session to a merged pull request.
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
`sentence-rewrite`, and shows it to you before it posts. It copies the session log, secrets
masked, into the repo's git-ignored `.sessions/` and names the copy in an issue comment, so
the next agent on this machine reads the reasoning behind the request. When an action on the
log is blocked, it skips the log for a task that finishes in this session, and tells you
when the task needs another session.

    /agent-workflows:git-issue-file the parser drops trailing commas

### git-issue-work

`git-issue-work` reads the issue, its comments and its session log whole, then does the
work without stopping, proves each change on the real artifact and reports the outcome. It
stops only to comment when its understanding of the request shifts, and before an action
meant to change something outside the repo's folder.

    /agent-workflows:git-issue-work 42

### git-pr-open

`git-pr-open` reviews the work against what the issue asked. A failed review stops it with a
report; a passed review shows you the SCQA intro and its proof, then commits, pushes and
opens the pull request on your yes.

    /agent-workflows:git-pr-open

### git-pr-merge

`git-pr-merge` shows you the pull request's head commit and its proof against the issue, and
merges that commit only on your yes. It then confirms the merge, closes the issue and
deletes the branch.

    /agent-workflows:git-pr-merge 43

## The lead agent

`request-lead` holds your request and the verdicts in the session you talk to, and it
edits no code and runs no product, so its goal stays clear of build and test output.
Its `task-delegate` skill splits an issue into tasks, each with a bar, and hands each task
to a fresh `task-worker` agent that works it with `git-issue-work` and publishes nothing. A
fresh `change-verifier` agent re-checks each proof against its bar with `change-verify`,
without the worker's reasoning, and the lead posts each verdict on the issue; only you
loosen a bar. The lead alone publishes, at the stops `request-align` sets. Start a session
as the lead:

    claude --agent request-lead

or start every session in a repo as the lead with `"agent": "request-lead"` in the repo's
`.claude/settings.json`.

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

![Against drift: comments and skills drift when the agent works by its own ideas, and comment-marker-review and skill-schema-apply hold them to a short list of steps](docs/diagrams/png/against-drift.png)

- `comment-marker-review` rewrites a config file's comments as each value's options
  or range, so you change a value without reading the program behind it.
- `skill-schema-apply` keeps a skill to one description and a list of steps, so you review
  it in one read.

### Reporting

- `response-revise` opens every report with the verdict and ends it with one next
  step, so you know what to do from the first line.
- `request-align` lines up your request, the agent's understanding and the result before
  each issue, comment, pull request and merge, so you catch a misreading before it is
  published.
- `diagram-ascii-draw` redraws the previous response as ASCII diagrams, so you see a
  branch, a loop or a blocked step at a glance.

### Article writing

- `sentence-rewrite` puts each sentence's main character first, so you read a document
  once.
- `visual-hierarchy-review` makes a document's point stand out and stand alone, so you find
  it at a glance.
- `sentence-review` marks each sentence's subject, action, bloat, negatives, hidden
  actions, order and unstated links, rewrites them and checks each rewrite against the
  input, so you see why each sentence changed.
- `diagram-svg-draw` draws each section past 111 words about a process, a structure
  or relationships as an SVG, and links its PNG under the section's first paragraph, so
  you see the shape before you read the words.

### Other

- `readme-write` writes a README from the code with an SCQA opening, so a newcomer gets the
  point from the first paragraph.
- `readme-review` checks a README against the code, so the README you ship matches what
  it describes.
- `git-release-notes-write` writes a release's notes as what the current version does, what
  will become a problem, what it costs and what the release provides, so a user knows
  from the first paragraph why to upgrade.
- `verification-write` writes a repo's own `product-verify` skill, with a feature list in
  the user's words and a driver that runs and measures the product the same way each time,
  so an agent proves a change on the product instead of guessing.
- `verification-review` runs that skill's driver on each feature and updates it to match
  the code, so the proof does not pass a feature that changed.
- `test-case-design` draws the user's session from a repo's code as a decision tree and
  writes its suites and case names, so you review what to test before any script exists.
- `doc-audit` maps each Markdown and config file's purpose and what makes it stale or
  drift, then audits each against the repo, so you update or delete a stale file before
  the next agent follows it.
- `visual-flow-design` layers a visual's facts from a glance to detail and folds what is
  fine into counts, so the glance shows you only the problems.
- `skill-name-propose` names a skill by its target, then its verb, so you find a skill by
  what it works on in a sorted list.
