# RAH — Recursive Agent Harness

RAH is a research and planning project. Its long-term goal is to explore controlled recursive improvement in AI agents.

**This repository is intentionally planning-only.** It contains no executable application code. A separate implementation agent will build the software from the plans after the project goals, constraints, and architecture are sufficiently clear.

## Project direction

RAH should eventually support an agent that can:

1. Understand its own architecture and operating limits.
2. Identify a specific weakness from observed evidence.
3. Research and propose a change.
4. Test the change in an isolated environment.
5. Compare the result against a fixed baseline.
6. Keep, reject, or revise the change based on evidence.
7. Repeat this process within explicit resource and permission limits.

This is a research direction, not a claim that self-modification creates intelligence or leads to AGI.

## Planning documents

- [Project brief](docs/PROJECT_BRIEF.md) — purpose, boundaries, success criteria, open questions.
- [Architecture plan](docs/ARCHITECTURE.md) — conceptual system design and trust boundaries.
- [Roadmap](docs/ROADMAP.md) — staged development gates.
- [Decision log](docs/DECISIONS.md) — recorded choices and unresolved decisions.
- [Experiment log](docs/EXPERIMENT_LOG.md) — format for future evidence.
- [Quality and safety rubrics](docs/QUALITY_RUBRICS.md) — measurable evaluation criteria, release gates, and experiment protocol.\n- [Implementation handoff](docs/IMPLEMENTATION_HANDOFF.md) — instructions for the agent that will build the software.

## Working rules

- Plan before implementation.
- Do not add executable code to this repository during the planning phase.
- Separate the agent that proposes changes from the system that evaluates them.
- Keep a fixed evaluation set to detect regressions.
- Require human approval before a candidate change affects the trusted system.
- Prefer local-first and low-cost options, but do not make them hard architectural limits.
- Record assumptions and uncertainty. Do not present guesses as decisions.

## Current status

**Planning phase.** No implementation has been approved. See the roadmap for the next planning gates.
