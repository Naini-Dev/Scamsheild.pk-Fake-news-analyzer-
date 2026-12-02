import json
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd

from fake_news.ml_engine import (
    LogisticRegressionClassifier,
    TfidfVectorizer,
    compute_classification_metrics,
    stratified_train_test_split,
)
from fake_news.preprocessing import clean_news_text

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_FILE = BASE_DIR / "data" / "news.csv"
MODEL_DIR = Path(__file__).resolve().parent / "model"
MODEL_FILE = MODEL_DIR / "model.pkl"
VECTORIZER_FILE = MODEL_DIR / "vectorizer.pkl"
METRICS_FILE = MODEL_DIR / "metrics.json"


def load_and_clean_dataset(dataset_path=DATASET_FILE):
    """Load the CSV dataset, remove empty/duplicate articles, and clean the text."""
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {dataset_path}")

    df = pd.read_csv(dataset_path)
    if "label" not in df.columns or "text" not in df.columns:
        raise ValueError("Dataset must contain 'text' and 'label' columns.")

    # Combine title + body text so the model learns from both headlines and articles
    if "title" in df.columns:
        titles = df["title"].fillna("").astype(str)
    else:
        titles = ""
    bodies = df["text"].fillna("").astype(str)

    df["combined_raw"] = (titles + " " + bodies).str.strip()
    df["label"] = df["label"].fillna("").astype(str).str.strip().str.upper()

    # Keep only valid REAL / FAKE rows and remove duplicates
    df = df[df["label"].isin({"REAL", "FAKE"})]
    df = df[df["combined_raw"].str.len() > 0]
    df = df.drop_duplicates(subset=["combined_raw"]).reset_index(drop=True)

    # Apply the exact same cleaning function that prediction uses later
    df["cleaned_text"] = df["combined_raw"].apply(clean_news_text)
    df = df[df["cleaned_text"].str.len() > 0].reset_index(drop=True)
    return df


def _get_top_model_words(vectorizer, model, top_n=12):
    """Find the top words with strongest positive (REAL) and negative (FAKE) weights."""
    words = vectorizer.get_feature_names_out()
    weights = model.coef_[0]
    word_weights = list(zip(words, weights))

    # Negative weights push toward FAKE; positive weights push toward REAL
    top_fake = sorted(word_weights, key=lambda item: item[1])[:top_n]
    top_real = sorted(word_weights, key=lambda item: item[1], reverse=True)[:top_n]

    return {
        "fake_indicators": [{"term": w, "weight": round(float(abs(val)), 4)} for w, val in top_fake],
        "real_indicators": [{"term": w, "weight": round(float(val), 4)} for w, val in top_real],
    }


def train_and_save_model(
    dataset_path=DATASET_FILE,
    model_dir=MODEL_DIR,
    test_size=0.2,
    random_state=42,
):
    """
    Full training workflow:
    1. Load and clean dataset.
    2. Split 80% for training and 20% for testing.
    3. Fit TF-IDF only on training text (prevents test-set data leakage).
    4. Train Logistic Regression on training features.
    5. Evaluate on the unseen 20% test set.
    6. Save model.pkl, vectorizer.pkl, and metrics.json using Joblib/JSON.
    """
    df = load_and_clean_dataset(dataset_path)
    texts = df["cleaned_text"].tolist()
    labels = df["label"].tolist()

    x_train_text, x_test_text, y_train, y_test = stratified_train_test_split(
        texts, labels, test_size=test_size, random_state=random_state
    )

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), min_df=1, max_features=5000)
    x_train = vectorizer.fit_transform(x_train_text)
    x_test = vectorizer.transform(x_test_text)

    model = LogisticRegressionClassifier(learning_rate=2.0, max_iter=1500)
    model.fit(x_train, y_train)

    y_pred = model.predict(x_test)
    metrics = compute_classification_metrics(y_test, y_pred, positive_label="FAKE")

    summary = {
        **metrics,
        "trained_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "dataset_total_samples": int(len(df)),
        "train_samples": int(len(x_train_text)),
        "vocabulary_size": int(len(vectorizer.get_feature_names_out())),
        "class_distribution": {k: int(v) for k, v in df["label"].value_counts().to_dict().items()},
        "top_indicators": _get_top_model_words(vectorizer, model),
    }

    # Save trained artifacts so the Streamlit app can load them without retraining
    model_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_dir / "model.pkl")
    joblib.dump(vectorizer, model_dir / "vectorizer.pkl")
    with open(model_dir / "metrics.json", "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    return summary


if __name__ == "__main__":
    result = train_and_save_model()
    print(
        f"Training complete ({result['train_samples']} train / {result['test_samples']} test). "
        f"Accuracy={result['accuracy']:.2%}, F1={result['f1_score']:.2%}"
    )
