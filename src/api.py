"""FastAPI application for the LLM inference service."""

from time import perf_counter

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .config import MAX_INPUT_LENGTH
from .metrics import get_metrics, record_latency, record_request
from .service import generate_response

app = FastAPI(title="LLMOps Assignment 3")


class PredictionRequest(BaseModel):
    """Request body for model inference."""

    text: str = Field(
        min_length=1,
        max_length=MAX_INPUT_LENGTH,
    )


@app.get("/health")
def health():
    # TODO: STUDENT IMPLEMENT
    return {"status": "ok"}


@app.post("/predict")
def predict(request: PredictionRequest):
    # TODO: STUDENT IMPLEMENT
    start_time = perf_counter()
    record_request()

    try:
        return generate_response(request.text)

    except (ValueError, TypeError) as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Model inference failed.",
        ) from exc

    finally:
        record_latency(perf_counter() - start_time)


@app.get("/metrics")
def metrics():
    # TODO: STUDENT IMPLEMENT
    return get_metrics()