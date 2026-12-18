# Python Chat App

<p align="center"><img src="docs/slides/01.jpg" width="420" alt="Python Chat App cover slide"></p>

A two-window desktop chat app in Python: TCP sockets, a background listener thread and a shared Tkinter interface.

Part 9 of 9 in my **Python Series**.

## How to run

Open two terminals in this folder. Start the server first, then the client:

```bash
python server.py
```

```bash
python client.py
```

Or run `python main.py` and pick a side.

## What I learned

- TCP sockets: bind, listen, accept, connect
- Sending and receiving bytes as UTF-8
- Background threads so the GUI stays responsive
- A queue to pass messages safely between threads
- One shared Tkinter layout for client and server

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
6. [Python Web Scraper](../06-python-web-scraper)
7. [OpenCV Practicals](../07-opencv-practicals)
8. [Selenium Automation](../08-selenium-automation)
9. **Python Chat App**
