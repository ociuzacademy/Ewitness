from pathlib import Path

import joblib


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "ai_models" / "event_model.pkl"
VECTORIZER_PATH = BASE_DIR / "ai_models" / "tfidf_vectorizer.pkl"

_model = None
_vectorizer = None


def _load_ai_assets():
    global _model, _vectorizer
    if _model is None or _vectorizer is None:
        _model = joblib.load(MODEL_PATH)
        _vectorizer = joblib.load(VECTORIZER_PATH)
    return _model, _vectorizer


def predict_incident(text):
    """Return (predicted_category, confidence_percentage)."""
    text = (text or "").strip()
    if not text:
        return "Other", 0.0

    model, vectorizer = _load_ai_assets()
    text_vector = vectorizer.transform([text])
    prediction = model.predict(text_vector)[0]
    probabilities = model.predict_proba(text_vector)[0]
    confidence = float(max(probabilities) * 100)
    return str(prediction), round(confidence, 2)
