# Linklytics – URL Shortener & Analytics Platform

![Python](https://img.shields.io/badge/Python-3.x-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-red)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED)
![Alembic](https://img.shields.io/badge/Migrations-Alembic-blue)
![Tests](https://img.shields.io/badge/Tests-12%20Passed-success)
![Coverage](https://img.shields.io/badge/Coverage-93%25-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0.0-orange)

Linklytics is a backend-focused URL shortening and analytics platform built using Python, FastAPI, and PostgreSQL.

It allows users to convert long URLs into short, shareable links and track their usage through click analytics. The application provides RESTful APIs for URL management, redirection, and analytics.

---

## Live Deployment

**Base URL:** https://linklytics-api-64t2.onrender.com

**API Documentation:** https://linklytics-api-64t2.onrender.com/docs

**Health Check:** https://linklytics-api-64t2.onrender.com/health

---

## Features

- **URL Shortening:** Generate unique, six-character short codes for long URLs.
- **URL Redirection:** Redirect users to their original destination using short links.
- **Click Tracking:** Record every redirect with its timestamp and optional referrer.
- **Click Analytics:** View total clicks and daily click statistics for each short URL.
- **URL Management:** Create, list, and delete shortened URLs.
- **Input Validation:** Validate submitted URLs using Pydantic.
- **Error Handling:** Handle invalid URLs and non-existent short codes.
- **Database Migrations:** Manage database schema changes using Alembic.
- **Containerization:** Package and run the application and database using Docker Compose.
- **Automated Testing:** Test API endpoints and business logic using Pytest.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Validation | Pydantic |
| Database Driver | Psycopg2 |
| ASGI Server | Uvicorn |
| Configuration | Pydantic Settings, python-dotenv |
| Containerization | Docker, Docker Compose |
| Testing | Pytest, HTTPX, pytest-cov |
| API Documentation | Swagger UI / OpenAPI |
| Version Control | Git, GitHub |

---

## System Architecture

Linklytics follows a layered architecture that separates API handling, business logic, data validation, and database operations.

### Architecture Diagram

```mermaid
flowchart TD
    A[Client / Swagger UI] --> B[FastAPI Application]

    B --> C[API Routes]

    C --> D[URL Service]
    C --> E[Analytics Service]

    D --> F[Short Code Generator]
    D --> G[SQLAlchemy ORM]
    E --> G

    G --> H[(PostgreSQL Database)]

    H --> I[URLs Table]
    H --> J[Clicks Table]

    K[Alembic] --> H

    L[Docker Compose] --> B
    L --> H
```

### Architecture Components

| Component | Responsibility |
|---|---|
| FastAPI | Handles HTTP requests and API responses |
| Routes | Defines URL, redirect, and analytics endpoints |
| Schemas | Validates incoming data and structures API responses |
| Services | Implements URL management and analytics business logic |
| Models | Defines database tables and relationships |
| SQLAlchemy | Handles ORM operations and database communication |
| PostgreSQL | Stores URLs and click activity |
| Alembic | Manages version-controlled database migrations |
| Utilities | Generates unique short codes |
| Core | Manages application configuration and database connections |
| Docker Compose | Manages application and database containers |

---

## Project Structure

```text
linklytics/
│
├── app/
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── url.py
│   │   └── click.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── urls.py
│   │   ├── redirect.py
│   │   └── analytics.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── url.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── url_service.py
│   │   └── analytics_service.py
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── short_code.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── migrations/
│   ├── versions/
│   │   └── 1510cf0f23e8_create_urls_and_clicks_tables.py
│   ├── env.py
│   ├── script.py.mako
│   └── README
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_urls.py
│   └── test_analytics.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── alembic.ini
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

---

## Database Design

Linklytics uses PostgreSQL with two primary tables.

### 1. URLs Table

Stores the original URLs and their corresponding short codes.

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| original_url | Text | Original destination URL |
| short_code | String(10) | Unique short code |
| created_at | DateTime | URL creation timestamp |

### 2. Clicks Table

Stores click activity associated with shortened URLs.

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| url_id | Integer | Foreign key referencing URLs |
| clicked_at | DateTime | Click timestamp |
| referrer | Text | Optional referring URL |

### Entity Relationship Diagram

```mermaid
erDiagram
    URL ||--o{ CLICK : records

    URL {
        int id PK
        string original_url
        string short_code UK
        datetime created_at
    }

    CLICK {
        int id PK
        int url_id FK
        datetime clicked_at
        string referrer
    }
```

**Relationship:** One URL can have multiple click records (one-to-many).

When a URL is deleted, its associated click records are also deleted through cascading deletion.

---

## API Documentation

The application exposes the following REST API endpoints.

Base URL:

```text
http://127.0.0.1:8000
```

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/urls/` | Create a shortened URL |
| GET | `/api/v1/urls/` | Retrieve all shortened URLs |
| GET | `/api/v1/urls/{code}/stats` | Retrieve URL analytics |
| DELETE | `/api/v1/urls/{code}` | Delete a shortened URL |
| GET | `/{code}` | Redirect to the original URL |
| GET | `/health` | Check application health |

### 1. Create Short URL

**Endpoint:**

```http
POST /api/v1/urls/
```

**Request Body:**

```json
{
    "original_url": "https://www.example.com/articles/python"
}
```

**Successful Response:**

HTTP `201 Created`

```json
{
    "id": 1,
    "original_url": "https://www.example.com/articles/python",
    "short_code": "aB12xZ",
    "created_at": "2026-12-09T10:30:00"
}
```

### 2. Retrieve All URLs

**Endpoint:**

```http
GET /api/v1/urls/
```

Returns a list of shortened URLs.

### 3. Redirect to Original URL

**Endpoint:**

```http
GET /{code}
```

Example:

```http
GET /aB12xZ
```

Redirects the client to the original destination using HTTP `302 Found`.

Each successful redirect is recorded in the clicks table.

### 4. Retrieve URL Analytics

**Endpoint:**

```http
GET /api/v1/urls/{code}/stats
```

Example:

```http
GET /api/v1/urls/aB12xZ/stats
```

**Example Response:**

```json
{
    "short_code": "aB12xZ",
    "original_url": "https://www.example.com/articles/python",
    "total_clicks": 5,
    "daily_clicks": [
        {
            "date": "2026-12-08",
            "clicks": 2
        },
        {
            "date": "2026-12-09",
            "clicks": 3
        }
    ]
}
```

### 5. Delete Short URL

**Endpoint:**

```http
DELETE /api/v1/urls/{code}
```

**Successful Response:**

```json
{
    "message": "URL deleted successfully",
    "short_code": "aB12xZ"
}
```

Associated click records are deleted as well.

### 6. Health Check

**Endpoint:**

```http
GET /health
```

**Response:**

```json
{
    "status": "healthy"
}
```

---

## Installation and Setup

Linklytics can be run using Docker Compose or a local Python environment.

### Prerequisites

- Git
- Docker Engine
- Docker Compose

For local development, Python 3.12+ and PostgreSQL are also required.

### 1. Clone the Repository

```bash
git clone https://github.com/Chaitanya0512/linklytics.git

cd linklytics
```

### 2. Configure Environment Variables

Create your environment file:

```bash
cp .env.example .env
```

Update `.env` with your own database credentials.

The Docker Compose configuration uses the following environment variables:

```env
POSTGRES_USER=linklytics_user
POSTGRES_PASSWORD=your_strong_password
POSTGRES_DB=linklytics_db

DATABASE_URL=postgresql+psycopg2://linklytics_user:your_strong_password@db:5432/linklytics_db
TEST_DATABASE_URL=postgresql+psycopg2://linklytics_user:your_strong_password@localhost:5433/linklytics_test
```

Replace the placeholder password consistently in the database configuration.

Never commit your `.env` file to GitHub.

### 3. Build and Start Containers

Build the application image and start the application and database:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f api
```

### 4. Run Database Migrations

Apply the available Alembic migrations:

```bash
docker compose exec api alembic upgrade head
```

This creates the required database tables for a fresh database.

Check the current migration revision:

```bash
docker compose exec api alembic current
```

### 5. Access the Application

The application will be available at:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

OpenAPI documentation:

```text
http://127.0.0.1:8000/openapi.json
```

### 6. Stop Containers

```bash
docker compose down
```

The PostgreSQL data is stored in a Docker named volume and is preserved when containers are stopped using this command.

---

## Database Migrations with Alembic

Linklytics uses Alembic to manage database schema changes.

Alembic tracks database changes through migration files, allowing schema updates to be applied in a controlled and versioned manner.

### Check Current Migration

```bash
alembic current
```

### View Migration History

```bash
alembic history
```

### Generate a New Migration

After modifying SQLAlchemy models, generate a migration:

```bash
alembic revision --autogenerate -m "describe your changes"
```

### Apply Migrations

```bash
alembic upgrade head
```

### Roll Back One Migration

```bash
alembic downgrade -1
```

### Check for Model and Schema Differences

```bash
alembic check
```

**Important:** In the Docker setup, run Alembic commands inside the API container so it can resolve the PostgreSQL service hostname `db`.

When generating a migration inside the container, copy the generated migration file into the host project's `migrations/versions/` directory and commit it to version control.

For an existing database whose schema was created before Alembic was introduced, register the existing schema once using `alembic stamp head` after verifying that it matches the initial migration. Do not use this command as a replacement for applying migrations to a fresh database.

---

## Local Development Setup

To run the application without Docker:

### 1. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Ubuntu / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Create the development and test databases:

```sql
CREATE DATABASE linklytics_db;
CREATE DATABASE linklytics_test;
```

Configure `DATABASE_URL` and `TEST_DATABASE_URL` in `.env` using a PostgreSQL hostname reachable from your host machine, such as `localhost`.

### 4. Apply Migrations

```bash
alembic upgrade head
```

### 5. Start the Application

```bash
uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

---

## API Testing

Linklytics uses Pytest and HTTPX for automated testing.

A separate PostgreSQL test database is configured to isolate test data from the development database.

### Run All Tests

```bash
pytest -v
```

### Run Tests with Coverage

```bash
pytest -v --cov=app
```

### Generate HTML Coverage Report

```bash
pytest --cov=app --cov-report=html
```

Open the generated coverage report:

```text
htmlcov/index.html
```

### Test Results

The current test suite contains 12 passing tests.

| Metric | Result |
|---|---|
| Total Tests | 12 |
| Passed | 12 |
| Failed | 0 |
| Code Coverage | 93% |

---

## Future Improvements

Potential enhancements for future versions:

- User authentication and authorization.
- Custom short URL aliases.
- QR code generation.
- Advanced analytics with geographic and device information.
- Redis caching for frequently accessed URLs.
- Rate limiting and abuse prevention.
- Automated CI/CD using GitHub Actions.

---

## Version

**Linklytics v1.0.0**

Initial release featuring URL shortening, redirection, click tracking, analytics, Docker containerization, and database migrations.

---

## Author

**Chaitanya Vardhan Telukutla**

GitHub: [Chaitanya0512](https://github.com/Chaitanya0512)

---

*Built with Python, FastAPI, PostgreSQL, and Docker.*
