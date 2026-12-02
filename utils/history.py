import json
from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path(__file__).resolve().parent.parent / "history.json"
FAKE_NEWS_HISTORY_FILE = Path(__file__).resolve().parent.parent / "fake_news_history.json"


def _read_json_list(path: Path) -> list[dict]:
    if not path.exists():
        return []
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def _append_json_list(path: Path, entry: dict, limit: int = 100) -> None:
    items = _read_json_list(path)
    items.append(entry)
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(items[-limit:], file, indent=4, ensure_ascii=False)
    except OSError:
        pass


def save_history(
    message: str,
    result: dict,
    language: str = "Mixed / Auto",
    msg_format: str = "SMS",
) -> None:
    _append_json_list(
        HISTORY_FILE,
        {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "format": msg_format,
            "language": language,
            "risk": result["risk"],
            "score": result["score"],
            "message": message,
        },
    )


def get_history() -> list[dict]:
    return _read_json_list(HISTORY_FILE)


def clear_history() -> None:
    if HISTORY_FILE.exists():
        HISTORY_FILE.unlink()


def save_fake_news_history(text: str, result: dict) -> None:
    _append_json_list(
        FAKE_NEWS_HISTORY_FILE,
        {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "prediction": result["prediction"],
            "label": result["label"],
            "confidence": f"{result['confidence_percent']}%",
            "text": text.strip(),
        },
    )


def get_fake_news_history() -> list[dict]:
    return _read_json_list(FAKE_NEWS_HISTORY_FILE)


def clear_fake_news_history() -> None:
    if FAKE_NEWS_HISTORY_FILE.exists():
        FAKE_NEWS_HISTORY_FILE.unlink()