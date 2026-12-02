import re

# Input length limits used to reject empty or oversized submissions safely
MIN_CHAR_LENGTH = 15
MIN_WORD_COUNT = 3
MAX_CHAR_LENGTH = 20000

# Common English words that add little meaning when classifying news
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "being", "by",
    "for", "from", "had", "has", "have", "he", "her", "his", "if", "in",
    "into", "is", "it", "its", "of", "on", "or", "our", "she", "that",
    "the", "their", "them", "there", "these", "they", "this", "to", "was",
    "we", "were", "will", "with", "you", "your",
}


def clean_news_text(text, remove_stopwords=True):
    """
    Clean raw news text so training and prediction see the exact same format.

    Steps:
    1. Convert text to lowercase.
    2. Replace web links and emails with standard placeholder words.
    3. Remove punctuation and special characters.
    4. Remove short 1-letter tokens and common stopwords.
    """
    if not isinstance(text, str) or not text.strip():
        return ""

    text = text.lower()

    # Replace URLs and emails so random link strings do not pollute the vocabulary
    text = re.sub(r"https?://\S+|www\.\S+", " urltoken ", text)
    text = re.sub(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b", " emailtoken ", text)

    # Keep only English letters, digits, and spaces
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    cleaned_words = []
    for word in text.split():
        if len(word) <= 1:
            continue
        if remove_stopwords and word in STOPWORDS:
            continue
        cleaned_words.append(word)

    return " ".join(cleaned_words)


def validate_news_text(text):
    """
    Check user input before sending it to the ML model.

    Returns (is_valid, error_message, warning_message).
    """
    if not isinstance(text, str) or not text.strip():
        return False, "Please enter a news headline or article before analyzing.", None

    stripped = text.strip()

    if len(stripped) > MAX_CHAR_LENGTH:
        return (
            False,
            f"Text is too long ({len(stripped):,} characters). Maximum allowed is {MAX_CHAR_LENGTH:,}.",
            None,
        )

    words = clean_news_text(stripped, remove_stopwords=False).split()
    if len(stripped) < MIN_CHAR_LENGTH or len(words) < MIN_WORD_COUNT:
        return (
            False,
            f"Please enter at least {MIN_WORD_COUNT} words and {MIN_CHAR_LENGTH} characters.",
            None,
        )

    # Warn on very short headlines because fewer words mean less context for ML
    warning = None
    if len(words) < 8:
        warning = (
            "Short headline detected: the model has fewer words to inspect, "
            "so confidence may be less reliable than with a full paragraph."
        )

    return True, None, warning
