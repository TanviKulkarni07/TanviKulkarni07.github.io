#!/usr/bin/env python3
"""Refresh _data/substack.json, the article list shown on the blog page.

Substack blocks many cloud servers, GitHub's included, so this tries the feed
directly and then through rss2json.com. If both fail, the saved list is kept,
which means the blog page is never empty. Uses only the standard library.
"""

import datetime
import email.utils
import html
import json
import pathlib
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

SITE = "https://tanvi996461.substack.com"
FEED = SITE + "/feed"
DATA = pathlib.Path(__file__).resolve().parent.parent / "_data" / "substack.json"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}encoded"


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def article(title, url, description, date, content):
    cover = re.search(r'<img[^>]*?src="(https://substackcdn\.com/[^"]+)"', content)
    words = len(html.unescape(re.sub(r"<[^>]+>", " ", content)).split())
    return {
        "title": title.strip(),
        "url": url.strip(),
        "description": (description or "").strip(),
        "date": date.strftime("%Y-%m-%d"),
        "cover": html.unescape(cover.group(1)).replace("w_1456", "w_600") if cover else None,
        "minutes": words // 200 + 1,
    }


def from_substack():
    return [
        article(
            item.findtext("title", ""),
            item.findtext("link", ""),
            item.findtext("description", ""),
            email.utils.parsedate_to_datetime(item.findtext("pubDate", "")),
            item.findtext(CONTENT, ""),
        )
        for item in ET.fromstring(get(FEED)).iter("item")
    ]


def from_rss2json():
    data = json.loads(get("https://api.rss2json.com/v1/api.json?rss_url=" + urllib.parse.quote(FEED, safe="")))
    if data.get("status") != "ok":
        raise ValueError(data.get("message", "rss2json failed"))
    return [
        article(
            html.unescape(item["title"]),
            item["link"],
            html.unescape(item["description"]),
            datetime.datetime.strptime(item["pubDate"], "%Y-%m-%d %H:%M:%S"),
            item["content"],
        )
        for item in data["items"]
    ]


def main():
    saved = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else {"posts": []}
    for source, fetch in (("substack", from_substack), ("rss2json", from_rss2json)):
        try:
            fresh = [post for post in fetch() if post["title"] and post["url"].startswith(SITE + "/")]
            if not fresh:
                raise ValueError("no articles found")
        except Exception as error:  # any failure: try the next source
            print(f"{source}: {error}")
            continue
        # Feeds only carry recent articles, so keep older saved ones too.
        posts = {post["url"]: post for post in saved["posts"] + fresh}
        ordered = sorted(posts.values(), key=lambda post: post["date"], reverse=True)
        DATA.write_text(json.dumps({"source": source, "posts": ordered}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{source}: {len(fresh)} article(s)")
        return
    saved["source"] = "saved copy"
    DATA.write_text(json.dumps(saved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
