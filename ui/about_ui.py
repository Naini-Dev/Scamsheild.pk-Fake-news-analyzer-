import streamlit as st

from ui.components import render_bullet_list


def render_about_page():
    """Render concise system documentation with proper heading hierarchy."""
    st.header("About ScamShield PK")
    st.caption(
        "ScamShield PK pairs a transparent multilingual rule engine with a lightweight "
        "machine-learning news classifier to help users evaluate suspicious forwards before acting."
    )

    col_scam, col_news = st.columns(2)
    with col_scam:
        with st.container(border=True):
            st.subheader("Scam Message Analyzer")
            st.write(
                "Scans SMS, WhatsApp messages, and emails across **English**, **Roman Urdu**, "
                "and **Urdu** using normalized pattern matching and heuristic extraction:"
            )
            render_bullet_list(
                [
                    "Credential requests (OTP, PIN, password prompts)",
                    "Account suspension or blocking threats",
                    "Fake lottery, prize, or cash reward claims",
                    "Urgency pressure, URLs, raw IP links, and phone numbers",
                ]
            )

    with col_news:
        with st.container(border=True):
            st.subheader("AI Fake News Analyzer")
            st.write(
                "Estimates whether a news headline or article resembles **Likely Real** "
                "or **Likely Fake** examples using:"
            )
            render_bullet_list(
                [
                    "Consistent lowercase, URL/email, and stopword cleaning",
                    "TF-IDF unigram and bigram feature weighting",
                    "L2-regularized Logistic Regression probability scoring",
                    "80/20 held-out test metrics and confusion matrix tracking",
                ]
            )

    with st.container(border=True):
        st.subheader("Limitations & Privacy")
        render_bullet_list(
            [
                "Neither module is an independent fact-checking service or fraud guarantee.",
                "ML predictions reflect statistical patterns in data/news.csv and can produce errors on unfamiliar topics.",
                "History is stored locally in history.json and fake_news_history.json; never submit real OTPs or banking PINs.",
            ]
        )
