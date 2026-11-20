# Implementation handoff

This document is for the agent that will implement RAH after the planning phase.

## Current repository state

This is a planning-only repository. It must not contain executable application code until the planning owner approves the implementation phase.

## Read first

1. [README](../README.md)
2. [Project brief](PROJECT_BRIEF.md)
3. [Architecture plan](ARCHITECTURE.md)
4. [Roadmap](ROADMAP.md)
5. [Decision log](DECISIONS.md)

## Implementation instructions

- Do not assume that every proposed component is required for the first milestone.
- Do not implement the whole roadmap in one pass.
- Start only after P0 and P1 have passed their exit gates.
- Build the smallest baseline that tests the agreed research objective.
- Follow accepted decisions. Flag conflicts instead of guessing.
- Keep provider integrations replaceable.
- Add tests, setup instructions, and threat-model notes with each implementation chunk.\n- Map each implementation milestone to the applicable rubrics in [QUALITY_RUBRICS.md](QUALITY_RUBRICS.md).\n- Never report a single aggregate quality score without the individual rubric scores and gate status.
- Do not add unrestricted shell, filesystem, or network access.
- Do not implement self-modification before the evaluation and isolation requirements are defined.
- Do not claim that a change improves intelligence without independent evidence.
- Record deviations and new decisions in the decision log.

## Required handoff output

Before coding, return:

1. A concise understanding of the objective.
2. The proposed first implementation scope.
3. The component boundaries and interfaces.
4. The security and isolation plan.
5. The tests and acceptance criteria.
6. Any unresolved decisions that block implementation.

Wait for approval if the proposed scope changes the project direction or its safety boundaries.
