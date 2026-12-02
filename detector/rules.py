import json
import re
from pathlib import Path

from detector.preprocessing import (
    analyze_style_intensity,
    extract_ip_urls,
    extract_phone_numbers,
    extract_urls,
    normalize_text,
)
from detector.risk_engine import calculate_risk


BASE_DIR = Path(__file__).resolve().parent.parent
RULES_FILE = BASE_DIR / "data" / "scam_patterns.json"


def load_rules() -> dict:
    with open(RULES_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def _pattern_matches(normalized_pattern: str, normalized_text: str) -> bool:
    if not normalized_pattern:
        return False

    # Use word boundaries for ASCII (English / Roman Urdu) patterns
    # so short tokens like "abhi" do not match inside "kabhi".
    if normalized_pattern.isascii():
        regex = rf"(?<!\w){re.escape(normalized_pattern)}(?!\w)"
        return re.search(regex, normalized_text) is not None

    # Urdu phrases are best matched as normalized substrings. Word-boundary
    # lookarounds are unreliable because the Persian/Urdu script is not
    # separated in Python's \w character class.
    return normalized_pattern in normalized_text


def analyze_message(message: str, rules: dict | None = None) -> dict:
    normalized = normalize_text(message)
    if rules is None:
        rules = load_rules()

    findings = []

    for category, details in rules.items():
        matched = []

        for pattern in details["patterns"]:
            normalized_pattern = normalize_text(pattern)
            if _pattern_matches(normalized_pattern, normalized):
                matched.append(pattern)

        if matched:
            findings.append(
                {
                    "category": category,
                    "description": details["description"],
                    "matched_patterns": matched,
                    "weight": details["weight"],
                }
            )

    # URL analysis
    urls = extract_urls(message)
    if urls:
        findings.append(
            {
                "category": "url",
                "description": "Contains a link that should be independently verified",
                "matched_patterns": urls,
                "weight": 15,
            }
        )

    # Detect URLs containing a raw IP address
    ip_urls = extract_ip_urls(message)
    if ip_urls:
        findings.append(
            {
                "category": "ip_url",
                "description": "Link uses a raw IP address instead of a verified domain",
                "matched_patterns": ip_urls,
                "weight": 20,
            }
        )

    # Phone number detection (low contextual weight: phone numbers alone are not scams)
    phone_numbers = extract_phone_numbers(message)
    if phone_numbers:
        findings.append(
            {
                "category": "phone_number",
                "description": "Contains a phone number — verify sender identity before calling back",
                "matched_patterns": phone_numbers,
                "weight": 5,
            }
        )

    # Punctuation & capitalization intensity heuristics
    style = analyze_style_intensity(message)
    if style["excessive_exclamations"]:
        findings.append(
            {
                "category": "punctuation_intensity",
                "description": f"Uses excessive exclamation marks ({style['exclamation_count']})",
                "matched_patterns": ["!" * min(style["exclamation_count"], 5)],
                "weight": 5,
            }
        )

    if style["high_caps_ratio"]:
        findings.append(
            {
                "category": "caps_intensity",
                "description": "Heavy use of ALL-CAPS text to create alarm",
                "matched_patterns": ["ALL CAPS"],
                "weight": 5,
            }
        )

    risk_summary = calculate_risk(findings)

    return {
        "score": risk_summary["score"],
        "risk": risk_summary["risk"],
        "category_breakdown": risk_summary["category_breakdown"],
        "findings": findings,
        "urls": urls,
        "phone_numbers": phone_numbers,
        "normalized_text": normalized,
    }