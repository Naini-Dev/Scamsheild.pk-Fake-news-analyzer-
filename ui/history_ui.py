import pandas as pd
import streamlit as st

from utils.history import (
    clear_fake_news_history,
    clear_history,
    get_fake_news_history,
    get_history,
)


def _render_confirm_clear(confirm_key, label, clear_fn):
    """Require an explicit second click before erasing stored history."""
    if not st.session_state.get(confirm_key, False):
        if st.button(label, icon=":material/delete_outline:", key=f"btn_{confirm_key}"):
            st.session_state[confirm_key] = True
            st.rerun()
        return

    st.warning("This removes all saved records in this category from local storage.")
    col_confirm, col_cancel, _ = st.columns([1, 1, 3])
    with col_confirm:
        if st.button("Confirm delete", type="primary", key=f"confirm_{confirm_key}"):
            clear_fn()
            st.session_state[confirm_key] = False
            st.rerun()
    with col_cancel:
        if st.button("Cancel", key=f"cancel_{confirm_key}"):
            st.session_state[confirm_key] = False
            st.rerun()


def render_history_page():
    """Render newest-first scam and fake-news analysis logs with filtering."""
    st.header("Analysis History")
    st.caption("Recent inspections stored locally on this device (last 100 entries per tool).")

    tab_scam, tab_news = st.tabs(["Scam Messages", "Fake News"])

    with tab_scam:
        history = get_history()
        if not history:
            with st.container(border=True):
                st.info("No scam message inspections saved yet. Analyze a message to record your first scan.")
        else:
            df = pd.DataFrame(list(reversed(history)))

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Total Scans", len(df))
            c2.metric("High Risk", int((df["risk"] == "High").sum()))
            c3.metric("Medium Risk", int((df["risk"] == "Medium").sum()))
            c4.metric("Low Risk", int((df["risk"] == "Low").sum()))

            with st.container(border=True):
                search_scam = st.text_input(
                    "Filter scam records",
                    placeholder="Search by message text, risk level, or channel...",
                    key="filter_scam_history",
                ).strip().lower()

                filtered_df = df
                if search_scam:
                    mask = df.apply(
                        lambda row: search_scam in " ".join(str(v) for v in row.values).lower(),
                        axis=1,
                    )
                    filtered_df = df[mask]

                display_cols = [
                    c for c in ["date", "format", "language", "risk", "score", "message"]
                    if c in filtered_df.columns
                ]
                st.dataframe(
                    filtered_df[display_cols],
                    width="stretch",
                    hide_index=True,
                    column_config={
                        "date": st.column_config.TextColumn("Date", width="small"),
                        "format": st.column_config.TextColumn("Channel", width="small"),
                        "language": st.column_config.TextColumn("Language", width="small"),
                        "risk": st.column_config.TextColumn("Risk", width="small"),
                        "score": st.column_config.NumberColumn("Score", width="small"),
                        "message": st.column_config.TextColumn("Message", width="large"),
                    },
                )

                _render_confirm_clear("confirm_clear_scam", "Clear scam history", clear_history)

    with tab_news:
        news_history = get_fake_news_history()
        if not news_history:
            with st.container(border=True):
                st.info("No fake news inspections saved yet. Analyze an article to record your first check.")
        else:
            news_df = pd.DataFrame(list(reversed(news_history)))

            n1, n2, n3 = st.columns(3)
            n1.metric("Total Articles", len(news_df))
            n2.metric("Likely Real", int((news_df["prediction"] == "REAL").sum()))
            n3.metric("Likely Fake", int((news_df["prediction"] == "FAKE").sum()))

            with st.container(border=True):
                search_news = st.text_input(
                    "Filter news records",
                    placeholder="Search by headline, article text, or verdict...",
                    key="filter_news_history",
                ).strip().lower()

                filtered_news = news_df
                if search_news:
                    mask = news_df.apply(
                        lambda row: search_news in " ".join(str(v) for v in row.values).lower(),
                        axis=1,
                    )
                    filtered_news = news_df[mask]

                news_cols = [
                    c for c in ["date", "label", "confidence", "text"]
                    if c in filtered_news.columns
                ]
                st.dataframe(
                    filtered_news[news_cols],
                    width="stretch",
                    hide_index=True,
                    column_config={
                        "date": st.column_config.TextColumn("Date", width="small"),
                        "label": st.column_config.TextColumn("Verdict", width="small"),
                        "confidence": st.column_config.TextColumn("Confidence", width="small"),
                        "text": st.column_config.TextColumn("Submitted Text", width="large"),
                    },
                )

                _render_confirm_clear(
                    "confirm_clear_news",
                    "Clear fake news history",
                    clear_fake_news_history,
                )
