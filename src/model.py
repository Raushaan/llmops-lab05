"""Hugging Face model loading and inference helpers."""

from threading import Lock

from .config import MAX_NEW_TOKENS, MODEL_NAME

_model = None
_tokenizer = None
_model_lock = Lock()


def _load_hugging_face_components():
    """Load the Hugging Face model and tokenizer."""
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    model.config.pad_token_id = tokenizer.pad_token_id
    model.eval()

    return model, tokenizer


def load_model():
    """Load the tokenizer and model once for application lifetime."""
    # TODO: STUDENT IMPLEMENT
    global _model, _tokenizer

    with _model_lock:
        if _model is None or _tokenizer is None:
            _model, _tokenizer = _load_hugging_face_components()

    return _model


def predict(text: str) -> str:
    """Generate a response for input text."""
    # TODO: STUDENT IMPLEMENT
    model = load_model()

    inputs = _tokenizer(text, return_tensors="pt")

    outputs = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=False,
        pad_token_id=getattr(_tokenizer, "eos_token_id", None),
    )

    input_length = len(inputs["input_ids"][0])

    return _tokenizer.decode(
        outputs[0][input_length:],
        skip_special_tokens=True,
    ).strip()