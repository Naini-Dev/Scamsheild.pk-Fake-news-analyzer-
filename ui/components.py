import html

import streamlit as st

TONE_TOKENS = {
    "safe": {
        "accent": "#15803D",
        "tint": "rgba(21, 128, 61, 0.09)",
        "border": "rgba(21, 128, 61, 0.25)",
    },
    "caution": {
        "accent": "#B45309",
        "tint": "rgba(180, 83, 9, 0.10)",
        "border": "rgba(180, 83, 9, 0.28)",
    },
    "danger": {
        "accent": "#B91C1C",
        "tint": "rgba(185, 28, 28, 0.10)",
        "border": "rgba(185, 28, 28, 0.28)",
    },
}


def inject_design_system():
    """Apply a polished, theme-adaptive design system with smooth micro-interactions."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

        html, body, [class*="css"] {
            font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        code, pre, .ss-mono {
            font-family: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
        }

        /* Centered product measure with breathing room */
        .main .block-container {
            max-width: 1040px;
            padding-top: 1.4rem;
            padding-bottom: 3.5rem;
        }

        /* Custom product masthead */
        .ss-masthead {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            padding-bottom: 0.9rem;
            margin-bottom: 0.75rem;
            border-bottom: 1px solid rgba(128, 128, 128, 0.20);
        }
        .ss-brand-row {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        .ss-logo-badge {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: rgba(15, 81, 50, 0.12);
            border: 1px solid rgba(15, 81, 50, 0.26);
            display: inline-flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }
        .ss-brand-title {
            font-size: 1.55rem;
            font-weight: 700;
            letter-spacing: -0.025em;
            line-height: 1.15;
            margin: 0;
            color: var(--text-color);
        }
        .ss-brand-subtitle {
            font-size: 0.88rem;
            opacity: 0.72;
            margin: 0.15rem 0 0 0;
            color: var(--text-color);
        }
        .ss-env-tag {
            font-size: 0.76rem;
            font-weight: 500;
            letter-spacing: 0.02em;
            padding: 0.3rem 0.65rem;
            border-radius: 999px;
            border: 1px solid rgba(128, 128, 128, 0.24);
            background: var(--secondary-background-color);
            color: var(--text-color);
            opacity: 0.85;
            white-space: nowrap;
        }

        /* Elevated workspace & analytical cards */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: var(--secondary-background-color);
            border: 1px solid rgba(128, 128, 128, 0.20) !important;
            border-radius: 10px !important;
            box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 6px 16px rgba(16, 24, 40, 0.03);
            transition: border-color 160ms ease, box-shadow 160ms ease;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:focus-within {
            border-color: rgba(15, 81, 50, 0.45) !important;
            box-shadow: 0 1px 3px rgba(16, 24, 40, 0.05), 0 8px 20px rgba(15, 81, 50, 0.07);
        }

        /* Refined KPI metric cards */
        div[data-testid="stMetric"] {
            background: var(--secondary-background-color);
            border: 1px solid rgba(128, 128, 128, 0.20);
            border-radius: 10px;
            padding: 0.85rem 1rem;
            box-shadow: 0 1px 2px rgba(16, 24, 40, 0.03);
            transition: border-color 160ms ease, transform 160ms ease;
        }
        div[data-testid="stMetric"]:hover {
            border-color: rgba(15, 81, 50, 0.40);
        }
        div[data-testid="stMetricLabel"] {
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.02em;
            opacity: 0.75;
        }
        div[data-testid="stMetricValue"] {
            font-variant-numeric: tabular-nums;
            letter-spacing: -0.02em;
        }

        /* Modern buttons with tactile micro-interaction */
        div[data-testid="stButton"] > button,
        div[data-testid="stDownloadButton"] > button {
            font-weight: 600;
            letter-spacing: -0.01em;
            border-radius: 8px;
            transition: transform 140ms ease, box-shadow 140ms ease, border-color 140ms ease;
        }
        div[data-testid="stButton"] > button[kind="primary"] {
            box-shadow: 0 1px 2px rgba(15, 81, 50, 0.20), 0 2px 6px rgba(15, 81, 50, 0.14);
        }
        div[data-testid="stButton"] > button:hover,
        div[data-testid="stDownloadButton"] > button:hover {
            transform: translateY(-1px);
        }
        div[data-testid="stButton"] > button:active,
        div[data-testid="stDownloadButton"] > button:active {
            transform: translateY(0);
        }

        /* Modern focus states on text areas, inputs, and selectboxes */
        textarea:focus, input:focus {
            box-shadow: 0 0 0 3px rgba(15, 81, 50, 0.14) !important;
        }

        /* Top segmented control spacing */
        div[data-testid="stButtonGroup"] {
            margin-bottom: 0.5rem;
        }

        /* Shared Verdict Card */
        .ss-verdict {
            border: 1px solid var(--ss-border);
            border-left: 5px solid var(--ss-accent);
            background: var(--ss-tint);
            border-radius: 10px;
            padding: 1.1rem 1.25rem;
            margin: 0.5rem 0 1rem 0;
            box-shadow: 0 1px 3px rgba(16, 24, 40, 0.04);
        }
        .ss-verdict-top {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
        }
        .ss-verdict-eyebrow {
            font-size: 0.74rem;
            font-weight: 700;
            letter-spacing: 0.07em;
            text-transform: uppercase;
            color: var(--ss-accent);
        }
        .ss-score-pill {
            font-family: "IBM Plex Mono", ui-monospace, monospace;
            font-size: 0.78rem;
            font-weight: 600;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            background: var(--ss-accent);
            color: #FFFFFF;
            font-variant-numeric: tabular-nums;
        }
        .ss-verdict-title {
            font-size: 1.45rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            line-height: 1.25;
            color: var(--text-color);
            margin: 0.35rem 0 0 0;
        }
        .ss-verdict-subtitle {
            font-size: 0.92rem;
            color: var(--text-color);
            opacity: 0.86;
            margin: 0.3rem 0 0 0;
            line-height: 1.45;
        }
        .ss-meter-track {
            width: 100%;
            height: 8px;
            background: rgba(128, 128, 128, 0.20);
            border-radius: 999px;
            margin-top: 0.8rem;
            overflow: hidden;
        }
        .ss-meter-fill {
            height: 100%;
            background: var(--ss-accent);
            border-radius: 999px;
            transition: width 300ms ease;
        }
        .ss-verdict-meta {
            font-size: 0.82rem;
            color: var(--text-color);
            opacity: 0.78;
            margin-top: 0.6rem;
            font-variant-numeric: tabular-nums;
        }

        /* Evidence Highlight Box (Theme-Adaptive) */
        .ss-evidence-box {
            padding: 1rem 1.15rem;
            border: 1px solid rgba(128, 128, 128, 0.22);
            border-radius: 8px;
            background: var(--background-color);
            color: var(--text-color);
            line-height: 1.8;
            font-size: 0.98rem;
            overflow-wrap: anywhere;
        }
        .ss-highlight {
            background-color: #FDE68A;
            color: #111827;
            padding: 2px 6px;
            border-radius: 4px;
            font-weight: 600;
            box-shadow: inset 0 -1px 0 rgba(180, 83, 9, 0.35);
        }

        /* Clean List Items */
        .ss-list {
            margin: 0.2rem 0 0.4rem 0;
            padding-left: 1.15rem;
            color: var(--text-color);
        }
        .ss-list li {
            margin-bottom: 0.5rem;
            line-height: 1.52;
            font-size: 0.94rem;
        }

        /* Pipeline Step Chips */
        .ss-pipeline {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.4rem;
            margin: 0.35rem 0 1rem 0;
        }
        .ss-step-chip {
            display: inline-block;
            padding: 0.3rem 0.65rem;
            font-size: 0.8rem;
            font-weight: 500;
            border: 1px solid rgba(128, 128, 128, 0.24);
            border-radius: 6px;
            background: var(--background-color);
            color: var(--text-color);
            white-space: nowrap;
        }
        .ss-step-arrow {
            font-size: 0.85rem;
            opacity: 0.55;
            color: var(--text-color);
        }

        /* Extracted contact / link chips */
        .ss-indicator-item {
            font-family: "IBM Plex Mono", ui-monospace, monospace;
            font-size: 0.85rem;
            padding: 0.5rem 0.75rem;
            border-radius: 6px;
            border: 1px solid rgba(128, 128, 128, 0.24);
            background: var(--background-color);
            color: var(--text-color);
            margin-bottom: 0.4rem;
            overflow-wrap: anywhere;
        }

        @media (max-width: 640px) {
            .main .block-container {
                padding-top: 0.85rem;
                padding-left: 0.85rem;
                padding-right: 0.85rem;
            }
            .ss-brand-title {
                font-size: 1.32rem;
            }
            .ss-env-tag {
                display: none;
            }
            .ss-verdict-title {
                font-size: 1.22rem;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                transition-duration: 0.01ms !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_masthead():
    """Render a crisp bespoke SVG shield emblem and editorial masthead."""
    st.markdown(
        """
        <div class="ss-masthead">
            <div class="ss-brand-row">
                <div class="ss-logo-badge" aria-hidden="true">
                    <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
                        <path d="M12 2.5L4.5 5.6V11.5C4.5 16.4 7.7 20.8 12 22C16.3 20.8 19.5 16.4 19.5 11.5V5.6L12 2.5Z"
                              stroke="#15803D" stroke-width="2" stroke-linejoin="round"/>
                        <path d="M9 12.2L11.1 14.3L15.3 9.9"
                              stroke="#15803D" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                </div>
                <div>
                    <h1 class="ss-brand-title">ScamShield PK</h1>
                    <p class="ss-brand-subtitle">
                        Multilingual Scam Inspection &amp; Fake News Verification Desk
                    </p>
                </div>
            </div>
            <span class="ss-env-tag">EN · Roman Urdu · Urdu &nbsp;|&nbsp; Rules + TF-IDF ML</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_verdict_banner(
    tone,
    eyebrow,
    title,
    subtitle,
    score_badge=None,
    progress_pct=None,
    meta_line=None,
):
    """Render a cohesive, theme-adaptive verdict card with semantic accent and score pill."""
    tokens = TONE_TOKENS.get(tone, TONE_TOKENS["caution"])
    safe_eyebrow = html.escape(eyebrow)
    safe_title = html.escape(title)
    safe_subtitle = html.escape(subtitle)

    badge_html = ""
    if score_badge:
        badge_html = f'<span class="ss-score-pill">{html.escape(score_badge)}</span>'

    meter_html = ""
    if progress_pct is not None:
        clamped = max(0.0, min(100.0, float(progress_pct)))
        meter_html = (
            f'<div class="ss-meter-track">'
            f'<div class="ss-meter-fill" style="width:{clamped}%;"></div>'
            f"</div>"
        )

    meta_html = ""
    if meta_line:
        meta_html = f'<div class="ss-verdict-meta">{html.escape(meta_line)}</div>'

    st.markdown(
        f"""
        <div class="ss-verdict" style="--ss-accent:{tokens["accent"]};--ss-tint:{tokens["tint"]};--ss-border:{tokens["border"]};">
            <div class="ss-verdict-top">
                <div class="ss-verdict-eyebrow">{safe_eyebrow}</div>
                {badge_html}
            </div>
            <div class="ss-verdict-title">{safe_title}</div>
            <p class="ss-verdict-subtitle">{safe_subtitle}</p>
            {meter_html}
            {meta_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_bullet_list(items):
    """Render clean semantic HTML bullet items."""
    escaped = "".join(f"<li>{html.escape(str(item))}</li>" for item in items)
    st.markdown(f'<ul class="ss-list">{escaped}</ul>', unsafe_allow_html=True)
