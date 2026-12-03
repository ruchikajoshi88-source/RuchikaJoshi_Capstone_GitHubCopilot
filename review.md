# Code and Security Review

## Status and scope

- Story: [SCRUM-9 — Unit Converter - GHCP — Requirements](https://ruchikajoshi88.atlassian.net/browse/SCRUM-9)
- Reviewed scope: Unit Converter implementation files and tests in the current worktree.
- Review stage: Step 7 — Code/Security Review.
- Baseline limitation: the branch has no commits and implementation files are untracked, so there is no committed diff or `main...HEAD` diff to compare.

## Findings

### CR-01 — Medium: API float serialization can lose result precision — addressed

- **Evidence:** [apps/unit_converter/main.py](./apps/unit_converter/main.py) converts the quantized `Decimal` result to `float` before returning JSON.
- **Impact:** Large finite inputs can lose cent-level precision during conversion to binary float; the returned numeric result may no longer reflect the exact two-decimal calculation.
- **Resolution:** The API now compares the decimal result with the decimal value recovered from its JSON-number representation and returns HTTP 422 when precision would be lost. This behavior is documented in [requirements.md](./requirements.md), [architecture.md](./architecture.md), and [README.md](./README.md); a large-result rejection test was added.

### CR-02 — Medium: Negative zero is not normalized — addressed

- **Evidence:** [apps/unit_converter/conversions.py](./apps/unit_converter/conversions.py) previously returned a quantized negative zero directly.
- **Impact:** The API and UI can show `-0.0 °C`, which is confusing for a value that rounds to zero.
- **Resolution:** Quantized zero is normalized to `Decimal("0.00")`. Unit and API tests cover inputs just below and above zero.

### CR-03 — Medium: API tests omit decimal-valued input cases — addressed

- **Evidence:** [tests/integration/test_api.py](./tests/integration/test_api.py) previously used integer-form strings for successful conversion requests.
- **Impact:** The API boundary is not directly verified with decimal input, although decimal support is required and conversion-level unit tests cover decimal values.
- **Resolution:** API success cases now include decimal Celsius, kilometer, and kilogram inputs; negative-zero and numeric-precision boundary behavior are also tested.

### CR-04 — Low: Exponent notation is accepted without an explicit requirement

- **Evidence:** [apps/unit_converter/conversions.py](./apps/unit_converter/conversions.py), line 13 allows exponent notation in the accepted numeric pattern.
- **Impact:** Inputs such as `1e3` are accepted although SCRUM-9 describes integer and decimal input and does not specify exponent notation.
- **Recommendation:** Either reject exponent notation to keep the input grammar narrow, or explicitly document and test it as supported behavior.

## Follow-up validation

- The user selected all three MEDIUM findings for fixes. CR-04 remains unchanged.
- Test-first regression run before the fixes: 3 failed, 41 passed, exposing negative-zero behavior and missing precision rejection.
- Post-fix focused and full pytest suites: 44 passed; one Starlette/httpx deprecation warning.
- `python -m compileall -q apps tests`: passed.

## Security and reliability assessment

- No security-specific vulnerability was identified in the reviewed implementation.
- Request values are validated, API errors do not echo user input, and the frontend uses `textContent` for response messages.
- Application filesystem access is limited to fixed local template/static paths; no external integrations, persistence, or credentials are present.
- A text-pattern search was used for secret-like strings; this is not an entropy-based or dedicated secrets scan and cannot establish that no secrets exist.
- Dependency versions in [requirements.txt](./requirements.txt) are unpinned; no concrete dependency compromise was identified.

## Test and review limitations

- At the end of Step 6, the suite passed 36 tests with one upstream Starlette/httpx deprecation warning. After CR-01–CR-03 fixes, the suite passed 44 tests with the same warning.
- Browser verification observed a successful conversion and an HTTP 422 response for empty input. The user later reported that validation-message rendering and Clear/reset passed; these interactions were not independently observed.
- The unit tests do contain positive and negative Fahrenheit-to-Celsius half-up boundary cases; the external review output's contrary coverage statement was not reproduced from the checked-in worktree.
- No baseline diff exists because the branch has no commits and the application files are untracked.
