# Blog Post REST API — Deen Bandhu Singh

A RESTful API for a Blog Post management system, built with Django 6.0.1 and
Django REST Framework. Supports CRUD operations, session-based authentication,
per-user post ownership, filtering by creation date, searching by title/content,
ordering by id, and pagination (5 posts per page).

## Requirements

- Python 3.12+ (Django 6.0.1 requires Python 3.12 or newer)
- pip

## Setup

```bash
cd blog
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # create a user to log in and test with
python manage.py runserver
```

The API is then available at `http://127.0.0.1:8000/api/posts/`.

## Authentication

The project uses DRF's session authentication together with the browsable
API. Log in at:

```
http://127.0.0.1:8000/api-auth/login/
```

Once logged in (via the browsable API or the Django admin at `/admin/`),
your session cookie authenticates subsequent requests to `/api/posts/`.
Unauthenticated requests receive `403 Forbidden`.

## Endpoints

| Method | URL                    | Description                          |
|--------|------------------------|---------------------------------------|
| GET    | `/api/posts/`          | List the current user's posts (paginated) |
| POST   | `/api/posts/`          | Create a new post (author = current user) |
| GET    | `/api/posts/{id}/`     | Retrieve one of the current user's posts |
| PUT    | `/api/posts/{id}/`     | Fully update one of the current user's posts |
| PATCH  | `/api/posts/{id}/`     | Partially update one of the current user's posts |
| DELETE | `/api/posts/{id}/`     | Delete one of the current user's posts |

A user can only see, update, or delete posts they created; requests for
another user's post return `404 Not Found`.

### Filtering

Filter by creation date:

```
GET /api/posts/?created_at=2026-09-19
GET /api/posts/?created_at_after=2026-09-01&created_at_before=2026-09-30
```

### Searching

Search across title and content:

```
GET /api/posts/?search=django
```

### Ordering

Order by id (ascending or descending):

```
GET /api/posts/?ordering=id
GET /api/posts/?ordering=-id
```

### Pagination

Results are paginated 5 per page:

```json
{
    "count": 12,
    "next": "http://127.0.0.1:8000/api/posts/?page=2",
    "previous": null,
    "results": [ ... ]
}
```

## Project Structure

```
DjangoRestAPI-DeenBandhuSingh/
├── blog/
│   ├── blog/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── helloworld/
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── permissions.py
│   │   ├── filters.py
│   │   ├── urls.py
│   │   └── tests.py
│   ├── manage.py
│   ├── db.sqlite3
│   └── requirements.txt
└── README.md
```

## Running Tests

```bash
cd blog
python manage.py test helloworld
```

10 tests cover authentication, per-user post scoping, create/update/delete,
search, ordering, and pagination — all passing.
