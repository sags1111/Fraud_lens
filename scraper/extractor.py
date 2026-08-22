import requests
import trafilatura
from bs4 import BeautifulSoup
from datetime import datetime

from config import HEADERS, REQUEST_TIMEOUT


def extract_article(source, entry):
    
    url = entry.get("link", "")

    if not url:
        return None

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT
        )

        if response.status_code != 200:
            return None

        html = response.text

        text = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=False,
            include_links=False,
            favor_precision=True
        )

        if text is None:
            return None

        soup = BeautifulSoup(html, "html.parser")

        title = ""

        if soup.title:
            title = soup.title.get_text(strip=True)

        author = ""

        author_tag = soup.find("meta", attrs={"name": "author"})

        if author_tag:
            author = author_tag.get("content", "")

        language = soup.html.get("lang", "") if soup.html else ""

        publish_date = (
            entry.get("published", "")
            or entry.get("updated", "")
        )

        return {

            "url": url,

            "source": source,

            "title": title,

            "author": author,

            "publish_date": publish_date,

            "article_text": text,

            "language": language,

            "crawl_date": datetime.now()

        }

    except Exception as e:

        print(f"Error extracting: {url}")
        print(e)

        return None