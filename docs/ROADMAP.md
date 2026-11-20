# Roadmap

The roadmap is a set of gates. A stage is complete only when its acceptance checks pass.

## M0 — Foundation (current)

- [x] Private repository and project documentation
- [x] Bounded agent loop
- [x] Ollama chat adapter
- [x] Explicit tool registry
- [x] Basic tests for tool safety
- [ ] Run tests and verify against a live local Ollama model

**Exit gate:** repeatable local setup, passing tests, and a successful tool-call demonstration.

## M1 — Evaluation

- Define a small, versioned task set.
- Record prompts, model identifiers, tool traces, outcomes, and duration.
- Add deterministic checks where possible.
- Establish a baseline before changing the harness.

**Exit gate:** evaluation runs produce comparable, machine-readable results.

## M2 — Improvement proposals

- Let the agent inspect its own documented architecture.
- Generate specific, testable improvement proposals.
- Require a predicted benefit, cost, risk, and validation plan.
- Do not let the agent apply proposals automatically.

**Exit gate:** proposals can be ranked against evidence and reviewed by a human.

## M3 — Sandboxed modification

- Create isolated workspaces for candidate patches.
- Run tests with time, memory, and network limits.
- Compare candidate results with the baseline.
- Keep the main working tree unchanged during experiments.

**Exit gate:** failed candidates are discarded; successful candidates produce reviewable patches.

## M4 — Controlled recursive loop

- Connect proposal, patch, test, evaluation, and experiment logging.
- Add strict iteration and resource budgets.
- Require human approval before promotion.
- Detect regressions and repeated failed proposals.

**Exit gate:** a complete loop runs reproducibly without bypassing approval.

## M5 — Model-level research

- Study LoRA, fine-tuning, synthetic data, and distillation as separate experiments.
- Compare model changes against the same held-out evaluation set.
- Track compute, data provenance, and regressions.

**Exit gate:** measured gains on held-out tasks, not self-reported improvement.

## Non-goals for the first release

- Autonomous access to the host shell
- Unrestricted network access
- Self-modifying production code
- Automatic model-weight changes
- Claims of AGI or intelligence growth without external evidence
