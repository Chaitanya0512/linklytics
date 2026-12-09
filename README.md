# Linklytics – URL Shortener & Analytics Platform

![Python](https://img.shields.io/badge/Python-3.x-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-red)
![Tests](https://img.shields.io/badge/Tests-12%20Passed-success)
![Coverage](https://img.shields.io/badge/Coverage-97%25-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0.0-orange)

Linklytics is a backend-focused URL shortening and analytics platform built using Python, FastAPI, and PostgreSQL.

It allows users to convert long URLs into short, shareable links and track their usage through click analytics. The application provides RESTful APIs for URL management, redirection, and analytics.

---

## Features

- **URL Shortening:** Generate unique, six-character short codes for long URLs.
- **URL Redirection:** Redirect users to their original destination using short links.
- **Click Tracking:** Record every redirect with its timestamp and optional referrer.
- **Click Analytics:** View total clicks and daily click statistics for each short URL.
- **URL Management:** Create, list, and delete shortened URLs.
- **Input Validation:** Validate submitted URLs using Pydantic.
- **Error Handling:** Handle invalid URLs and non-existent short codes.
- **Automated Testing:** Test API endpoints and business logic using Pytest.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Database Driver | Psycopg2 |
| ASGI Server | Uvicorn |
| Configuration | Pydantic Settings, python-dotenv |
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
| Utilities | Generates unique short codes |
| Core | Manages application configuration and database connections |

---

## Project Structure

```text
linklytics/
│
├── app/
│   ├── core/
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
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_urls.py
│   └── test_analytics.py
│
├── .env.example
├── .gitignore
├── create_tables.py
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

Follow these instructions to run Linklytics locally.

### Prerequisites

- Python 3.x
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Chaitanya0512/linklytics.git

cd linklytics
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a Virtual Environment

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

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE linklytics_db;
```

Create a database user and grant the necessary privileges, or use an existing PostgreSQL user.

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/linklytics_db
TEST_DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/linklytics_test
```

Replace the database username and password with your PostgreSQL credentials.

Never commit your `.env` file to GitHub.

### 6. Create Database Tables

Run:

```bash
python create_tables.py
```

This creates the required database tables using SQLAlchemy metadata.

### 7. Start the Application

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
| Code Coverage | 97% |

---

## Future Improvements

Potential enhancements for future versions:

- User authentication and authorization.
- Custom short URL aliases.
- QR code generation.
- Advanced analytics with geographic and device information.
- Redis caching for frequently accessed URLs.
- Rate limiting and abuse prevention.
- Docker and Docker Compose support.
- Automated CI/CD using GitHub Actions.
- Cloud deployment.

---

## Version

**Linklytics v1.0.0**

Initial release featuring URL shortening, redirection, click tracking, and analytics.

---

## Author

**Chaitanya Vardhan Telukutla**

GitHub: [Add your GitHub profile URL](https://github.com/Chaitanya0512)

---

*Built with Python, FastAPI, and PostgreSQL.*
