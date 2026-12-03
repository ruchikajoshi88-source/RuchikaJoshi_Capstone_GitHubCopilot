# Implementation Plan

## Status and scope

- Source: approved [requirements.md](./requirements.md), [architecture.md](./architecture.md), and [design-review.md](./design-review.md) for Jira story [SCRUM-9](https://ruchikajoshi88.atlassian.net/browse/SCRUM-9).
- Current stage: Step 4 — Implementation Planning.
- Scope: deliver and locally validate the Unit Converter Web Application. No application code, tests, or dependency manifest currently exist.
- No external integrations, secrets, persistence, retries, or deployment work are in scope.

## Eight-step workflow mapping

1. Requirements
2. Architecture
3. Design Review
4. Implementation Planning
5. Implementation
6. QA Testing
7. Code/Security Review
8. Verification and PR/Release

Each step remains gated on explicit user approval. Verification and PR/release share Step 8 for this capstone sequence; creating or publishing a PR still requires the applicable release approval.

## Implementation prerequisites

Resolve the approved design-review recommendations in `architecture.md` before implementing application behavior:

- Use `Decimal` with a documented `ROUND_HALF_UP` policy for two-decimal API results.
- Reject an API result if serializing it as a JSON number would lose its calculated two-decimal precision; return a clear HTTP 422 validation error.
- Normalize any result rounded to zero to positive zero.
- Send the raw input value as a string and validate it strictly in the backend.
- Render API error messages as text, never as HTML, and avoid echoing untrusted input.
- Verify UI behavior with documented manual acceptance checks unless browser automation already exists; do not add a new UI-test dependency without approval.

## Dependency-ordered milestones

### Milestone 1 — Project setup and conversion core

**Outcome:** A locally installable Python project and a deterministic, independently tested conversion module.

**Areas/files:**

- `requirements.txt` — FastAPI, local ASGI server, Pytest, and API-test support needed by the selected approach.
- `apps/unit_converter/` — package and conversion implementation.
- `tests/unit/` — conversion unit tests.

**Tasks:**

1. Add the minimum dependency manifest and package structure required for the FastAPI application.
2. Implement the four conversion formulas with finite-decimal validation and the approved `ROUND_HALF_UP` policy.
3. Add unit tests for every conversion, zero and negative temperatures, decimal values, invalid/non-finite values, unsupported operations, and positive/negative rounding ties.

**Traceability:** FR-002, FR-003, FR-005; AC-1, AC-2.

**Depends on:** Implementation prerequisite decisions above.

**Completion evidence:** Focused unit tests pass and demonstrate deterministic numeric results and validation.

### Milestone 2 — FastAPI contract

**Outcome:** A testable local API serving the agreed conversion contract.

**Areas/files:**

- `apps/unit_converter/main.py` — FastAPI app, page/static serving, and `POST /api/convert`.
- `tests/integration/` — API contract and validation tests.

**Tasks:**

1. Accept the submitted raw `value` string and supported operation.
2. Return HTTP 200 with `input_value`, `operation`, and numeric `result` for valid conversions.
3. Return HTTP 422 with a clear validation detail for empty, non-numeric, non-finite, or unsupported values.
4. Add API tests for success fields/status and each invalid-input class.

**Traceability:** FR-001, FR-002, FR-003, FR-005; AC-1, AC-2, AC-3.

**Depends on:** Milestone 1.

**Completion evidence:** Focused API tests pass and verify response shape, status codes, and validation details.

### Milestone 3 — Browser interface and local-use instructions

**Outcome:** A simple page lets users submit conversions, see unit-labelled results, and clear the page state.

**Areas/files:**

- `apps/unit_converter/templates/` — HTML page.
- `apps/unit_converter/static/` — CSS and JavaScript.
- `README.md` — local installation, run, test, and manual UI-check instructions.

**Tasks:**

1. Build input, operation selector, submit, and clear controls.
2. Call the API and format temperatures to one decimal place and distance/mass conversions to two decimal places.
3. Display API errors using safe text rendering; clear input, result, and error state together.
4. Document and perform manual checks for successful display, API validation errors, and clear/reset behavior.

**Traceability:** FR-001 through FR-004; AC-1 through AC-4; NFR-001 through NFR-003.

**Depends on:** Milestone 2.

**Completion evidence:** Manual checks follow the documented scenarios; local run instructions work from a clean environment with dependencies installed.

### Milestone 4 — QA and release evidence

**Outcome:** Requirements are verified and the branch is ready for review, subject to the user's Step 8 release approval.

**Tasks:**

1. Run the focused unit and API suites, then the complete `pytest` suite.
2. Repeat documented UI acceptance checks and record outcomes.
3. Resolve failures before marking the relevant acceptance criterion complete.
4. Perform the separate Step 7 code/security review.
5. In Step 8, record verification evidence and prepare PR/release materials; do not publish without explicit release approval.

**Traceability:** FR-005; AC-5; all requirements and acceptance criteria.

**Depends on:** Milestones 1–3 and their tests passing.

**Completion evidence:** Exact test commands/results, UI-check outcomes, review findings/resolutions, and a clean scoped diff are recorded.

## Risks and assumptions

- Jira SCRUM-9 is authoritative for this branch, as approved in Step 1; general repository boundaries and secret-handling rules still apply.
- No dependency or test setup exists. The implementation must introduce only dependencies required for the FastAPI app and its tests.
- No local `main` branch or commits were present during planning; confirm the target base before any PR/release action.
- UI behavior has manual acceptance evidence unless existing browser automation is found; no browser framework is assumed.
- Stateless conversion does not require resilience mechanisms designed for event-driven or external integration workflows.

## Definition of done

- All four operations and input validation satisfy the approved requirements.
- API response fields/status codes and UI result formatting/reset behavior match the accepted architecture.
- Unit and API tests pass; manual UI acceptance scenarios pass.
- The app runs locally using documented instructions and contains no hardcoded secrets.
- Step 7 review and Step 8 verification are complete, limitations are disclosed, and release actions occur only after explicit approval.
