# Django REST Blog API

<p align="center"><img src="docs/slides/01.jpg" width="420" alt="Django REST Blog API cover slide"></p>

A blog-post REST API built with Django and Django REST Framework: login, per-user ownership, search, date filters, ordering and pagination.

Part 5 of 9 in my **Python Series**.

## How to run

```bash
cd blog
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Log in at http://127.0.0.1:8000/api-auth/login/, then open http://127.0.0.1:8000/api/posts/.

For anything beyond local testing, set a `DJANGO_SECRET_KEY` environment variable.

The original assignment notes are in [NOTES.md](NOTES.md).

## What I learned

- Models, serializers and ViewSets in DRF
- Session login with the browsable API
- Object-level permissions (`IsOwner`)
- Filtering, searching, ordering and pagination
- Each user only ever sees their own posts

## Slides

<p>
<img src="docs/slides/02.jpg" width="240" alt="Slide 2">
<img src="docs/slides/03.jpg" width="240" alt="Slide 3">
<img src="docs/slides/04.jpg" width="240" alt="Slide 4">
<img src="docs/slides/05.jpg" width="240" alt="Slide 5">
</p>

## The Python Series

1. [Python Basics](../01-python-basics)
2. [Tkinter Calculator](../02-tkinter-calculator)
3. [Python + PostgreSQL](../03-python-postgresql)
4. [Flask Registration Form](../04-flask-registration-form)
5. **Django REST Blog API**
6. [Python Web Scraper](../06-python-web-scraper)
7. [OpenCV Practicals](../07-opencv-practicals)
8. [Selenium Automation](../08-selenium-automation)
9. [Python Chat App](../09-python-chat-app)
