# ==============================
# 1. IMPORT LIBRARIES
# ==============================

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime


# ==============================
# 2. WEBSITE SETTINGS
# ==============================

BASE_URL = "https://www.bbc.com"
NEWS_URL = "https://www.bbc.com/news"


# ==============================
# 3. GET BBC NEWS PAGE
# ==============================

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    NEWS_URL,
    headers=headers
)

print("Status Code:", response.status_code)


# ==============================
# 4. PARSE HTML
# ==============================

soup = BeautifulSoup(
    response.text,
    "lxml"
)


# ==============================
# 5. FIND NEWS LINKS
# ==============================

articles = soup.find_all(
    "a",
    href=True
)

news_data = []


# ==============================
# 6. EXTRACT HEADLINE AND URL
# ==============================

for article in articles:

    headline = article.get_text(
        strip=True
    )

    link = article.get("href")


    # Only BBC news article links
    if (
        headline
        and link
        and link.startswith("/news/")
    ):

        # Convert relative URL to full URL
        full_url = BASE_URL + link


        # Store news information
        news_data.append({

            "headline": headline,

            "url": full_url,

            "source": "BBC",

            "published_date": "",

            "scraped_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        })


# ==============================
# 7. CREATE DATAFRAME
# ==============================

df = pd.DataFrame(
    news_data
)


# ==============================
# 8. REMOVE DUPLICATES
# ==============================

df = df.drop_duplicates(
    subset=["headline"]
)


# ==============================
# 9. CATEGORY CLASSIFICATION
# ==============================

def classify_category(headline):

    headline = headline.lower()


    # ------------------------------
    # Sports
    # ------------------------------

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


    # ------------------------------
    # Politics
    # ------------------------------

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


    # ------------------------------
    # Technology
    # ------------------------------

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


    # ------------------------------
    # Business
    # ------------------------------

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


    # ------------------------------
    # Health
    # ------------------------------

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


    # ------------------------------
    # Check Sports
    # ------------------------------

    for word in sports_words:

        if word in headline:
            return "Sports"


    # ------------------------------
    # Check Politics
    # ------------------------------

    for word in politics_words:

        if word in headline:
            return "Politics"


    # ------------------------------
    # Check Technology
    # ------------------------------

    for word in technology_words:

        if word in headline:
            return "Technology"


    # ------------------------------
    # Check Business
    # ------------------------------

    for word in business_words:

        if word in headline:
            return "Business"


    # ------------------------------
    # Check Health
    # ------------------------------

    for word in health_words:

        if word in headline:
            return "Health"


    # ------------------------------
    # Other
    # ------------------------------

    return "Other"


# Apply category to every headline

df["category"] = df["headline"].apply(
    classify_category
)


# ==============================
# 10. SAVE DATA TO CSV
# ==============================

df.to_csv(
    "data/bbc_news.csv",
    index=False
)


# ==============================
# 11. DISPLAY RESULT
# ==============================

print(
    "\nTotal news:",
    len(df)
)

print(
    "News saved successfully!"
)

print(
    "CSV file: data/bbc_news.csv"
)S