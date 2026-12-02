import json
from pathlib import Path

import joblib
import numpy as np

from fake_news.preprocessing import clean_news_text, validate_news_text

MODEL_DIR = Path(__file__).resolve().parent / "model"


class ModelArtifactsMissingError(FileNotFoundError):
    """Raised when model.pkl or vectorizer.pkl has not been created yet."""


def load_model_bundle(model_dir=MODEL_DIR):
    """Load the saved Logistic Regression model, TF-IDF vectorizer, and metrics."""
    model_path = model_dir / "model.pkl"
    vectorizer_path = model_dir / "vectorizer.pkl"
    metrics_path = model_dir / "metrics.json"

    if not model_path.exists() or not vectorizer_path.exists():
        raise ModelArtifactsMissingError(
            "Model files (model.pkl / vectorizer.pkl) are missing. "
            "Please click 'Train / Retrain Model Now' in the Dataset & Training tab."
        )

    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)

    metrics = {}
    if metrics_path.exists():
        with open(metrics_path, "r", encoding="utf-8") as file:
            metrics = json.load(file)

    return model, vectorizer, metrics


def _get_prediction_signals(vector, vectorizer, model, predicted_class, top_k=6):
    """
    Explain why the model chose REAL or FAKE by multiplying each matched word's
    TF-IDF score by its learned Logistic Regression weight.
    """
    feature_names = vectorizer.get_feature_names_out()
    weights = model.coef_[0]
    row = vector[0]

    signals = []
    for idx in np.nonzero(row)[0]:
        contribution = float(row[idx] * weights[idx])
        signals.append(
            {
                "term": feature_names[idx],
                "supports": "REAL" if contribution >= 0 else "FAKE",
                "impact": round(abs(contribution), 4),
            }
        )

    # Show the strongest words supporting the predicted label first
    supporting = [s for s in signals if s["supports"] == predicted_class]
    other = [s for s in signals if s["supports"] != predicted_class]
    supporting.sort(key=lambda s: s["impact"], reverse=True)
    other.sort(key=lambda s: s["impact"], reverse=True)

    return (supporting + other)[:top_k]


def predict_news(text, model_dir=MODEL_DIR, model_bundle=None):
    """
    Run the full prediction workflow on user input:
    Validate -> Load saved artifacts -> Clean text -> TF-IDF -> Logistic Regression.
    """
    is_valid, error_msg, warning_msg = validate_news_text(text)
    if not is_valid:
        raise ValueError(error_msg)

    if model_bundle is not None:
        model, vectorizer, _ = model_bundle
    else:
        model, vectorizer, _ = load_model_bundle(model_dir)

    cleaned = clean_news_text(text)
    if not cleaned:
        raise ValueError("No meaningful keywords found after cleaning. Please enter descriptive news text.")

    features = vectorizer.transform([cleaned])
    probs = model.predict_proba(features)[0]
    prob_fake = float(probs[0])
    prob_real = float(probs[1])

    prediction = "REAL" if prob_real >= 0.5 else "FAKE"
    confidence = prob_real if prediction == "REAL" else prob_fake
    label = "Likely Real" if prediction == "REAL" else "Likely Fake"

    return {
        "prediction": prediction,
        "label": label,
        "confidence": round(confidence, 4),
        "confidence_percent": round(confidence * 100, 1),
        "probabilities": {
            "FAKE": round(prob_fake, 4),
            "REAL": round(prob_real, 4),
        },
        "top_signals": _get_prediction_signals(features, vectorizer, model, prediction),
        "cleaned_text": cleaned,
        "word_count": len(text.split()),
        "char_count": len(text.strip()),
        "warning": warning_msg,
    }


def build_news_report(text, result):
    """Create a plain-text report that users can download from Streamlit."""
    lines = [
        "=== ScamShield PK — AI Fake News Analysis Report ===",
        f"Classification: {result['label']} ({result['prediction']})",
        f"Estimated Model Confidence: {result['confidence_percent']}%",
        f"Likely Real Probability: {result['probabilities']['REAL']:.1%}",
        f"Likely Fake Probability: {result['probabilities']['FAKE']:.1%}",
        f"Input Length: {result['word_count']} words ({result['char_count']} characters)",
        "",
        "Submitted News Text:",
        text.strip(),
        "",
        "Key Words & Phrases Detected:",
    ]

    if result["top_signals"]:
        for sig in result["top_signals"]:
            lines.append(f"- {sig['term']} -> leans {sig['supports']} (impact: {sig['impact']})")
    else:
        lines.append("- No strong vocabulary matches found.")

    lines.append("")
    lines.append(
        "Disclaimer: This is an awareness-support estimate from a student ML model, "
        "not an independent fact-checking verdict."
    )
    return "\n".join(lines)
