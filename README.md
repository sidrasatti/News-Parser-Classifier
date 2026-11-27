# 📰 News Parser and Classifier

An end-to-end **news intelligence platform** that automatically scrapes news from 11 Pakistani and international websites, cleans and stores it, classifies every article into a category using **Machine Learning + LLM**, measures its **sentiment**, and presents everything on a searchable, filterable **Flask web dashboard**.

> Built during my Data Science & AI internship at **CENTech (Islamabad)**.

---

## ✨ Key Features

- **Multi-source scraping** from 11 news websites (5 Pakistani, 6 international), plus Google News RSS search for any custom keyword
- **RSS-first scraping strategy** with fallback to HTML parsing (Requests + BeautifulSoup) and a Selenium browser scraper for JavaScript-heavy or blocking sites
- **Data cleaning pipeline**: removes HTML, boilerplate and navigation noise, drops duplicates and normalizes all dates to one timezone
- **Hybrid AI classification** into 8 categories:
  1. Keyword rules (headline matches weighted higher)
  2. TF-IDF + Logistic Regression model trained on keyword-labelled articles
  3. Optional Claude LLM classification
- **Sentiment analysis** with VADER (60% headline + 40% article text)
- **Interactive dashboard**: filters by keyword, category, source, sentiment, date and time, plus charts, sorting, pagination and CSV export
- **Custom keywords & categories**: add keywords, upload keyword files and create categories; news is reclassified automatically
- **REST API endpoints** for news, statistics and scrape status
- **Production-ready**: automated tests, GitHub Actions CI, Docker and Render deployment configs

---

## 📊 Results

| Metric | Value |
|---|---|
| News sources | 11 websites + Google News search |
| Raw articles collected | 2,854 |
| Cleaned & classified articles | 1,645 |
| Categories | 8 (Politics, Sports, Technology, Business, Health, Entertainment, Science & Environment, World & Conflict) |

---

## 🌐 Websites Scraped

| Pakistani | International |
|---|---|
| Dawn | BBC News |
| ARY News | The Guardian |
| Geo News | CNN |
| Samaa | NBC News |
| | ABC News |
| | Fox News |
| | Euronews |

---

## 🛠️ Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Web App | Flask, Gunicorn, HTML, CSS, Chart.js |
| Scraping | Requests, BeautifulSoup4, lxml, Selenium |
| Data Processing | Pandas, python-dateutil |
| AI / ML | scikit-learn (TF-IDF, Logistic Regression), VADER Sentiment, Anthropic Claude API (optional) |
| Database | SQLite |
| Testing & DevOps | pytest, Git, GitHub Actions, Docker, Render |

---

## 📁 Project Structure

```
News-Parser-Classifier/
├── backend/        # Flask app, database, cleaning pipeline, classifier, HTML templates
├── scraper/        # RSS/HTML scraper, Selenium scraper, website list
└── requirements.txt
```

---

## 🚀 How to Run

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create the database tables
python backend/database.py

# 4. Scrape fresh news and process it
python scraper/scraper.py --max 30 --keywords "cricket,inflation"
python backend/processing.py

# 5. Start the web app
python backend/app.py
```

Then open **http://127.0.0.1:5000** in your browser.

**Optional:** to use Claude for classification, create a `.env` file with:
```
CLASSIFIER_BACKEND=claude
ANTHROPIC_API_KEY=your_api_key_here
```

---

## 🔮 Future Improvements

- Add more news sources and official news APIs
- Schedule automatic scraping
- Move to PostgreSQL for hosting
- Improve the classifier with more labelled data

---

## 👩‍💻 Author

**Sidra Sakhi**: Computer Science Student, CUST Islamabad
[LinkedIn](https://www.linkedin.com/in/sidra-sakhi-28a457264/) · [GitHub](https://github.com/sidrasatti)

