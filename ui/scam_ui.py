import html

import streamlit as st

from detector.explanations import (
    build_text_report,
    generate_explanation,
    get_recommendations,
    highlight_message_html,
)
from detector.rules import analyze_message
from ui.cache import get_cached_rules, get_cached_sample_messages
from ui.components import render_bullet_list, render_verdict_banner
from utils.history import save_history

RISK_TONE_MAP = {
    "Low": ("safe", "No major scam patterns detected. Verify unknown senders independently."),
    "Medium": ("caution", "Warning signs detected. Verify through an official channel before acting."),
    "High": ("danger", "Multiple strong scam indicators detected. Do not share codes or click links."),
}


def _on_scam_sample_change(sample_labels, samples):
    selected = st.session_state.get("scam_sample_select", "-- Type your own message --")
    if selected == "-- Type your own message --":
        st.session_state["scam_message_input"] = ""
    else:
        idx = sample_labels.index(selected) - 1
        st.session_state["scam_message_input"] = samples[idx]["message"]


def render_scam_analyzer_page():
    """Render the multilingual ScamShield PK message inspection screen."""
    st.header("Scam Message Analyzer")
    st.caption(
        "Scans English, Roman Urdu, and Urdu text for credential harvesting, "
        "account threats, fake prizes, urgency, and suspicious links."
    )

    samples = get_cached_sample_messages()
    sample_labels = ["-- Type your own message --"] + [
        f"{s['language']} — {s['message'][:42]}..."
        for s in samples
    ]

    if "scam_message_input" not in st.session_state:
        st.session_state["scam_message_input"] = ""

    with st.container(border=True):
        col_format, col_lang, col_sample = st.columns(3)
        with col_format:
            msg_format = st.selectbox(
                "Message channel",
                ["SMS", "WhatsApp", "Email", "Other"],
            )
        with col_lang:
            language = st.selectbox(
                "Language label",
                ["Auto-Scan All", "English", "Roman Urdu", "Urdu", "Mixed"],
            )
        with col_sample:
            st.selectbox(
                "Load sample message",
                sample_labels,
                key="scam_sample_select",
                on_change=_on_scam_sample_change,
                args=(sample_labels, samples),
            )

        message = st.text_area(
            "Message text to inspect",
            key="scam_message_input",
            height=160,
            placeholder="Paste an SMS, WhatsApp forward, or email in English, Roman Urdu, or Urdu...",
        )

        col_meta, col_action = st.columns([3, 1])
        with col_meta:
            char_count = len(message.strip())
            st.caption(f"Length: {char_count:,} characters · All 3 script rule sets run automatically")
        with col_action:
            analyze_clicked = st.button(
                "Analyze message",
                type="primary",
                icon=":material/verified_user:",
                width="stretch",
            )

    if analyze_clicked:
        if not message.strip():
            st.warning("Please enter a message before running inspection.")
            return

        with st.spinner("Normalizing script and evaluating rules..."):
            result = analyze_message(message, rules=get_cached_rules())
            save_history(message, result, language=language, msg_format=msg_format)

        tone, summary_text = RISK_TONE_MAP[result["risk"]]
        render_verdict_banner(
            tone=tone,
            eyebrow="Rule-Based Risk Assessment",
            title=f"{result['risk']} Risk",
            subtitle=summary_text,
            score_badge=f"{result['score']} / 100",
            progress_pct=result["score"],
            meta_line=(
                f"Channel: {msg_format} · Rules triggered: {len(result['findings'])} · "
                f"Links: {len(result['urls'])} · Phones: {len(result['phone_numbers'])}"
            ),
        )

        with st.container(border=True):
            st.subheader("Flagged Phrases in Message")
            highlighted_html = highlight_message_html(message, result)
            st.markdown(
                f'<div class="ss-evidence-box">{highlighted_html}</div>',
                unsafe_allow_html=True,
            )

        col_why, col_act = st.columns(2)
        with col_why:
            with st.container(border=True):
                st.subheader("Why it was flagged")
                render_bullet_list(generate_explanation(result))

        with col_act:
            with st.container(border=True):
                st.subheader("Recommended actions")
                render_bullet_list(get_recommendations(result))

        if result["urls"] or result["phone_numbers"]:
            with st.container(border=True):
                st.subheader("Extracted Links & Phone Numbers")
                for url in result["urls"]:
                    st.markdown(
                        f'<div class="ss-indicator-item">URL: {html.escape(url)}</div>',
                        unsafe_allow_html=True,
                    )
                for phone in result["phone_numbers"]:
                    st.markdown(
                        f'<div class="ss-indicator-item">Phone: {html.escape(phone)}</div>',
                        unsafe_allow_html=True,
                    )

        with st.expander("Detailed rule breakdown"):
            if result["findings"]:
                for idx, finding in enumerate(result["findings"]):
                    if idx > 0:
                        st.divider()
                    st.markdown(
                        f"**{finding['category'].replace('_', ' ').title()}** "
                        f"(+{finding['weight']} pts)"
                    )
                    st.write(finding["description"])
                    st.caption("Matched: " + ", ".join(finding["matched_patterns"]))
            else:
                st.write("No rules were triggered.")

        report_text = build_text_report(message, language, msg_format, result)
        col_dl, col_note = st.columns([1, 2])
        with col_dl:
            st.download_button(
                label="Download report (.txt)",
                data=report_text,
                file_name="scamshield_report.txt",
                mime="text/plain",
                icon=":material/download:",
                width="stretch",
            )
        with col_note:
            st.caption(
                "ScamShield PK provides transparent rule-based indicators, "
                "not definitive fraud verification."
            )
