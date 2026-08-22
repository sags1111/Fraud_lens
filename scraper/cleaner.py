"""
Article Cleaning Module
"""

import re

UNICODE_REPLACEMENTS = {
    "â€™": "'",
    "â€œ": '"',
    "â€": '"',
    "â€“": "-",
    "â€”": "-",
    "â€¦": "...",
    "\u00a0": " ",      # Non-breaking space
    "\u200b": "",       # Zero-width space
    "\ufeff": ""        # BOM
}


def clean_text(text):
    """
    Clean article text while preserving its meaning.
    """

    if not text:
        return ""

    for bad, good in UNICODE_REPLACEMENTS.items():
        text = text.replace(bad, good)

    text = text.replace("\t", " ")

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(r"\n{3,}", "\n\n", text)

    text = re.sub(r"[ ]{2,}", " ", text)

    text = re.sub(r" +\n", "\n", text)

    return text.strip()


def clean_article(article):
    
    article["title"] = clean_text(article.get("title", ""))
    article["author"] = clean_text(article.get("author", ""))
    article["article_text"] = clean_text(article.get("article_text", ""))
    article["language"] = clean_text(article.get("language", ""))

    return article