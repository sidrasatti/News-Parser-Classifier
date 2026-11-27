from bs4 import BeautifulSoup
from scraper_utils import get_page
from websites import WEBSITES

import pandas as pd
import os
import json

from datetime import datetime
from urllib.parse import urljoin


# ==========================================
# CATEGORY CLASSIFICATION
# ==========================================

def classify_category(headline):

    headline = str(headline).lower()

    sports_words = [
        "football",
        "cricket",
        "tennis",
        "match",
        "player",
        "goal",
        "team",
        "sport",
        "olympic",
        "world cup"
    ]

    politics_words = [
        "government",
        "president",
        "minister",
        "election",
        "politics",
        "parliament",
        "political",
        "senate",
        "vote"
    ]

    technology_words = [
        "technology",
        "tech",
        "ai",
        "artificial intelligence",
        "computer",
        "software",
        "robot",
        "google",
        "microsoft",
        "apple"
    ]

    business_words = [
        "business",
        "market",
        "economy",
        "company",
        "bank",
        "stock",
        "finance",
        "money",
        "trade"
    ]

    health_words = [
        "health",
        "hospital",
        "doctor",
        "disease",
        "medicine",
        "medical",
        "cancer",
        "virus"
    ]

    for word in sports_words:
        if word in headline:
            return "Sports"

    for word in politics_words:
        if word in headline:
            return "Politics"

    for word in technology_words:
        if word in headline:
            return "Technology"

    for word in business_words:
        if word in headline:
            return "Business"

    for word in health_words:
        if word in headline:
            return "Health"

    return "Other"


# ==========================================
# GET PUBLISHED DATE
# ==========================================
def get_published_date(article_url):

    try:

        response = get_page(article_url)

        if response.status_code != 200:
            print(
                f"Could not get published date: HTTP {response.status_code}"
            )
            return ""

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )
        # ----------------------------------
        # METHOD 1: JSON-LD
        # ----------------------------------

        scripts = soup.find_all(
            "script",
            type="application/ld+json"
        )

        for script in scripts:

            try:

                raw_data = (
                    script.string
                    or script.get_text()
                )

                if not raw_data:
                    continue

                data = json.loads(raw_data)

                # Dictionary
                if isinstance(data, dict):

                    # Direct datePublished
                    if data.get("datePublished"):
                        return data["datePublished"]

                    # @graph
                    graph = data.get("@graph", [])

                    if isinstance(graph, list):

                        for item in graph:

                            if isinstance(item, dict):

                                if item.get("datePublished"):
                                    return item["datePublished"]

                # List
                elif isinstance(data, list):

                    for item in data:

                        if isinstance(item, dict):

                            if item.get("datePublished"):
                                return item["datePublished"]

            except Exception:
                continue


        # ----------------------------------
        # METHOD 2: META TAGS
        # ----------------------------------

        meta_options = [

            {
                "property": "article:published_time"
            },

            {
                "property": "og:published_time"
            },

            {
                "name": "date"
            },

            {
                "name": "publishdate"
            },

            {
                "name": "published_date"
            },

            {
                "name": "pubdate"
            }

        ]

        for attrs in meta_options:

            tag = soup.find(
                "meta",
                attrs=attrs
            )

            if tag:

                content = tag.get("content")

                if content:
                    return content.strip()


        # ----------------------------------
        # METHOD 3: TIME TAG
        # ----------------------------------

        time_tags = soup.find_all("time")

        for time_tag in time_tags:

            datetime_value = time_tag.get(
                "datetime"
            )

            if datetime_value:
                return datetime_value.strip()

            visible_text = time_tag.get_text(
                " ",
                strip=True
            )

            if visible_text:
                return visible_text.strip()


        return ""


    except Exception as error:

        print(
            f"Date error for {article_url}: {error}"
        )

        return ""


# ==========================================
# SCRAPE ONE WEBSITE
# ==========================================

def scrape_website(website):

    name = website["name"]
    url = website["url"]

    print("\n" + "=" * 60)
    print(f"Scraping {name}")
    print("=" * 60)

    try:

        response = get_page(url)

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

    except Exception as error:

        print(
            f"Could not scrape {name}: {error}"
        )

        return []


    articles = []

    scraped_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


    # ==========================================
    # FIND LINKS
    # ==========================================

    for article in soup.find_all(
        "a",
        href=True
    ):

        headline = article.get_text(
            " ",
            strip=True
        )

        link = article.get("href")


        # Ignore empty values
        if not headline or not link:
            continue


        # Ignore unnecessary links
        if link.startswith(
            (
                "#",
                "mailto:",
                "javascript:",
                "tel:"
            )
        ):
            continue


        # Make full URL
        full_url = urljoin(
            url,
            link
        )
        # Skip BBC live pages
        if name == "BBC" and "/news/live/" in full_url:
            continue


        # Only HTTP / HTTPS links
        if not full_url.startswith(
            (
                "http://",
                "https://"
            )
        ):
            continue


        # ======================================
        # CATEGORY
        # ======================================

        category = classify_category(
            headline
        )


        # ======================================
        # PUBLISHED DATE
        # ======================================

        published_date = get_published_date(
            full_url
        )


        # ======================================
        # STORE DATA
        # ======================================

        articles.append({

            "headline": headline,

            "url": full_url,

            "source": name,

            "category": category,

            "published_date": published_date,

            "scraped_at": scraped_time

        })


    # ==========================================
    # REMOVE DUPLICATES
    # ==========================================

    unique_articles = []

    seen = set()

    for article in articles:

        key = (
            article["headline"].strip().lower(),
            article["url"].strip()
        )

        if key not in seen:

            seen.add(key)

            unique_articles.append(
                article
            )


    # ==========================================
    # SHOW RESULTS
    # ==========================================

    print(
        f"{name}: {len(unique_articles)} articles found"
    )


    for article in unique_articles[:10]:

        print(
            "\nHeadline:",
            article["headline"]
        )

        print(
            "URL:",
            article["url"]
        )

        print(
            "Source:",
            article["source"]
        )

        print(
            "Category:",
            article["category"]
        )

        print(
            "Published:",
            article["published_date"]
        )

        print(
            "Scraped:",
            article["scraped_at"]
        )


    # ==========================================
    # CREATE DATA FOLDER
    # ==========================================

    os.makedirs(
        "data",
        exist_ok=True
    )


    # ==========================================
    # CREATE DATAFRAME
    # ==========================================

    df = pd.DataFrame(
        unique_articles
    )


    # ==========================================
    # SAVE CSV
    # ==========================================

    filename = (
        f"data/{name.lower()}_news.csv"
    )

    df.to_csv(
        filename,
        index=False
    )


    print(
        f"\n{name} data saved to: {filename}"
    )


    return unique_articles


# ==========================================
# RUN ALL WEBSITES
# ==========================================

if __name__ == "__main__":

    total_articles = 0

    for website in WEBSITES:

        scraped_articles = scrape_website(
            website
        )

        total_articles += len(
            scraped_articles
        )


    print("\n" + "=" * 60)

    print(
        "SCRAPING COMPLETED"
    )

    print(
        "Total articles:",
        total_articles
    )

    print("=" * 60)