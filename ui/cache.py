import json
from pathlib import Path

import streamlit as st

from detector.rules import load_rules
from fake_news.predictor import load_model_bundle
from fake_news.train_model import DATASET_FILE, load_and_clean_dataset

TEST_MESSAGES_FILE = Path(__file__).resolve().parent.parent / "data" / "test_messages.json"


@st.cache_data
def get_cached_sample_messages():
    """Load sample scam messages once per session unless file changes."""
    if not TEST_MESSAGES_FILE.exists():
        return []
    with open(TEST_MESSAGES_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


@st.cache_data
def get_cached_rules():
    """Load rule definitions once instead of re-reading JSON on every scan."""
    return load_rules()


@st.cache_data
def get_cached_news_dataset():
    """Load and clean the Fake News CSV dataset once instead of on every rerun."""
    return load_and_clean_dataset(DATASET_FILE)


@st.cache_resource
def get_cached_model_bundle():
    """Keep the trained TF-IDF vectorizer and Logistic Regression model in memory."""
    return load_model_bundle()


def clear_fake_news_caches():
    """Invalidate cached model and dataset views after retraining."""
    get_cached_model_bundle.clear()
    get_cached_news_dataset.clear()
