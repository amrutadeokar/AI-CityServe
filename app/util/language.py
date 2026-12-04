# app/utils/language.py

from langdetect import detect, DetectorFactory

# Make detection consistent
DetectorFactory.seed = 0


# ----------------------------
# Detect language of text
# ----------------------------
def detect_language(text: str) -> str:
    """
    Detects language of input text.
    Returns language code like 'en', 'hi', etc.
    """
    try:
        if not text or text.strip() == "":
            return "en"

        lang = detect(text)
        return lang

    except Exception:
        # fallback to English if detection fails
        return "en"


# ----------------------------
# Convert text to English (placeholder)
# ----------------------------
def to_english(text: str) -> str:
    """
    Placeholder function for translation to English.
    Replace later with Google Translate / AI model if needed.
    """
    return text


# ----------------------------
# Convert English to user language (placeholder)
# ----------------------------
def to_user_language(text: str, lang: str = "en") -> str:
    """
    Placeholder function for translation.
    Currently returns same text.
    You can integrate deep-translator or transformers later.
    """
    return text