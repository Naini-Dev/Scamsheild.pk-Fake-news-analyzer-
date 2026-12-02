def calculate_risk(findings: list[dict]) -> dict:
    raw_score = sum(item["weight"] for item in findings)
    score = min(raw_score, 100)

    if score >= 60:
        risk = "High"
    elif score >= 25:
        risk = "Medium"
    else:
        risk = "Low"

    category_breakdown = {
        item["category"]: item["weight"] for item in findings
    }

    return {
        "score": score,
        "raw_score": raw_score,
        "risk": risk,
        "category_breakdown": category_breakdown,
    }