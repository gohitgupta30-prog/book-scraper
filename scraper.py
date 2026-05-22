import requests
from bs4 import BeautifulSoup
import csv
import time
import logging
from dataclasses import dataclass, fields, astuple
from typing import Optional
 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)
 
@dataclass
class Book:
    title: str
    price: float
    rating: int          # 1–5
    availability: str
    category: str
    url: str
RATING_MAP = {
    "One": 1, "Two": 2, "Three": 3,
    "Four": 4, "Five": 5,
}
 
BASE_URL  = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"
 
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; BookScraper/1.0; "
        "+https://github.com/your-username/book-scraper)"
    )
}
 
 
def get_soup(url: str, retries: int = 3) -> Optional[BeautifulSoup]:
    """Fetch a URL and return a BeautifulSoup object, with retries."""
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.text, "html.parser")
        except requests.RequestException as exc:
            log.warning("Attempt %d/%d failed for %s — %s", attempt, retries, url, exc)
            time.sleep(2 * attempt)
    log.error("All retries exhausted for %s", url)
    return None
 
def parse_books(soup: BeautifulSoup, category: str) -> list[Book]:
    books = []
    for article in soup.select("article.product_pod"):
        # Title
        title_tag = article.select_one("h3 > a")
        title = title_tag["title"] if title_tag else "Unknown"
        price_tag = article.select_one("p.price_color")
        try:
            price = float(price_tag.text.strip().replace("£", "").replace("Â", ""))
        except (ValueError, AttributeError):
            price = 0.0
        rating_tag = article.select_one("p.star-rating")
        rating_word = rating_tag["class"][1] if rating_tag else "Zero"
        rating = RATING_MAP.get(rating_word, 0)
        avail_tag = article.select_one("p.availability")
        availability = avail_tag.text.strip() if avail_tag else "Unknown"

        href = title_tag["href"] if title_tag else ""
        full_url = BASE_URL + href.replace("../", "")
 
        books.append(Book(title, price, rating, availability, category, full_url))
 
    return books
 
 
def get_next_page(soup: BeautifulSoup, current_url: str) -> Optional[str]:
    next_btn = soup.select_one("li.next > a")
    if not next_btn:
        return None
    next_href = next_btn["href"]
    if "catalogue/" in current_url:
        base = current_url.rsplit("/", 1)[0]
        return f"{base}/{next_href}"
    return BASE_URL + next_href
 
 
def scrape_all_books(max_pages: Optional[int] = None) -> list[Book]:
  
    all_books: list[Book] = []
    url = START_URL
    page = 1
 
    while url:
        log.info("Scraping page %d — %s", page, url)
        soup = get_soup(url)
        if soup is None:
            break

        breadcrumb = soup.select("ul.breadcrumb li")
        category = breadcrumb[-2].text.strip() if len(breadcrumb) >= 2 else "All"
 
        books = parse_books(soup, category)
        all_books.extend(books)
        log.info("  → Found %d books (total so far: %d)", len(books), len(all_books))
 
        if max_pages and page >= max_pages:
            log.info("Reached max_pages limit (%d). Stopping.", max_pages)
            break
 
        url = get_next_page(soup, url)
        page += 1
        time.sleep(0.5)  
 
    return all_books
 
 
def save_to_csv(books: list[Book], filepath: str) -> None:
    """Write the list of Book objects to a CSV file."""
    headers = [f.name for f in fields(Book)]
    with open(filepath, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(headers)
        writer.writerows(astuple(b) for b in books)
    log.info("Saved %d records → %s", len(books), filepath)
 
 
if __name__ == "__main__":
    import argparse, os
 
    parser = argparse.ArgumentParser(
        description="Scrape books.toscrape.com and export to CSV."
    )
    parser.add_argument(
        "--pages",
        type=int,
        default=None,
        metavar="N",
        help="Max number of pages to scrape (default: all ~50 pages)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="data/books.csv",
        help="Output CSV file path (default: data/books.csv)",
    )
    args = parser.parse_args()
 
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
 
    log.info("Starting scraper …")
    books = scrape_all_books(max_pages=args.pages)
    save_to_csv(books, args.output)
    log.info("Done! Total books scraped: %d", len(books))