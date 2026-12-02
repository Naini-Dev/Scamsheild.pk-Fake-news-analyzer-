import altair as alt
import pandas as pd
import streamlit as st

from fake_news.predictor import (
    ModelArtifactsMissingError,
    build_news_report,
    predict_news,
)
from fake_news.preprocessing import MAX_CHAR_LENGTH
from fake_news.train_model import DATASET_FILE, train_and_save_model
from ui.cache import (
    clear_fake_news_caches,
    get_cached_model_bundle,
    get_cached_news_dataset,
)
from ui.components import render_verdict_banner
from utils.history import save_fake_news_history

SAMPLE_NEWS_INPUTS = [
    {
        "label": "Viral $50,000 government payout post",
        "text": (
            "Government will give $50,000 to every citizen tomorrow. Share now! "
            "An urgent leaked memo reveals the cabinet signed a secret overnight order "
            "depositing $50,000 into every citizen bank account starting tomorrow morning. "
            "Forward this message to ten groups immediately before midnight."
        ),
    },
    {
        "label": "Central bank quarterly rate review",
        "text": (
            "Central bank holds benchmark interest rate steady at quarterly review. "
            "The monetary policy committee voted to keep the policy rate unchanged "
            "after reviewing recent inflation figures, foreign exchange reserves, and "
            "energy price trends ahead of the upcoming fiscal budget."
        ),
    },
    {
        "label": "Miracle spice diabetes cure claim",
        "text": (
            "Miracle kitchen spice cures diabetes and heart disease in 48 hours, doctors furious! "
            "Pharmaceutical companies are hiding a secret lemon and baking soda mixture that "
            "permanently eliminates diabetes in two days without medicine. Share before they delete it!"
        ),
    },
    {
        "label": "Digital transcript verification rollout",
        "text": (
            "Education board introduces digital verification for secondary school transcripts. "
            "Employers and colleges can now verify certificate authenticity online by scanning "
            "encrypted QR codes printed on new mark sheets to reduce manual paperwork delays."
        ),
    },
    {
        "label": "Short headline: currency note rumor",
        "text": "BREAKING: Central bank cancels all paper currency notes tonight at midnight",
    },
]

METRIC_ORDER = ["Accuracy", "Precision", "Recall", "F1 Score"]


def _on_news_sample_change(sample_labels):
    selected = st.session_state.get("news_sample_select", "-- Type or paste your own news --")
    if selected == "-- Type or paste your own news --":
        st.session_state["news_text_input"] = ""
    else:
        idx = sample_labels.index(selected) - 1
        st.session_state["news_text_input"] = SAMPLE_NEWS_INPUTS[idx]["text"]


def _render_analyze_tab():
    st.subheader("Verify a News Headline or Article")
    st.caption(
        "Estimates whether submitted text resembles Likely Real or Likely Fake news "
        "patterns using TF-IDF features and Logistic Regression."
    )

    sample_labels = ["-- Type or paste your own news --"] + [s["label"] for s in SAMPLE_NEWS_INPUTS]
    if "news_text_input" not in st.session_state:
        st.session_state["news_text_input"] = ""

    with st.container(border=True):
        st.selectbox(
            "Load sample article",
            sample_labels,
            key="news_sample_select",
            on_change=_on_news_sample_change,
            args=(sample_labels,),
        )

        news_text = st.text_area(
            "Headline or article text",
            key="news_text_input",
            height=165,
            placeholder="Paste a news headline or full article (15 to 20,000 characters)...",
        )

        col_len, col_btn = st.columns([3, 1])
        with col_len:
            st.caption(f"Length: {len(news_text.strip()):,} / {MAX_CHAR_LENGTH:,} characters")
        with col_btn:
            analyze_clicked = st.button(
                "Analyze news",
                type="primary",
                icon=":material/fact_check:",
                width="stretch",
            )

    if analyze_clicked:
        try:
            with st.spinner("Cleaning text and evaluating TF-IDF features..."):
                bundle = get_cached_model_bundle()
                result = predict_news(news_text, model_bundle=bundle)
        except ValueError as err:
            st.error(str(err))
            return
        except ModelArtifactsMissingError as err:
            st.error(str(err))
            return

        save_fake_news_history(news_text, result)

        if result["warning"]:
            st.info(result["warning"])

        is_real = result["prediction"] == "REAL"
        tone = "safe" if is_real else "danger"
        subtitle = (
            "Text structure aligns with factual institutional reporting in the training set."
            if is_real
            else "Text contains sensational or urgency cues common in deceptive forwards."
        )

        render_verdict_banner(
            tone=tone,
            eyebrow="ML Classification (TF-IDF + Logistic Regression)",
            title=result["label"],
            subtitle=subtitle,
            score_badge=f"{result['confidence_percent']}% Confidence",
            progress_pct=result["confidence_percent"],
            meta_line=(
                f"Likely Real: {result['probabilities']['REAL']:.1%} · "
                f"Likely Fake: {result['probabilities']['FAKE']:.1%} · "
                f"Words analyzed: {result['word_count']}"
            ),
        )

        col1, col2 = st.columns([3, 2])
        with col1:
            with st.container(border=True):
                st.subheader("Influential Words & Phrases")
                if result["top_signals"]:
                    sig_df = pd.DataFrame(result["top_signals"])
                    sig_df["Direction"] = sig_df["supports"].map(
                        {"REAL": "Leans Likely Real", "FAKE": "Leans Likely Fake"}
                    )
                    sig_df = sig_df.rename(
                        columns={"term": "Term / Phrase", "impact": "Impact"}
                    )
                    st.dataframe(
                        sig_df[["Term / Phrase", "Direction", "Impact"]],
                        width="stretch",
                        hide_index=True,
                    )
                else:
                    st.write("No strong vocabulary matches found in the trained model.")

        with col2:
            with st.container(border=True):
                st.subheader("Report & Verification")
                m_a, m_b = st.columns(2)
                m_a.metric("Class", result["label"])
                m_b.metric("Confidence", f"{result['confidence_percent']}%")
                st.download_button(
                    label="Download report (.txt)",
                    data=build_news_report(news_text, result),
                    file_name="fakenews_analysis_report.txt",
                    mime="text/plain",
                    icon=":material/download:",
                    width="stretch",
                )
                st.caption(
                    "Confidence reflects statistical similarity to labeled training examples, "
                    "not live fact verification."
                )


def _render_insights_tab():
    st.subheader("Model Evaluation (80/20 Held-Out Test Split)")

    try:
        _, _, metrics = get_cached_model_bundle()
    except ModelArtifactsMissingError as err:
        st.warning(str(err))
        return

    if not metrics:
        st.info("No saved metrics found. Train the model in the Dataset tab.")
        return

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Accuracy", f"{metrics['accuracy']:.1%}")
    m2.metric("Precision (FAKE)", f"{metrics['precision']:.1%}")
    m3.metric("Recall (FAKE)", f"{metrics['recall']:.1%}")
    m4.metric("F1 Score (FAKE)", f"{metrics['f1_score']:.1%}")

    st.caption(
        f"Dataset: {metrics['dataset_total_samples']} articles "
        f"({metrics['train_samples']} train / {metrics['test_samples']} test) · "
        f"Vocabulary: {metrics['vocabulary_size']} terms · "
        f"Trained: {metrics['trained_at']}"
    )

    col_left, col_right = st.columns([3, 2])
    with col_left:
        with st.container(border=True):
            st.markdown("**Evaluation Metrics**")
            chart_df = pd.DataFrame(
                {
                    "Metric": METRIC_ORDER,
                    "Score": [
                        metrics["accuracy"],
                        metrics["precision"],
                        metrics["recall"],
                        metrics["f1_score"],
                    ],
                }
            )
            bar_chart = (
                alt.Chart(chart_df)
                .mark_bar(color="#157347", cornerRadiusEnd=4)
                .encode(
                    x=alt.X("Metric:N", sort=METRIC_ORDER, title=None, axis=alt.Axis(labelAngle=0)),
                    y=alt.Y("Score:Q", scale=alt.Scale(domain=[0, 1]), axis=alt.Axis(format="%"), title=None),
                    tooltip=[
                        alt.Tooltip("Metric:N"),
                        alt.Tooltip("Score:Q", format=".1%"),
                    ],
                )
                .properties(height=220)
            )
            st.altair_chart(bar_chart, width="stretch")

    with col_right:
        with st.container(border=True):
            st.markdown("**Confusion Matrix (Test Set)**")
            cm = metrics["confusion_matrix"]
            labels = metrics["labels"]
            cm_df = pd.DataFrame(
                {
                    "Actual \\ Predicted": [f"Actual {lbl}" for lbl in labels],
                    f"Pred {labels[0]}": [cm[0][0], cm[1][0]],
                    f"Pred {labels[1]}": [cm[0][1], cm[1][1]],
                }
            )
            st.dataframe(cm_df, width="stretch", hide_index=True)

    st.subheader("Top Words Learned by Logistic Regression")
    indicators = metrics.get("top_indicators", {})
    c_real, c_fake = st.columns(2)
    with c_real:
        with st.container(border=True):
            st.markdown("**Leaning Likely Real**")
            if indicators.get("real_indicators"):
                real_df = pd.DataFrame(indicators["real_indicators"]).rename(
                    columns={"term": "Term", "weight": "Weight"}
                )
                st.dataframe(real_df, width="stretch", hide_index=True)
    with c_fake:
        with st.container(border=True):
            st.markdown("**Leaning Likely Fake**")
            if indicators.get("fake_indicators"):
                fake_df = pd.DataFrame(indicators["fake_indicators"]).rename(
                    columns={"term": "Term", "weight": "Weight"}
                )
                st.dataframe(fake_df, width="stretch", hide_index=True)


def _render_dataset_tab():
    st.subheader("Dataset & Training Pipeline")
    with st.container(border=True):
        steps = [
            "1. CSV Dataset",
            "2. Clean & Stopwords",
            "3. 80/20 Split",
            "4. TF-IDF (Train Only)",
            "5. Logistic Regression",
            "6. Save Artifacts",
        ]
        chips = '<span class="ss-step-arrow">→</span>'.join(
            f'<span class="ss-step-chip">{step}</span>' for step in steps
        )
        st.markdown(f'<div class="ss-pipeline">{chips}</div>', unsafe_allow_html=True)

        if st.button("Train / retrain model", type="primary", icon=":material/model_training:"):
            with st.spinner("Training TF-IDF + Logistic Regression model..."):
                summary = train_and_save_model()
                clear_fake_news_caches()
            st.success(
                f"Model saved. Test accuracy: {summary['accuracy']:.1%}, "
                f"F1: {summary['f1_score']:.1%} ({summary['train_samples']} train / "
                f"{summary['test_samples']} test)."
            )

    if DATASET_FILE.exists():
        df = get_cached_news_dataset()
        c1, c2, c3 = st.columns(3)
        c1.metric("Cleaned Articles", len(df))
        c2.metric("REAL Articles", int((df["label"] == "REAL").sum()))
        c3.metric("FAKE Articles", int((df["label"] == "FAKE").sum()))

        with st.container(border=True):
            st.markdown("**Dataset Preview (`data/news.csv`)**")
            preview_df = pd.DataFrame(
                {
                    "Label": df["label"].head(20),
                    "Headline": df["title"].astype(str).str.slice(0, 65),
                    "Excerpt": df["text"].astype(str).str.slice(0, 85) + "...",
                }
            )
            st.dataframe(
                preview_df,
                width="stretch",
                hide_index=True,
                column_config={
                    "Label": st.column_config.TextColumn("Label", width="small"),
                    "Headline": st.column_config.TextColumn("Headline", width="medium"),
                    "Excerpt": st.column_config.TextColumn("Excerpt", width="medium"),
                },
            )
    else:
        st.error(f"Dataset file not found at {DATASET_FILE}")


def render_fake_news_page():
    """Render the Fake News Analyzer section with clean, compact tabs."""
    st.header("AI Fake News Analyzer")
    tab_analyze, tab_insights, tab_dataset = st.tabs(
        ["Analyze", "Model Insights", "Dataset"]
    )
    with tab_analyze:
        _render_analyze_tab()
    with tab_insights:
        _render_insights_tab()
    with tab_dataset:
        _render_dataset_tab()
