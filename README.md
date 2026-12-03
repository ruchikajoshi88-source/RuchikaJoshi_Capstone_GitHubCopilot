# RuchikaJoshi_Capstone_GitHubCopilot

## Unit Converter

A small FastAPI web application for converting temperatures, distances, and weights.

## Requirements

- Python

## Run locally

From the repository root, create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Start the application:

```powershell
python -m uvicorn apps.unit_converter.main:app --reload
```

Open `http://127.0.0.1:8000` in a browser.

## API

Send a raw value string and one supported operation to `POST /api/convert`:

```json
{
  "value": "10",
  "operation": "KM_TO_MI"
}
```

Successful responses contain `input_value`, `operation`, and a numeric `result` rounded to two decimal places. Invalid input or a result that cannot be represented as a JSON number without losing that precision returns HTTP 422 with a `detail` message.

## Tests

Run unit and API tests from the repository root:

```powershell
python -m pytest
```

## Manual UI acceptance checks

1. Convert `0` from Celsius to Fahrenheit and confirm the page displays `32.0 °F`.
2. Convert `10` kilometers to miles and confirm the page displays `6.21 mi`.
3. Submit an empty value and non-numeric text; confirm the page displays a validation error.
4. After a successful result or an error, select **Clear** and confirm the input, result, and error are cleared.
