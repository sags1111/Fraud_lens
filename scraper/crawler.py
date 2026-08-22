"""
Main Tech News Crawler
"""

import feedparser

from config import RSS_FEEDS
from extractor import extract_article
from validator import validate_article
from cleaner import clean_article

from database import (
    load_database,
    save_articles,
    get_existing_urls,
    article_exists
)


def crawl():

    # Load existing database
    database = load_database()

    # Existing URLs for duplicate detection
    existing_urls = get_existing_urls(database)

    # Store newly crawled articles
    articles = []

    # Read each RSS feed
    for source, rss in RSS_FEEDS.items():

        print(f"Crawling {source}...")

        feed = feedparser.parse(rss)

        for entry in feed.entries:

            url = entry.get("link", "")

            # Skip duplicate URLs
            if article_exists(url, existing_urls):
                continue

            # Extract article
            article = extract_article(source, entry)

            if article is None:
                continue

            # Validate article
            if not validate_article(article):
                continue

            # Clean article
            article = clean_article(article)

            # Save in memory
            articles.append(article)

            # Add URL to duplicate list
            existing_urls.add(url)

    # Save everything once
    database = save_articles(database, articles)

    print("\n" + "=" * 40)
    print("Crawling Finished")
    print("=" * 40)
    print(f"New Articles : {len(articles)}")
    print(f"Total Articles : {len(database)}")
    print("=" * 40)


if __name__ == "__main__":
    crawl()