# 📚 Data Analytics Internship — CodeAlpha Projects

> **Intern:** Gohit Gupta  
> **Organisation:** CodeAlpha  
> **Domain:** Data Analytics  
> **Repo:** `book-scraper` — Web Scraping + Data Visualization on books.toscrape.com

---

## 📌 Table of Contents
- [Project Overview](#-project-overview)
- [Task 1 — Web Scraping](#-task-1--web-scraping)
- [Task 3 — Data Visualization](#-task-3--data-visualization)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [Key Insights](#-key-insights)
- [Tech Stack](#-tech-stack)

---

## 🎯 Project Overview

This repository covers **2 tasks** from the CodeAlpha Data Analytics Internship. Both tasks use the same dataset — ~200 books scraped from [books.toscrape.com](https://books.toscrape.com) — creating a complete end-to-end data pipeline:

```
Scrape Data  →  Export to CSV  →  Analyse  →  Visualize
 (Task 1)                                      (Task 3)
```

---

## 🕸️ Task 1 — Web Scraping

**Goal:** Extract structured book data from a public website using Python.

### What it does
- Crawls all pages of **books.toscrape.com** using `requests` + `BeautifulSoup`
- Extracts **title, price, star rating, availability, category, and URL** for every book
- Handles errors gracefully with **retry logic** and **polite crawl delays**
- Exports the full dataset to **CSV**

### Scripts
| File | Purpose |
|---|---|
| `scraper.py` | Main crawler — fetches & parses all catalogue pages |
| `analyse.py` | Prints a clean summary of the scraped dataset |

### Usage
```bash
# Scrape all ~50 pages (~1,000 books)
python scraper.py

# Quick test — first 3 pages only
python scraper.py --pages 3

# Custom output path
python scraper.py --output my_data/output.csv

# Analyse the data
python analyse.py
```

### CSV Schema
| Column | Type | Example |
|---|---|---|
| `title` | string | `A Light in the Attic` |
| `price` | float | `51.77` |
| `rating` | int (1–5) | `3` |
| `availability` | string | `In stock` |
| `category` | string | `Poetry` |
| `url` | string | `https://books.toscrape.com/...` |

### Key Design Features
- ✅ Retry logic with exponential back-off
- ✅ 0.5s crawl delay between pages (ethical scraping)
- ✅ `@dataclass` typed data model
- ✅ CLI flags (`--pages`, `--output`)
- ✅ Real-time logging with timestamps

---

## 📊 Task 3 — Data Visualization

**Goal:** Transform raw data into clear, meaningful visual insights.

### What it does
Generates **7 professional charts** from the scraped dataset using `Matplotlib` and `Seaborn`.

### Charts Produced

| Chart | Question Answered |
|---|---|
| 📊 Dashboard (2×2 grid) | Full summary at a glance |
| 📈 Price Distribution | How are book prices spread? |
| ⭐ Rating Distribution | Which star ratings are most common? |
| 📚 Top Categories | Which genres have the most books? |
| 💷 Avg Price by Category | Which genres are most expensive? |
| 📦 Price vs Rating (Boxplot) | Do higher-rated books cost more? |
| 💰 Top 10 Expensive Books | What are the priciest books? |

### Script
| File | Purpose |
|---|---|
| `visualize.py` | Generates all 7 charts and saves to `charts/` |

### Usage
```bash
# Make sure books.csv exists first (run scraper.py)
python visualize.py
# Charts saved to charts/ folder
```

### Dashboard Preview
> All 7 visualizations are saved in the `charts/` folder.  
> The dashboard (`charts/00_dashboard.png`) shows the full summary in one view.

---

## 🗂️ Project Structure

```
book-scraper/
│
├── scraper.py                  # Task 1 — Web crawler
├── analyse.py                  # Task 1 — Data summary
├── visualize.py                # Task 3 — Chart generator
├── requirements.txt            # All dependencies
├── README.md                   # This file
│
├── data/
│   └── books.csv               # Scraped dataset (generated)
│
└── charts/                     # Task 3 output (generated)
    ├── 00_dashboard.png
    ├── 01_price_distribution.png
    ├── 02_rating_distribution.png
    ├── 03_top_categories.png
    ├── 04_avg_price_by_category.png
    ├── 05_price_vs_rating_boxplot.png
    └── 06_top10_expensive_books.png
```

---

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/gohitgupta30-prog/book-scraper.git
cd book-scraper

# 2. Install dependencies
pip install -r requirements.txt

# 3. Scrape the data
python scraper.py

# 4. Analyse it
python analyse.py

# 5. Visualize it
python visualize.py
```

---

## 🔑 Key Insights

- 📦 **~200 books** analysed across **25 categories**
- 💷 **Average price:** £35.00 | **Median:** £34.70
- ⭐ Ratings are evenly distributed — no strong bias toward any star count
- 📚 **Mystery** and **Sequential Art** are the largest categories
- 💡 **No strong correlation** between price and star rating — expensive ≠ better rated

---

## ⚙️ Tech Stack

| Library | Use |
|---|---|
| `requests` | HTTP requests & retries |
| `beautifulsoup4` | HTML parsing |
| `pandas` | Data loading & grouping |
| `matplotlib` | Chart rendering & layout |
| `seaborn` | Statistical chart styling |
| `csv` / `logging` | Export & real-time logs |

---

## 📄 License

MIT — free to use, adapt, and share with attribution.

---

*Built as part of the CodeAlpha Data Analytics Internship*  
*Tasks completed: Task 1 (Web Scraping) · Task 3 (Data Visualization)*
