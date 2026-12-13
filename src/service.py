"""Application service layer for inference requests."""

from .config import MAX_INPUT_LENGTH, MODEL_NAME
from .model import predict


def generate_response(text: str) -> dict:
    """Validate input, run inference, and return a stable response."""
    # TODO: STUDENT IMPLEMENT
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = text.strip()

    if not text:
        raise ValueError("Input cannot be empty.")

    if len(text) > MAX_INPUT_LENGTH:
        raise ValueError("Input exceeds the maximum allowed length.")

    response = predict(text)

    return {
        "response": response,
        "model": MODEL_NAME,
    }