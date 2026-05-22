# 📚 Book Scraper — Web Scraping with Python & BeautifulSoup

> **Data Analytics Internship — Task 1: Web Scraping**  
> Extracting, cleaning, and analysing book data from [books.toscrape.com](https://books.toscrape.com)

---

## 🎯 Project Overview

This project demonstrates end-to-end web scraping using Python. It crawls the entire **books.toscrape.com** catalogue (~1,000 books across 50 pages), extracts structured data, exports it to CSV, and performs a concise analysis of the dataset.

| Dimension | Detail |
|---|---|
| **Target site** | https://books.toscrape.com |
| **Pages crawled** | Up to 50 (all catalogue pages) |
| **Books collected** | ~1,000 |
| **Fields extracted** | Title, Price, Star Rating, Availability, Category, URL |
| **Output** | `data/books.csv` |

---

## 🗂️ Project Structure

```
book-scraper/
│
├── scraper.py        # Main crawler — fetches & parses all pages
├── analyse.py        # Summarises the scraped dataset
├── requirements.txt  # Python dependencies
├── data/
│   └── books.csv     # Output (generated after running scraper.py)
└── README.md
```

---

## ⚙️ Tech Stack

| Library | Purpose |
|---|---|
| `requests` | HTTP requests & session handling |
| `BeautifulSoup4` | HTML parsing & data extraction |
| `csv` (stdlib) | Writing structured data to CSV |
| `logging` (stdlib) | Real-time progress & error logs |
| `dataclasses` (stdlib) | Clean data modelling (`Book`) |

---

## 🚀 Quick Start

### 1 — Clone the repository

```bash
git clone https://github.com/your-username/book-scraper.git
cd book-scraper
```

### 2 — Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### 4 — Run the scraper

```bash
# Scrape ALL ~50 pages (≈ 1,000 books) → saved to data/books.csv
python scraper.py

# Quick test — scrape only the first 3 pages
python scraper.py --pages 3

# Custom output path
python scraper.py --output my_data/output.csv
```

### 5 — Analyse the data

```bash
python analyse.py
```

**Sample output:**
```
====================================================
  BOOKS.TOSCRAPE.COM — DATA SUMMARY
====================================================

Total books scraped               1000
Average price (£)                35.07
Median price (£)                 34.00
Cheapest book (£)                10.00
Most expensive book (£)          59.77
Average star rating               3.07

── Rating Distribution ──────────────────────
  ★★★★★   214 books  ██████████████████████████████████████████
  ★★★★    179 books  ███████████████████████████████████
  ★★★     200 books  ████████████████████████████████████████
  ★★      195 books  ███████████████████████████████████████
  ★       212 books  ██████████████████████████████████████████

── Top 10 Categories by Book Count ──────────
  Default                   1000 books
  ...
```

---

## 📊 CSV Schema

| Column | Type | Example |
|---|---|---|
| `title` | string | `A Light in the Attic` |
| `price` | float | `51.77` |
| `rating` | int (1–5) | `3` |
| `availability` | string | `In stock` |
| `category` | string | `Poetry` |
| `url` | string | `https://books.toscrape.com/...` |

---

## 🧠 How It Works

```
START
  │
  ▼
Fetch catalogue page (requests.get)
  │
  ▼
Parse HTML (BeautifulSoup)
  │
  ├─ Extract all <article.product_pod> elements
  │     ├─ Title       → <h3><a title="...">
  │     ├─ Price       → <p.price_color>
  │     ├─ Rating      → <p.star-rating class="Three">
  │     ├─ Availability→ <p.availability>
  │     └─ URL         → <h3><a href="...">
  │
  ├─ Find next page link → <li.next><a href="...">
  │
  └─ Repeat until no next page
       │
       ▼
    Save to CSV (csv.writer)
```

Key design decisions:
- **Retry logic** — each request retries up to 3× with exponential back-off
- **Polite crawling** — 0.5 s delay between pages to avoid overwhelming the server
- **`@dataclass`** — clean, typed data model (`Book`) instead of raw dicts
- **CLI flags** — `--pages` and `--output` for flexible usage

---

## 📌 Ethical Scraping Practices

- ✅ Respects `robots.txt` (books.toscrape.com is a public practice site designed for scraping)
- ✅ Includes a descriptive `User-Agent` header
- ✅ Uses a crawl delay between requests
- ✅ Does **not** bypass authentication or scrape personal data

---

## 📄 License

MIT — free to use, adapt, and share with attribution.

---

*Built as part of the Data Analytics Internship — Task 1: Web Scraping*
