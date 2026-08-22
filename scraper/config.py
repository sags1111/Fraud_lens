"""
Configuration for the Tech News Crawler
"""

CSV_FILE = "data/tech_news_database1.csv"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/137.0 Safari/537.36"
    )
}

REQUEST_TIMEOUT = 20

MIN_WORDS = 250

MIN_TITLE_LENGTH = 5

RSS_FEEDS = {

    "TechCrunch":
        "https://techcrunch.com/feed/",

    "The Verge":
        "https://www.theverge.com/rss/index.xml",

    "Ars Technica":
        "https://feeds.arstechnica.com/arstechnica/index",

    "MIT Technology Review":
        "https://www.technologyreview.com/feed/",

    "VentureBeat":
        "https://venturebeat.com/feed/",

    "ZDNet":
        "https://www.zdnet.com/news/rss.xml",

    "InfoWorld":
        "https://www.infoworld.com/index.rss",

    "Computerworld":
        "https://www.computerworld.com/index.rss",

    "Tom's Hardware":
        "https://www.tomshardware.com/feeds/all",

#    "OpenAI News":
#        "https://openai.com/news/rss.xml",

    "Google DeepMind":
        "https://deepmind.google/blog/rss.xml",

    "BleepingComputer":
        "https://www.bleepingcomputer.com/feed/",

    "The Hacker News":
        "https://feeds.feedburner.com/TheHackersNews",

    "Krebs on Security":
        "https://krebsonsecurity.com/feed/",

    "SecurityWeek":
        "https://www.securityweek.com/feed/",

    "The Record":
        "https://therecord.media/feed",

    "IEEE Spectrum":
        "https://spectrum.ieee.org/feed",

    "ACM TechNews":
        "https://technews.acm.org/rss.xml",

    "TechRadar":
        "https://www.techradar.com/rss",

    "The Next Web":
        "https://thenextweb.com/feed/",
    
    "Slashdot":
        "http://rss.slashdot.org/Slashdot/slashdotMain"
}
    
