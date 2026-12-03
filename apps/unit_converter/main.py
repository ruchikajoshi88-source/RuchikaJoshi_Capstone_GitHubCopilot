import math
from decimal import Decimal
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, StrictStr

from apps.unit_converter.conversions import convert_value


_APP_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Unit Converter")
app.mount(
    "/static",
    StaticFiles(directory=_APP_DIR / "static"),
    name="static",
)


class ConversionRequest(BaseModel):
    value: StrictStr
    operation: StrictStr


@app.exception_handler(RequestValidationError)
async def handle_request_validation_error(
    request: Request,
    error: RequestValidationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={
            "detail": "Provide the value as text and select a supported conversion."
        },
    )


@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    page = (_APP_DIR / "templates" / "index.html").read_text(encoding="utf-8")
    return HTMLResponse(page)


@app.post("/api/convert")
def convert(request: ConversionRequest) -> dict[str, object]:
    try:
        result = convert_value(request.value, request.operation)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

    numeric_result = float(result)
    if (
        not math.isfinite(numeric_result)
        or Decimal(str(numeric_result)) != result
    ):
        raise HTTPException(
            status_code=422,
            detail="Result is outside the supported numeric precision.",
        )

    return {
        "input_value": request.value,
        "operation": request.operation,
        "result": numeric_result,
    }
