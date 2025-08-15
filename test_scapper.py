import cloudscraper
html = cloudscraper.create_scraper().get("https://forvo.com/word/読む/").text
open("debug_dump.html", "w", encoding="utf-8").write(html)