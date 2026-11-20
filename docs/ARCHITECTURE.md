# Architecture plan

**Status: conceptual. No architecture is implemented or frozen.**

## 1. Design goals

- Keep model providers replaceable.
- Separate task execution from improvement research.
- Separate proposal generation from evaluation.
- Make experiments reproducible.
- Restrict candidate changes to isolated environments.
- Make every accepted change traceable and reversible.

## 2. Proposed logical components

These are planning concepts, not committed implementation modules.

| Component | Responsibility |
|---|---|
| Orchestrator | Manage tasks, budgets, and workflow state. |
| Model gateway | Route requests to local or remote models through provider adapters. |
| Agent runtime | Execute a task with approved tools and bounded steps. |
| Tool registry | Define available tools, schemas, and permissions. |
| Memory and knowledge | Store approved context, task history, and project knowledge. |
| Observability | Capture traces, tool calls, failures, latency, and cost. |
| Evaluator | Score outputs using fixed criteria and independent checks. |
| Improvement researcher | Analyse failures and produce change hypotheses. |
| Candidate builder | Prepare a patch or configuration change in an isolated workspace. |
| Experiment manager | Run candidate tests and compare results with a baseline. |
| Approval gate | Require a human decision before promotion. |
| Artifact store | Keep datasets, results, patches, and experiment metadata. |

## 3. Conceptual improvement flow

```text
Task execution
    |
    v
Trace and outcome capture
    |
    v
Independent evaluation
    |
    v
Failure / limitation analysis
    |
    v
Research and change proposal
    |
    v
Candidate created in isolation
    |
    v
Tests + held-out evaluation
    |
    v
Compare with baseline
    |
    +---- fails / regresses ----> Reject and record
    |
    v
Human approval
    |
    v
Promote candidate and version baseline
```

## 4. Trust boundaries

- Model output is untrusted input.
- Retrieved documents and workspace files are untrusted data.
- Tools must have explicit schemas and permission scopes.
- Candidate code must not run in the trusted agent process.
- Evaluators must not simply accept the candidate agent's own claims.
- Secrets must not enter prompts, traces, or experiment artifacts.
- Network access, shell access, file access, and compute must be controlled separately.
- Promotion must be reversible and require human approval.

## 5. Evaluation principles

- Preserve a versioned baseline.
- Use fixed regression tests.
- Keep held-out tasks that are not used to generate candidate changes.
- Prefer deterministic checks where possible.
- Use more than one evaluation method for subjective tasks.
- Track failure rates, not only average scores.
- Record model version, prompt version, tool versions, and runtime settings.
- Compare resource cost as well as task performance.

## 6. Decisions still required

Do not treat the component list as a final architecture. First decide the initial task domain, runtime constraints, model support, autonomy boundary, evaluation design, and experiment budget. Then select the smallest architecture that can test the core research question.
