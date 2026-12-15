from bot import format_news, normalize_category


def test_normalize_category():
    assert normalize_category("  TEKNOLOJI  ") == "teknoloji"


def test_format_news_includes_category_and_links():
    text = format_news(
        "teknoloji",
        [("Example headline", "https://example.com/news")],
    )

    assert "Technology" in text or "Teknoloji" in text
    assert "Example headline" in text
    assert "https://example.com/news" in text


def test_format_news_handles_empty_feed():
    text = format_news("spor", [])

    assert "could not be retrieved" in text or "alınamadı" in text
