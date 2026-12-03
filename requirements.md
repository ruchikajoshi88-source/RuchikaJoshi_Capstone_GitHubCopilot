# Requirements

## Source and status

- Source: [SCRUM-9 — Unit Converter - GHCP — Requirements](https://ruchikajoshi88.atlassian.net/browse/SCRUM-9)
- Jira status at analysis: To Do
- Workflow stage: Step 1 — Requirements

## User story

As a user, I want to convert common measurement units using a simple web-based converter so that I can quickly get accurate converted values without manually calculating formulas.

## Scope

The application supports these conversions:

- Celsius to Fahrenheit (`C_TO_F`)
- Fahrenheit to Celsius (`F_TO_C`)
- Kilometers to miles (`KM_TO_MI`)
- Kilograms to pounds (`KG_TO_LB`)

Users enter an integer or decimal value, select a conversion, submit it, and see the result. Users can clear the input and remove the current result or validation message.

## Functional requirements

- **FR-001 — Enter input value:** The user can enter an integer or decimal value. Empty or non-numeric submissions produce a clear validation message.
- **FR-002 — Select conversion operation:** The user can select one of `C_TO_F`, `F_TO_C`, `KM_TO_MI`, or `KG_TO_LB`.
- **FR-003 — Compute and display result:** The backend returns HTTP 200 for a valid conversion, including the input value, operation, and converted result rounded to two decimal places. The frontend displays the result on the page.
- **FR-004 — Clear/reset input:** The user can clear the input and remove the displayed result or error.
- **FR-005 — Automated tests:** Pytest unit and API tests cover all four conversions, decimal values, zero and negative temperatures, and invalid input.

## Quality and technology constraints

- **NFR-001 — Technology:** Use Python and FastAPI for the backend and HTML, CSS, and JavaScript for the frontend.
- **NFR-002 — Local operation:** The application can be run locally.
- **NFR-003 — Secret handling:** The application must not require hardcoded secrets, tokens, or credentials.
- **NFR-004 — Numeric response precision:** The API shall not return a numeric result if JSON number serialization would lose the calculated two-decimal precision; it shall return a clear client validation error instead.

## Acceptance criteria

- **AC-1 — Valid conversions:** Each supported operation returns HTTP 200 with a numeric result rounded to two decimal places and displays the result clearly. Per the user's Step 2 approval, the UI displays temperature conversions to one decimal place and kilometer/mile and kilogram/pound conversions to two decimal places, matching Jira examples such as `0 °C` to `32.0 °F`, `10 km` to `6.21 mi`, and `10 kg` to `22.05 lb`.
- **AC-2 — Negative and decimal values:** Negative temperatures and decimal inputs are accepted and converted accurately; for example, `-40 °C` converts to `-40.0 °F`.
- **AC-3 — Invalid input:** Empty input, non-numeric input, an unsupported operation, or a result that cannot be represented as a JSON number without losing its required two-decimal precision returns HTTP 400 or 422 with a clear validation error in the API response and UI.
- **AC-4 — Reset flow:** Clearing resets the input and removes any prior result or error from the screen.
- **AC-5 — Local run and tests:** The FastAPI application starts locally without hardcoded secrets, and all unit and API Pytest tests pass before the story moves to In Review.

## Traceability

| Jira requirement | Acceptance criteria |
| --- | --- |
| FR-001 | AC-2, AC-3 |
| FR-002 | AC-1, AC-3 |
| FR-003 | AC-1, AC-2 |
| FR-004 | AC-4 |
| FR-005 | AC-5 |
| NFR-001–NFR-003 | AC-5 |
| NFR-004 | AC-3 |

## Scope decision

Before Step 2, the user approved this requirements baseline and confirmed Jira SCRUM-9 is authoritative for this branch. The repository's generic Automated Documentation Sync product description does not block the Unit Converter work. Its general code boundaries and secret-handling rules remain applicable where compatible.

During Step 2, the user approved the UI display precision described in AC-1.
