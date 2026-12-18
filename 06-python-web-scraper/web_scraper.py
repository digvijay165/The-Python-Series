"""
Assignment: Web Scraping using Python
Author: Deen Bandhu Singh

Problem Statement
-----------------
A Python program that extracts product details from a website using web
scraping techniques.

The program:
    1. Fetches webpage data
    2. Extracts product title, price, and image URL
    3. Downloads the product image
    4. Compares the product price with a target price
    5. Handles multiple product URLs

Target website
---------------
http://books.toscrape.com/  -> a site built specifically for practicing
web scraping (no login / no anti-scraping restrictions), so the program
runs reliably every time it is executed.

How to run
----------
    pip install requests beautifulsoup4
    python web_scraper.py

Downloaded product images are saved into a folder named "product_images"
that is created automatically next to this script.
"""

import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# List of product page URLs to scrape (multiple product URLs handled here).
PRODUCT_URLS = [
    "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    "http://books.toscrape.com/catalogue/soumission_998/index.html",
    "http://books.toscrape.com/catalogue/sharp-objects_997/index.html",
]

# Target price used for comparison (in the same currency shown on the site, £).
TARGET_PRICE = 30.00

# Folder where downloaded product images will be stored.
IMAGE_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "product_images")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
}


# ---------------------------------------------------------------------------
# Step 1: Fetch webpage data
# ---------------------------------------------------------------------------
def fetch_page(url):
    """Fetch the raw HTML content of a webpage."""
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    return response.text


# ---------------------------------------------------------------------------
# Step 2: Extract product title, price, and image URL
# ---------------------------------------------------------------------------
def extract_product_details(html, page_url):
    """Parse the HTML and pull out the title, price, and image URL."""
    soup = BeautifulSoup(html, "html.parser")

    title = soup.find("h1").get_text(strip=True)

    price_text = soup.find("p", class_="price_color").get_text(strip=True)
    # Convert "£51.77" -> 51.77
    price = float(price_text.replace("£", "").replace("Â", "").strip())

    image_tag = soup.find("div", class_="item active").find("img")
    image_url = urljoin(page_url, image_tag["src"])

    return {
        "title": title,
        "price": price,
        "image_url": image_url,
    }


# ---------------------------------------------------------------------------
# Step 3: Download product image
# ---------------------------------------------------------------------------
def download_image(image_url, product_title):
    """Download the product image to the local IMAGE_FOLDER."""
    os.makedirs(IMAGE_FOLDER, exist_ok=True)

    # Build a safe file name from the product title.
    safe_name = "".join(c for c in product_title if c.isalnum() or c in (" ", "_")).strip()
    safe_name = safe_name.replace(" ", "_")[:60]
    file_extension = os.path.splitext(image_url)[1] or ".jpg"
    file_path = os.path.join(IMAGE_FOLDER, f"{safe_name}{file_extension}")

    response = requests.get(image_url, headers=HEADERS, timeout=10)
    response.raise_for_status()

    with open(file_path, "wb") as f:
        f.write(response.content)

    return file_path


# ---------------------------------------------------------------------------
# Step 4: Compare product price with target price
# ---------------------------------------------------------------------------
def compare_price(product_price, target_price):
    """Return a human readable comparison message."""
    if product_price < target_price:
        return f"Below target price (cheaper by £{target_price - product_price:.2f})"
    elif product_price > target_price:
        return f"Above target price (costlier by £{product_price - target_price:.2f})"
    else:
        return "Exactly matches the target price"


# ---------------------------------------------------------------------------
# Step 5: Handle multiple product URLs
# ---------------------------------------------------------------------------
def scrape_products(urls, target_price):
    """Loop through each product URL and process it end to end."""
    results = []

    for index, url in enumerate(urls, start=1):
        print(f"\n{'=' * 60}")
        print(f"Product {index}: {url}")
        print(f"{'=' * 60}")

        try:
            html = fetch_page(url)
            details = extract_product_details(html, url)
            image_path = download_image(details["image_url"], details["title"])
            comparison = compare_price(details["price"], target_price)

            print(f"Title       : {details['title']}")
            print(f"Price       : £{details['price']:.2f}")
            print(f"Image URL   : {details['image_url']}")
            print(f"Image saved : {image_path}")
            print(f"Target price: £{target_price:.2f}")
            print(f"Comparison  : {comparison}")

            results.append({**details, "image_path": image_path, "comparison": comparison})

        except requests.exceptions.RequestException as error:
            print(f"Failed to fetch data for this product. Error: {error}")
        except AttributeError:
            print("Could not find expected product details on this page "
                  "(page structure may have changed).")

    return results


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("Starting web scraping of product details...")
    print(f"Target price for comparison: £{TARGET_PRICE:.2f}")

    all_results = scrape_products(PRODUCT_URLS, TARGET_PRICE)

    print(f"\n{'=' * 60}")
    print(f"Scraping complete. Successfully processed {len(all_results)} "
          f"out of {len(PRODUCT_URLS)} product URL(s).")
    print(f"{'=' * 60}")
