"""
Database Module
Handles all CSV operations.
"""

import os
import pandas as pd

from config import CSV_FILE


COLUMNS = [
    "url",
    "source",
    "title",
    "author",
    "publish_date",
    "article_text",
    "language",
    "crawl_date"
]


def load_database():

    if not os.path.exists(CSV_FILE):

        df = pd.DataFrame(columns=COLUMNS)

        df.to_csv(
            CSV_FILE,
            index=False,
            encoding="utf-8-sig"
        )

        return df

    return pd.read_csv(
        CSV_FILE,
        encoding="utf-8-sig"
    )


def get_existing_urls(database):

    if database.empty:
        return set()

    return set(database["url"].dropna())


def save_articles(database, articles):

    if not articles:
        return database

    new_df = pd.DataFrame(articles)

    database = pd.concat(
        [database, new_df],
        ignore_index=True
    )

    database.to_csv(
        CSV_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    return database


def article_exists(url, existing_urls):

    return url in existing_urls