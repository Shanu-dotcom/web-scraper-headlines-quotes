import json
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "StudentLearningProject/1.0 (polite educational scraper)"
}

def scrape_quotes():
    """Collect quotes, authors, and tags from the practice website."""
    url = BASE_URL
    all_quotes = []

    with requests.Session() as session:
        session.headers.update(HEADERS)

        while url:
            response = session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")

            for quote_box in soup.select("div.quote"):
                text_tag = quote_box.select_one("span.text")
                author_tag = quote_box.select_one("small.author")

                # Skip incomplete records safely.
                if text_tag is None or author_tag is None:
                    continue

                all_quotes.append({
                    "text": text_tag.get_text(strip=True),
                    "author": author_tag.get_text(strip=True),
                    "tags": [
                        tag.get_text(strip=True)
                        for tag in quote_box.select("a.tag")
                    ],
                })

            next_link = soup.select_one("li.next a")
            url = urljoin(BASE_URL, next_link["href"]) if next_link else None

            if url:
                time.sleep(1)  # Be polite to the practice website.

    return all_quotes


def save_outputs(quotes):
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)

    with open("quotes.txt", "w", encoding="utf-8") as file:
        for number, quote in enumerate(quotes, start=1):
            file.write(f"{number}. {quote['text']}\n")
            file.write(f"   Author: {quote['author']}\n")
            file.write(f"   Tags: {', '.join(quote['tags']) or 'None'}\n\n")


def print_summary(quotes):
    print(f"Total quotes collected: {len(quotes)}")

    if not quotes:
        print("No quotes were collected.")
        return

    author_counts = Counter(item["author"] for item in quotes)
    tag_counts = Counter(
        tag for item in quotes for tag in item["tags"]
    )

    print(f"Most quoted author: {author_counts.most_common(1)[0][0]}")
    if tag_counts:
        print(f"Most common tag: {tag_counts.most_common(1)[0][0]}")
    else:
        print("Most common tag: No tags found")


def main():
    try:
        quotes = scrape_quotes()
        save_outputs(quotes)
        print_summary(quotes)
        print("Saved results to quotes.json and quotes.txt")
    except requests.RequestException as error:
        print(f"Network or website error: {error}")
    except (OSError, json.JSONDecodeError) as error:
        print(f"File error: {error}")


if __name__ == "__main__":
    main()
