"""
Article Validation Module
"""
import re
from config import MIN_WORDS, MIN_TITLE_LENGTH

JUNK_WORDS = [
    "subscribe",
    "newsletter",
    "advertisement",
    "cookie",
    "privacy policy",
    "terms of service",
    "sign up",
    "login",
    "comments",
    "share this",
    "follow us",
    "related articles",
    "all rights reserved"
]

def validate_article(article):

    if article is None:
        return False

    title = article.get("title", "")
    text = article.get("article_text", "")
    language = article.get("language", "")

    # -------------------------
    # Basic Validation
    # -------------------------

    if not title.strip():
        return False

    if len(title.strip()) < MIN_TITLE_LENGTH:
        return False

    if not text.strip():
        return False

    if len(text.split()) < MIN_WORDS:
        return False

    # -------------------------
    # Language Validation
    # -------------------------

    if language:
        if not language.lower().startswith("en"):
            return False

    # -------------------------
    # Junk Content Detection
    # -------------------------

    lower_text = text.lower()

    junk_count = sum(
        word in lower_text
        for word in JUNK_WORDS
    )

    if junk_count >= 3:
        return False

    # -------------------------
    # Interview Transcript Detection
    # -------------------------

    speaker_labels = re.findall(
        r'^[A-Z][A-Za-z .-]{1,30}:',
        text,
        flags=re.MULTILINE
    )

    if len(speaker_labels) >= 5:
        return False

    return True