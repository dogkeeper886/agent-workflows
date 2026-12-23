---
name: code-structure-design
description: >-
  As a script, frontend or pipeline grows, editable prompts, config, core
  logic and external I/O tangle. An agent asked to structure or split the code
  guesses the user's intent, adds premature scale-only patterns or changes code
  before the user agrees on the boundaries. Because the agent guesses and adds
  those patterns, the codebase becomes harder to edit and over-complicated for
  its size. This skill asks the agent to design the lightest module and
  pipeline boundaries from use cases and existing code before editing by the
  steps below.
---

Design a codebase's structure:
1. Read the user's use cases and, when code already exists, read the entry points, modules, config and tests rather than guessing from docs.
2. List what the system does, what humans edit often (such as prompts, rules, schemas or settings), what external I/O or tools it touches and what it must observe, log or resume across runs.
3. Group responsibilities by reason to change into four buckets only where each exists: editable config and templates, stable core logic or pipeline stages with dependencies pointing inward, external I/O or harness adapters (such as transport, storage, logging, metering or checkpoints) and shared internal services only when two or more modules share the same logic.
4. Pick the lightest architecture pattern that fits the scale, preferring a modular monolith, externalized config, inward core with adapters, a pipeline or harness wrapper, a client-shaped API adapter or plugin hooks where earned, and rejecting scale-only patterns such as microservices, micro-frontends, event brokers, CQRS or an API gateway unless team or traffic constraints demand them.
5. Propose one or two module or file layouts, naming each boundary in plain words alongside its standard software engineering term and stating its tradeoff.
6. Draw the pipeline, module boundaries and dependency direction in the session with the `diagram-ascii-draw` skill.
7. Wait for the user to approve the chosen layout before writing or refactoring code.
