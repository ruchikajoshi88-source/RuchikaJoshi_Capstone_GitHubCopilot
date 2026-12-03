# Design Review

## Status

- Reviewed artifacts: [requirements.md](./requirements.md) and [architecture.md](./architecture.md).
- Scope: SCRUM-9 Unit Converter architecture.
- Review stage: Step 3 — Design Review.
- Implementation status at review time: No application code existed; the findings were design risks, not confirmed implementation defects. The implementation and later code/security review are recorded in [review.md](./review.md).

## Findings

### DR-01 — Medium: Rounding tie behavior is unspecified

- **Area:** FR-003 / AC-1; numeric conversion and precision.
- **Evidence:** [architecture.md](./architecture.md) specifies two-decimal rounding and says tests should cover rounding boundaries, but does not define how exact halfway cases are rounded.
- **Consequence:** Different numeric implementations can produce different results for tie values, making boundary behavior and expected tests inconsistent.
- **Mitigation:** Choose and document a deterministic decimal rounding mode (recommended: decimal `ROUND_HALF_UP`) and add positive and negative halfway-value tests.

### DR-02 — Low: API input value type is unspecified

- **Area:** FR-001 and AC-3; API request contract.
- **Evidence:** [architecture.md](./architecture.md) defines request fields `value` and `operation` but does not state whether `value` is a JSON number or raw input string.
- **Consequence:** Empty and non-numeric inputs may be handled differently by browser and API implementations, weakening the requirement for an API validation response.
- **Mitigation:** Define `value` as the raw input string sent by the browser and parse it strictly on the server; reject empty, non-numeric, non-finite, and unsupported values with HTTP 422.

### DR-03 — Low: Error rendering safety is not specified

- **Area:** Browser UI error handling; input trust boundary.
- **Evidence:** [architecture.md](./architecture.md) requires the UI to display API validation details but does not specify safe text rendering.
- **Consequence:** Rendering server-provided error text as HTML could interpret markup rather than show a validation message.
- **Mitigation:** Render error messages as text, not HTML, and keep validation errors concise without echoing untrusted input.

### DR-04 — Low: Repeatable UI verification method is unspecified

- **Area:** FR-003, FR-004, and AC-4; test strategy.
- **Evidence:** [architecture.md](./architecture.md) says UI behavior is checked but does not identify a test method or existing browser-test tooling. No application or test setup exists yet.
- **Consequence:** UI display and reset behavior could lack reproducible verification evidence even if unit and API tests pass.
- **Mitigation:** Use manual acceptance checks unless existing browser automation is available; do not add a new test dependency without approval.

## Traceability and design assessment

- The proposed components and flow cover all four conversions, input validation, successful API responses, UI display, and clear/reset behavior.
- The architecture is stateless and local, so queues, retries, event ordering, idempotency controls, and dead-letter handling are not applicable to this synchronous conversion flow.
- No persistence, external integrations, or credentials are proposed.
- The design specifies a single local FastAPI application as the serving boundary. Deployment, scaling, and production observability are outside the Jira story and remain unspecified.
- No requirements are confirmed as unsupported, but the four findings above should be resolved or explicitly accepted before implementation.

## Reviewed scope and limitations

Reviewed requirements and architecture documents only. No source code, tests, dependency manifests, runtime configuration, or deployment artifacts exist to inspect. This is not a code-level security or performance assessment.

## Follow-up status after implementation

- **DR-01:** Resolved in implementation with `Decimal` and `ROUND_HALF_UP`; positive and negative halfway tests exist.
- **DR-02:** Resolved by accepting the raw input value as a strict string and parsing it on the server.
- **DR-03:** Resolved by rendering result and error messages with `textContent`.
- **DR-04:** Manual scenarios are documented in [README.md](./README.md). The user reports that validation-message display and clear/reset behavior passed; these interactions were not independently observed in the browser.
