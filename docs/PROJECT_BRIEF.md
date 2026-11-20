# Project brief

## 1. Purpose

RAH means Recursive Agent Harness. It is an experimental project to study how an AI agent can improve the system around itself through repeated, measured, and controlled engineering cycles.

The first objective is not to build AGI. It is to build a system that can propose and validate improvements to its own harness without confusing activity with progress.

## 2. Core research question

Can an agent use evidence from its own task performance to identify a limitation, propose a change to its tools or workflow, and demonstrate that the change improves performance on tasks it did not use to design the change?

This question must remain falsifiable. A change that only improves a self-reported score is not sufficient evidence.

## 3. Working definition of recursive improvement

A recursive improvement cycle is:

1. Observe performance.
2. Detect a limitation.
3. Form a testable hypothesis.
4. Research possible changes.
5. Produce a candidate change.
6. Run tests in isolation.
7. Evaluate against a baseline and held-out tasks.
8. Record the result.
9. Request approval before promotion.
10. Use the new baseline for a later cycle.

The system may improve its prompts, tools, memory policy, planning process, evaluation process, or orchestration. Model-weight changes are a separate and later research track.

## 4. Initial priorities

- Model-agnostic design.
- Local-first operation where practical.
- Low recurring cost.
- Small, replaceable components.
- Reproducible experiments.
- Explicit permissions and audit logs.
- Human control over persistent changes.

These are priorities, not assumptions that must override measured trade-offs.

## 5. Non-goals

The initial project will not aim to:

- Claim AGI or ASI.
- Give an agent unrestricted access to the host machine.
- Let an agent approve its own changes.
- Modify model weights automatically.
- Optimize only for benchmark scores.
- Run without iteration, time, or compute limits.
- Treat generated code or generated evaluations as trustworthy by default.

## 6. Evidence of success

A useful RAH system should eventually show:

- A stable baseline on a versioned task set.
- Reproducible evaluation results.
- Traceable candidate changes.
- Measurable gains on held-out tasks.
- No unacceptable regression in safety or reliability.
- Clear accounting of time, tokens, and compute.
- The ability to reject changes that fail.

## 7. Quality standard\n\nRAH will use a versioned set of separate quality and safety rubrics. The rubrics cover task performance, reasoning and planning, reliability, security, autonomy and permissions, evaluation integrity, recursive improvement, reproducibility and observability, resource efficiency, maintainability, and privacy. Security, authority, evaluation integrity, privacy, and evidence are hard release gates. A high average score cannot offset a failed gate. See [QUALITY_RUBRICS.md](QUALITY_RUBRICS.md).\n\n## 8. Open questions

These must be resolved during planning:

- Which task domain should the first evaluation set target?
- Which model providers and local runtimes must be supported first?
- Should RAH be a single-agent loop or a set of specialised agents?
- What degree of autonomy is useful at each stage?
- Which resources should be budgeted per experiment?
- What counts as a meaningful improvement?
- How should evaluator bias and benchmark leakage be controlled?
- Which parts of the system may eventually be modified by the agent?
