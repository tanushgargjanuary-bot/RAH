# Roadmap

RAH is in the planning phase. Each stage has an exit gate. Do not implement later stages before the earlier evidence exists. All stage reviews must use [the quality and safety rubrics](QUALITY_RUBRICS.md). Hard release gates cannot be averaged away.

## P0 — Define the research target (current)

- [ ] Choose the first task domain.
- [ ] Define what a successful task result means.
- [ ] Define a small initial evaluation set.
- [ ] Define local and remote model constraints.
- [ ] Set time, token, and compute budgets.
- [ ] Define permissions and human approval rules.
- [ ] Set stage-specific rubric thresholds and regression limits.
- [ ] Define the initial threat model and data classes.
- [ ] Record the decisions in the decision log.

**Exit gate:** a clear project brief and measurable first objective.

## P1 — Specify the minimum architecture

- [ ] Choose the smallest set of components needed for the first objective.
- [ ] Define component interfaces and data flow.
- [ ] Define trace and experiment formats.
- [ ] Define model adapter requirements.
- [ ] Define the isolation strategy for candidate changes.
- [ ] Review threat model and failure modes.

**Exit gate:** an implementation-ready specification with explicit open issues.

## P2 — Build the baseline agent

A separate implementation agent will build this stage from the approved specification.

- [ ] Basic agent runtime.
- [ ] Limited tool registry.
- [ ] Model gateway for the selected runtime.
- [ ] Task trace capture.
- [ ] Automated tests and setup instructions.

**Exit gate:** reliable baseline task execution with reproducible traces.

## P3 — Build evaluation

- [ ] Versioned task set.
- [ ] Independent scoring.
- [ ] Regression checks.
- [ ] Held-out tasks.
- [ ] Resource and reliability metrics.

**Exit gate:** repeated evaluation runs produce comparable results.

## P4 — Add improvement proposals

- [ ] Analyse failures and performance traces.
- [ ] Generate testable hypotheses.
- [ ] Research possible solutions.
- [ ] Estimate expected benefit, cost, and risk.
- [ ] Require review before candidate generation.

**Exit gate:** proposals are specific, evidence-based, and testable.

## P5 — Add isolated candidate experiments

- [ ] Create isolated candidate workspaces.
- [ ] Apply one controlled change at a time.
- [ ] Run tests under resource limits.
- [ ] Compare with baseline and held-out tasks.
- [ ] Preserve artifacts and experiment records.

**Exit gate:** candidates can be accepted or rejected using evidence.

## P6 — Controlled recursive improvement

- [ ] Connect observation, proposal, experiment, and review.
- [ ] Set strict iteration and resource budgets.
- [ ] Detect repeated failed proposals.
- [ ] Require human approval for promotion.
- [ ] Support rollback.

**Exit gate:** the cycle runs repeatedly without bypassing its controls.

## P7 — Model-level research

Only after harness-level improvement is measurable:

- [ ] Evaluate prompt and context changes separately.
- [ ] Study synthetic data and distillation.
- [ ] Study LoRA and fine-tuning.
- [ ] Compare against held-out tasks.
- [ ] Track compute cost and regressions.

**Exit gate:** gains are measured on tasks not used to create the change.
