# Architecture

## Status and source

- Source requirements: [requirements.md](./requirements.md), based on [SCRUM-9 — Unit Converter - GHCP — Requirements](https://ruchikajoshi88.atlassian.net/browse/SCRUM-9).
- Design status: Approved by the user in Step 2. The proposed architecture was implemented during Step 5 and refined after the Step 7 review.
- Workflow stage: Step 2 — Architecture.

## Architecture drivers

- Support the four conversions and validation behavior in SCRUM-9.
- Use a Python/FastAPI backend and HTML/CSS/JavaScript frontend.
- Run locally without credentials, persistent storage, or external services.
- Keep conversion logic deterministic and independently testable.
- Keep application code under `apps/` and tests under `tests/`, consistent with repository guidance.

## Component boundaries and implementation status

| Component | Proposed responsibility |
| --- | --- |
| Browser UI | Render the input, conversion selector, submit and clear controls; call the API; display either the result or a validation error. |
| FastAPI application (`apps/unit_converter/main.py`) | Serve the page and static assets; expose the conversion API; translate request validation and conversion outcomes into HTTP responses. |
| Conversion module (`apps/unit_converter/conversions.py`) | Validate supported operations, apply the conversion formula, and round the numeric result to two decimal places. It has no web or storage dependencies. |
| Unit tests (`tests/unit/`) | Test formulas, supported operations, precision, and invalid values directly. |
| API tests (`tests/integration/`) | Exercise valid and invalid requests and verify status codes and response fields using FastAPI's test client. |

These paths were proposed in Step 2 and now exist in the repository. The FastAPI route, conversion logic, browser assets, and unit/API tests implement the listed responsibilities.

## Proposed data and control flow

```mermaid
sequenceDiagram
    actor User
    participant UI as Browser UI
    participant API as FastAPI API
    participant Conv as Conversion module
    User->>UI: Enter value, select operation, submit
    UI->>API: POST /api/convert {value, operation}
    API->>Conv: Validate and convert
    alt valid request
        Conv-->>API: Result rounded to 2 decimal places
        API-->>UI: 200 {input_value, operation, result}
        UI-->>User: Display formatted result
    else invalid request
        Conv-->>API: Validation error
        API-->>UI: 422 {detail}
        UI-->>User: Display clear error
    end
    User->>UI: Clear
    UI-->>User: Clear input, result, and error
```

The browser sends the submitted value and operation to the backend. The backend is the source of conversion results and validation. The browser replaces any previous result or error with the latest response. Clearing is client-side and does not make an API request.

## Proposed API contract

- `POST /api/convert`
- Request JSON: `value` is the raw input string and `operation` is one of `C_TO_F`, `F_TO_C`, `KM_TO_MI`, or `KG_TO_LB`.
- Success: HTTP 200 and JSON fields `input_value`, `operation`, and numeric `result`.
- Invalid or unsupported input, or a result that cannot be represented as a JSON number without losing its two-decimal precision: HTTP 422 with a clear JSON validation detail. This is within Jira's allowed 400-or-422 behavior.
- `GET /`: serve the converter page. Static CSS and JavaScript are served by the same local FastAPI application.

The route and field names are the implemented API contract.

## Conversion and validation

Use the standard formulas:

- `C_TO_F`: `value * 9 / 5 + 32`
- `F_TO_C`: `(value - 32) * 5 / 9`
- `KM_TO_MI`: `value * 0.621371`
- `KG_TO_LB`: `value * 2.20462`

Accept finite numeric values, including zero and negatives; reject empty, non-numeric, non-finite, and unsupported-operation inputs. Parse raw values as decimal numbers and use `ROUND_HALF_UP` when quantizing API results to two decimal places. Normalize rounded zero to positive zero. Before JSON serialization, verify that converting the result to the API's JSON numeric representation preserves its exact two-decimal value; reject a result that would lose precision. Keep unit labels in the UI derived from the selected operation rather than duplicating conversion logic there.

## Reliability, security, and operations

- Conversion is stateless and deterministic; retries, queues, persistence, and dead-letter handling are not needed for this local synchronous flow.
- Return validation failures as explicit client errors; do not convert them into success-shaped responses.
- Render API validation messages as text, never as HTML, and do not echo untrusted input in error messages.
- Use no credentials or external integrations. Do not add secrets to code or configuration.
- Start the app using the local development server; no production deployment model is specified by the story.

## Test strategy and evidence

- Unit tests cover each formula, zero and negative temperatures, decimals, rounding boundaries, negative-zero normalization, invalid numeric values, and unsupported operations.
- API tests cover the success response shape and HTTP 200, plus the 422 response and error detail for invalid input, unsupported operations, and JSON numeric precision limits.
- UI behavior is intended to be checked with documented manual acceptance steps for displaying a successful result, showing an API validation message, and clearing the input/result/error; no browser-test dependency was added. Successful result display was observed, but validation-message display and clear/reset behavior remain unverified.

## Trade-offs and approved display decision

The Jira requirements say results are rounded to two decimal places, while temperature examples display one fractional digit (`32.0`, `212.0`, `-40.0`). In Step 2, the user approved returning a numeric API result rounded to two decimal places and formatting temperature results to one decimal place and kilometer/mile and kilogram/pound results to two decimal places in the UI. During Step 5, the approved design-review recommendations were incorporated: raw string input, `ROUND_HALF_UP` rounding, safe text rendering, and manual UI checks.
