# Decision log

Record decisions here. Use **Proposed**, **Accepted**, **Rejected**, or **Superseded**. Do not silently convert assumptions into decisions.

## D-001 — Planning-only repository

- **Status:** Accepted
- **Decision:** This repository contains planning and specification documents only during the planning phase.
- **Reason:** A separate implementation agent will build the functional system from the approved plan.
- **Consequence:** Do not add application code, executable prototypes, or implementation scaffolding until the planning owner explicitly changes this rule.

## D-002 — Controlled improvement, not unrestricted self-modification

- **Status:** Accepted
- **Decision:** Candidate changes must be evaluated against a baseline. Persistent promotion requires human approval.
- **Reason:** The system must be able to reject changes and detect regressions.
- **Consequence:** Autonomous self-approval is out of scope.

## D-003 — Model-agnostic direction

- **Status:** Proposed
- **Decision:** Keep model access behind provider-neutral interfaces.
- **Reason:** Avoid coupling the project to one model vendor or runtime.
- **Open point:** Select the first supported provider based on the initial task domain and hardware constraints.

## D-004 — Local-first preference

- **Status:** Proposed
- **Decision:** Prefer local models where they meet the quality and resource requirements.
- **Reason:** Reduce recurring cost and improve control over data.
- **Open point:** Define when remote models are justified.

## D-005 — Separate quality and safety rubrics\n\n- **Status:** Accepted\n- **Decision:** RAH will use separate, evidence-based rubrics for task performance, reasoning and planning, reliability, security, autonomy and permissions, evaluation integrity, recursive improvement, reproducibility and observability, resource efficiency, maintainability, and privacy/data governance. Critical safety and evidence requirements are hard release gates. Scores must not be collapsed into a single average for promotion decisions.\n- **Reason:** A single vague goal or aggregate score can hide catastrophic weaknesses. Separate criteria make failures visible and testable.\n- **Consequence:** Every implementation stage and candidate experiment must identify applicable rubrics, acceptance criteria, evidence, and gate status. See [QUALITY_RUBRICS.md](QUALITY_RUBRICS.md).\n- **Review trigger:** After the first task domain and threat model are selected, and after any material incident or architecture change.\n\n## Decision template

### D-XXX — Title

- **Status:** Proposed / Accepted / Rejected / Superseded
- **Decision:**
- **Reason:**
- **Alternatives considered:**
- **Consequences:**
- **Review trigger:**
