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

## Decision template

### D-XXX — Title

- **Status:** Proposed / Accepted / Rejected / Superseded
- **Decision:**
- **Reason:**
- **Alternatives considered:**
- **Consequences:**
- **Review trigger:**
