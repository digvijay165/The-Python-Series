# Python Web Scraper

<p align="center"><img src="docs/slides/01.jpg" width="420" alt="Python Web Scraper cover slide"></p>

Scrapes book titles, prices and cover images from books.toscrape.com and compares each price to a target.

Part 6 of 9 in my **Python Series**.

## How to run

```bash
pip install -r requirements.txt
python web_scraper.py
```

Covers are saved to a `product_images/` folder next to the script. It uses [books.toscrape.com](http://books.toscrape.com), a site built for practising scraping.

## What I learned

- Fetching pages with `requests` (with timeouts)
- Navigating HTML with BeautifulSoup
- Turning "£51.77" into a number
- Downloading images to disk
- Handling several product URLs in one run

## Slides

<p>
<img src="docs/slides/02.jpg" width="240" alt="Slide 2">
<img src="docs/slides/03.jpg" width="240" alt="Slide 3">
<img src="docs/slides/04.jpg" width="240" alt="Slide 4">
</p>

## The Python Series

1. [Python Basics](../01-python-basics)
2. [Tkinter Calculator](../02-tkinter-calculator)
3. [Python + PostgreSQL](../03-python-postgresql)
4. [Flask Registration Form](../04-flask-registration-form)
5. [Django REST Blog API](../05-django-rest-blog-api)
6. **Python Web Scraper**
7. [OpenCV Practicals](../07-opencv-practicals)
8. [Selenium Automation](../08-selenium-automation)
9. [Python Chat App](../09-python-chat-app)
