import streamlit as st

from fake_news.ui import render_fake_news_page
from ui.about_ui import render_about_page
from ui.components import inject_design_system, render_masthead
from ui.history_ui import render_history_page
from ui.scam_ui import render_scam_analyzer_page

PAGES = {
    "scam": ":material/shield_lock: Scam Messages",
    "fake-news": ":material/newspaper: Fake News",
    "history": ":material/history: History",
    "about": ":material/info: About",
}
LABEL_TO_SLUG = {label: slug for slug, label in PAGES.items()}


def main():
    st.set_page_config(
        page_title="ScamShield PK",
        page_icon=":material/shield:",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    inject_design_system()
    render_masthead()

    query_slug = st.query_params.get("page", "scam")
    if query_slug not in PAGES:
        query_slug = "scam"

    selected_label = st.segmented_control(
        "Navigation",
        options=list(PAGES.values()),
        default=PAGES[query_slug],
        selection_mode="single",
        required=True,
        wrap=True,
        label_visibility="collapsed",
        key="main_nav",
    )

    new_slug = LABEL_TO_SLUG.get(selected_label, "scam")
    if st.query_params.get("page") != new_slug:
        st.query_params["page"] = new_slug

    if new_slug == "scam":
        render_scam_analyzer_page()
    elif new_slug == "fake-news":
        render_fake_news_page()
    elif new_slug == "history":
        render_history_page()
    elif new_slug == "about":
        render_about_page()


if __name__ == "__main__":
    main()
