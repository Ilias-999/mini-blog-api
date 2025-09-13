# 📝 Mini Blog API — REST + SQL + TDD

A minimal JSON API to **publish posts**, **comment on them**, and **search posts by text**. Built with **Flask + SQLAlchemy + PostgreSQL**, tested with **pytest**, and deployed with **Docker Compose**.

## 🚀 Features
- CRUD operations on posts
- Add and read comments
- Search posts by text
- RESTful JSON responses
- Healthcheck endpoint
- Test-Driven Development (TDD) approach
- Optional JWT authentication (future)

## 🛠️ Tech Stack
- Flask (Python web framework)
- SQLAlchemy (ORM)
- PostgreSQL (database)
- Pytest (testing)
- Gunicorn (WSGI production server)
- Docker & Docker Compose (deployment)

## 📦 Installation & Usage

### Run with Docker
```
docker compose up --build
```
API → http://localhost:8000
DB → localhost:5432 (user: blog / pass: blog / db: blog)

Health check:
```
curl http://localhost:8000/health
# {"status":"ok"}
```

### Local Development
Requirements: Python 3.12+, PostgreSQL
```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export DATABASE_URL="postgresql+psycopg://blog:blog@localhost:5432/blog"
flask --app app run --debug
```

Or with Gunicorn:
```
gunicorn -b 0.0.0.0:8000 wsgi:app
```

## 🗄️ Data Model
```
posts (
  id uuid PRIMARY KEY,
  title text,
  body text,
  created_at timestamptz
)

comments (
  id uuid PRIMARY KEY,
  post_id uuid REFERENCES posts(id),
  text text,
  created_at timestamptz
)
```

## 🔗 API Endpoints
Posts
- POST /posts → {title, body} → 201
- GET /posts?search=term&offset=0&limit=20 → 200
- GET /posts/{id} → 200
- PATCH /posts/{id} → {title?, body?} → 200
- DELETE /posts/{id} → 204

Comments
- POST /posts/{id}/comments → {text} → 201
- GET /posts/{id}/comments → 200

Health
- GET /health → 200 {"status": "ok"}

## 🧪 Testing
Run tests with pytest (uses in-memory SQLite for speed):
```
pytest -q
pytest --cov=app --cov-report=term-missing
```

Example:
```
def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}
```

## 🐳 Docker Compose Overview
- db: PostgreSQL 16 (with healthcheck)
- api: Flask app served by Gunicorn
- Both containers share a bridge network (blog_net)
- API waits until DB is healthy before starting

## 📂 Project Structure
```
mini-blog-api/
├── app/
│   ├── __init__.py        # create_app(), db init
│   ├── models.py          # Post, Comment
│   ├── routes.py          # Blueprints
│   ├── services.py        # Business logic
│   └── repos.py           # Repository layer
├── tests/
│   ├── test_health.py
│   ├── test_posts.py
│   └── test_comments.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── wsgi.py
├── .gitignore
└── README.md
```

## 🧭 Roadmap
1. Implement Post + Comment models
2. Add /posts CRUD with tests
3. Add /posts/{id}/comments with tests
4. Implement search
5. Improve validation & error handling
6. Add JWT authentication for write operations
7. CI/CD with GitHub Actions

## 📜 License
MIT
