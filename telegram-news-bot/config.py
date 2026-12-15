CATEGORIES = {
    "genel": {
        "title": "Genel",
        "feeds": [
            "https://www.aa.com.tr/tr/rss/default?cat=guncel",
        ],
    },
    "ekonomi": {
        "title": "Ekonomi",
        "feeds": [
            "https://www.aa.com.tr/tr/rss/default?cat=ekonomi",
        ],
    },
    "spor": {
        "title": "Spor",
        "feeds": [
            "https://www.aa.com.tr/tr/rss/default?cat=spor",
        ],
    },
    "teknoloji": {
        "title": "Teknoloji",
        "feeds": [
            "https://www.aa.com.tr/tr/rss/default?cat=teknoloji",
        ],
    },
    "dunya": {
        "title": "Dünya",
        "feeds": [
            "https://www.aa.com.tr/tr/rss/default?cat=dunya",
        ],
    },
    "bilim": {
        "title": "Bilim",
        "feeds": [
            "https://www.aa.com.tr/tr/rss/default?cat=bilim",
        ],
    },
    "kultur": {
        "title": "Kültür & Sanat",
        "feeds": [
            "https://www.aa.com.tr/tr/rss/default?cat=kultur-sanat",
        ],
    },
}

import os

MAX_NEWS = 5
DB_PATH = os.getenv("DB_PATH", "news_bot.db")
