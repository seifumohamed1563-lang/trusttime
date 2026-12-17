import json
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
import re

BASE_GLOBAL_FEEDS = [
    ("BBC World", "https://feeds.bbci.co.uk/news/world/rss.xml", "News", "EN"),
    ("BBC Africa", "https://feeds.bbci.co.uk/news/world/africa/rss.xml", "News", "EN"),
    ("Al Jazeera All", "https://www.aljazeera.com/xml/rss/all.xml", "News", "EN"),
    ("NYT World", "https://rss.nytimes.com/services/xml/rss/nyt/World.xml", "News", "EN"),
    ("The Guardian World", "https://www.theguardian.com/world/rss", "News", "EN"),
    ("DW World", "https://rss.dw.com/rdf/rss-en-all", "News", "EN"),
    ("France 24 World", "https://www.france24.com/en/rss", "News", "EN"),
    ("NPR World", "https://feeds.npr.org/1004/rss.xml", "News", "EN"),
    ("UN News", "https://news.un.org/feed/subscribe/en/news/all/rss.xml", "News", "EN"),
    ("TechCrunch", "https://feeds.feedburner.com/TechCrunch/", "Technology", "EN"),
    ("The Verge", "https://www.theverge.com/rss/index.xml", "Technology", "EN"),
    ("Wired", "https://www.wired.com/feed/rss", "Technology", "EN"),
    ("Ars Technica", "https://feeds.arstechnica.com/arstechnica/index", "Technology", "EN"),
    ("Hacker News", "https://hnrss.org/frontpage", "Technology", "EN"),
    ("MIT Tech Review", "https://www.technologyreview.com/feed/", "Technology", "EN"),
    ("NASA Breaking", "https://www.nasa.gov/rss/dyn/breaking_news.rss", "Learning", "EN"),
    ("ScienceDaily", "https://www.sciencedaily.com/rss/all.xml", "Learning", "EN"),
    ("MIT News", "https://news.mit.edu/rss/feed", "Learning", "EN"),
    ("BBC Science", "https://feeds.bbci.co.uk/news/science_and_environment/rss.xml", "Learning", "EN"),
    ("BBC Sport", "https://feeds.bbci.co.uk/sport/rss.xml", "Plays", "EN"),
    ("ESPN Top", "https://www.espn.com/espn/rss/news", "Plays", "EN"),
    ("Sky Sports Football", "https://www.skysports.com/rss/12040", "Plays", "EN"),
    ("The Guardian Football", "https://www.theguardian.com/football/rss", "Plays", "EN"),
    ("BBC Business", "https://feeds.bbci.co.uk/news/business/rss.xml", "Community", "EN"),
    ("WHO News", "https://www.who.int/rss-feeds/news-english.xml", "Community", "EN"),
]

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def fetch_rss(name, url, category, lang, limit=4):
    items = []
    req = urllib.request.Request(url, headers={"User-Agent": "TrustTimeBot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        entries = root.findall(".//item") or root.findall(".//{http://www.w3.org/2005/Atom}entry")

        for entry in entries[:limit]:
            title = entry.findtext("title") or entry.findtext("{http://www.w3.org/2005/Atom}title") or ""
            desc = (
                entry.findtext("description")
                or entry.findtext("{http://www.w3.org/2005/Atom}summary")
                or ""
            )
            link = entry.findtext("link") or ""
            if not link:
                link_el = entry.find("{http://www.w3.org/2005/Atom}link")
                if link_el is not None:
                    link = link_el.attrib.get("href", "")

            if title:
                items.append({
                    "category": category,
                    "source": name,
                    "lang": lang,
                    "title": clean_text(title),
                    "body": clean_text(desc)[:300] or clean_text(title),
                    "image": "",
                    "mediaUrl": link.strip()
                })
    except Exception:
        pass
    return items

def main():
    all_items = []
    for name, url, category, lang in BASE_GLOBAL_FEEDS:
        all_items.extend(fetch_rss(name, url, category, lang, limit=4))

    output = {
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "total": len(all_items),
        "items": all_items[:300]
    }

    with open("feed.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
