from pathlib import Path

import pytest

from fake_news.ml_engine import compute_classification_metrics, stratified_train_test_split
from fake_news.predictor import (
    ModelArtifactsMissingError,
    build_news_report,
    predict_news,
)
from fake_news.preprocessing import MAX_CHAR_LENGTH, clean_news_text, validate_news_text
from fake_news.train_model import train_and_save_model


def test_clean_news_text_normalization():
    raw = "BREAKING!! Visit https://example.com or email test@news.org NOW!!!"
    cleaned = clean_news_text(raw)
    assert "urltoken" in cleaned
    assert "emailtoken" in cleaned
    assert "!" not in cleaned
    assert cleaned == cleaned.lower()


def test_validate_news_text_edge_cases():
    # Empty input
    valid, err, _ = validate_news_text("   ")
    assert not valid
    assert err is not None

    # Too short
    valid, err, _ = validate_news_text("Too short")
    assert not valid
    assert err is not None

    # Short headline warning (valid, >=15 chars and >=3 words, <8 words)
    valid, err, warn = validate_news_text("Central bank holds rates steady")
    assert valid
    assert err is None
    assert warn is not None

    # Oversized text
    valid, err, _ = validate_news_text("word " * (MAX_CHAR_LENGTH // 4 + 100))
    assert not valid
    assert "maximum" in err.lower()


def test_stratified_split_preserves_balance():
    texts = [f"doc {i}" for i in range(20)]
    labels = ["REAL"] * 10 + ["FAKE"] * 10
    x_tr, x_te, y_tr, y_te = stratified_train_test_split(texts, labels, test_size=0.2, random_state=42)
    assert len(x_tr) == 16
    assert len(x_te) == 4
    assert y_te.count("REAL") == 2
    assert y_te.count("FAKE") == 2


def test_metrics_computation():
    y_true = ["REAL", "REAL", "FAKE", "FAKE"]
    y_pred = ["REAL", "FAKE", "FAKE", "FAKE"]
    m = compute_classification_metrics(y_true, y_pred, positive_label="FAKE")
    assert m["accuracy"] == 0.75
    assert m["precision"] == round(2 / 3, 4)
    assert m["recall"] == 1.0
    assert m["confusion_matrix"] == [[1, 1], [0, 2]]


def test_training_and_prediction_pipeline(tmp_path):
    metrics = train_and_save_model(model_dir=tmp_path)
    assert (tmp_path / "model.pkl").exists()
    assert (tmp_path / "vectorizer.pkl").exists()
    assert (tmp_path / "metrics.json").exists()
    assert metrics["accuracy"] >= 0.85
    assert metrics["f1_score"] >= 0.85

    fake_sample = (
        "Government will give $50,000 to every citizen tomorrow. Share now! "
        "Urgent leaked memo promises instant cash if you forward this link tonight."
    )
    fake_res = predict_news(fake_sample, model_dir=tmp_path)
    assert fake_res["prediction"] == "FAKE"
    assert fake_res["label"] == "Likely Fake"
    assert 0.5 <= fake_res["confidence"] <= 1.0
    assert len(fake_res["top_signals"]) > 0

    real_sample = (
        "The central statistical office published quarterly agricultural output figures "
        "following provincial irrigation and seed distribution reviews."
    )
    real_res = predict_news(real_sample, model_dir=tmp_path)
    assert real_res["prediction"] == "REAL"
    assert real_res["label"] == "Likely Real"
    assert 0.5 <= real_res["confidence"] <= 1.0

    # Report generation
    report = build_news_report(real_sample, real_res)
    assert "Likely Real" in report
    assert "Disclaimer:" in report


def test_missing_artifacts_raises_clear_error(tmp_path):
    with pytest.raises(ModelArtifactsMissingError):
        predict_news("Ministry announces annual budget review next week", model_dir=tmp_path)


def test_streamlit_app_smoke(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest
    import utils.history as history_mod

    monkeypatch.setattr(history_mod, "HISTORY_FILE", tmp_path / "history.json")
    monkeypatch.setattr(history_mod, "FAKE_NEWS_HISTORY_FILE", tmp_path / "fake_news_history.json")

    app_path = Path(__file__).resolve().parent.parent / "app.py"
    at = AppTest.from_file(app_path, default_timeout=15)
    at.run()
    assert not at.exception

    # Test Scam Messages page: empty validation + valid scan
    at.button[0].click().run()
    assert not at.exception
    assert len(at.warning) >= 1

    at.text_area[0].set_value("Send your OTP immediately").run()
    at.button[0].click().run()
    assert not at.exception

    # Switch to Fake News page via segmented control
    at.segmented_control[0].set_value(":material/newspaper: Fake News").run()
    assert not at.exception
    assert len(at.tabs) == 3

    # Test empty input validation
    at.button[0].click().run()
    assert not at.exception
    assert len(at.error) >= 1

    # Test valid news analysis
    at.text_area[0].set_value(
        "Government will give $50,000 to every citizen tomorrow! Share now before midnight!"
    ).run()
    at.button[0].click().run()
    assert not at.exception

    # Switch to History and About pages
    at.segmented_control[0].set_value(":material/history: History").run()
    assert not at.exception
    at.segmented_control[0].set_value(":material/info: About").run()
    assert not at.exception
