import json
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import unescape
import re

# Madda RSS (asitti linkii barbaadde dabalii 500+ gochuu dandeessa)
RSS_FEEDS = [
    {"source": "BBC World", "url": "https://feeds.bbci.co.uk/news/world/rss.xml", "category": "News"},
    {"source": "Al Jazeera", "url": "https://www.aljazeera.com/xml/rss/all.xml", "category": "News"},
    {"source": "TechCrunch", "url": "https://feeds.feedburner.com/TechCrunch/", "category": "Technology"},
    {"source": "The Verge", "url": "https://www.theverge.com/rss/index.xml", "category": "Technology"},
    {"source": "BBC Sport", "url": "https://feeds.bbci.co.uk/sport/rss.xml", "category": "Sports"},
    {"source": "ESPN", "url": "https://www.espn.com/espn/rss/news", "category": "Sports"},
    {"source": "NASA", "url": "https://www.nasa.gov/rss/dyn/breaking_news.rss", "category": "Learning"},
]

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", "", unescape(text))
    return " ".join(text.split())[:240]

def fetch_one(feed):
    items = []
    try:
        req = urllib.request.Request(
            feed["url"],
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=10) as res:
            data = res.read()
        root = ET.fromstring(data)

        for entry in root.findall(".//item")[:5]:
            title = clean_text(entry.findtext("title"))
            body = clean_text(entry.findtext("description"))
            link = (entry.findtext("link") or "").strip()

            image = ""
            media = entry.find("{http://search.yahoo.com/mrss/}thumbnail")
            if media is not None:
                image = media.attrib.get("url", "")
            if not image:
                enclosure = entry.find("enclosure")
                if enclosure is not None and "image" in enclosure.attrib.get("type", ""):
                    image = enclosure.attrib.get("url", "")

            if title:
                items.append({
                    "source": feed["source"],
                    "category": feed["category"],
                    "title": title,
                    "body": body or title,
                    "image": image,
                    "mediaUrl": link
                })
    except Exception:
        pass
    return items

def main():
    all_items = []
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [executor.submit(fetch_one, f) for f in RSS_FEEDS]
        for future in as_completed(futures):
            all_items.extend(future.result())

    # Oduu haaraa 120 qofa save godha akka faayiliin hin guddannedhaaf
    output = {"items": all_items[:120]}
    with open("feed.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(output['items'])} items to feed.json")

if __name__ == "__main__":
    main()
