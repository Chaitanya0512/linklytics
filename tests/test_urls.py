
def test_create_short_url(client):
    response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://www.google.com"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["original_url"] == "https://www.google.com/"
    assert len(data["short_code"]) == 6
    assert "id" in data
    assert "created_at" in data

def test_list_urls(client):
    # Create a URL first
    client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://www.github.com"
        }
    )

    # Retrieve all URLs
    response = client.get("/api/v1/urls/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["original_url"] == "https://www.github.com/"

def test_redirect_url(client):
    # Create a short URL
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://www.github.com"
        }
    )

    short_code = create_response.json()["short_code"]

    # Follow the short URL without automatically following redirects
    response = client.get(
        f"/{short_code}",
        follow_redirects=False
    )

    assert response.status_code == 302
    assert response.headers["location"] == "https://www.github.com/"

def test_redirect_records_click(client, db):
    # Create a short URL
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://www.github.com"
        }
    )

    short_code = create_response.json()["short_code"]

    # Visit the short URL three times
    for _ in range(3):
        client.get(
            f"/{short_code}",
            follow_redirects=False
        )

    # Retrieve the URL from the database
    from app.services.url_service import get_url_by_code
    from app.services.analytics_service import get_total_clicks

    url = get_url_by_code(db, short_code)

    total_clicks = get_total_clicks(db, url.id)

    assert total_clicks == 3
def test_delete_url(client):
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://www.google.com"
        }
    )

    short_code = create_response.json()["short_code"]

    response = client.delete(
        f"/api/v1/urls/{short_code}"
    )

    assert response.status_code == 200
    assert response.json()["message"] == "URL deleted successfully"

    list_response = client.get("/api/v1/urls/")

    assert list_response.status_code == 200
    assert len(list_response.json()) == 0

def test_delete_url_removes_clicks(client, db):
    from app.models.click import Click
    from app.services.url_service import get_url_by_code

    # Create a short URL
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://www.google.com"
        }
    )

    short_code = create_response.json()["short_code"]

    # Generate three clicks
    for _ in range(3):
        client.get(
            f"/{short_code}",
            follow_redirects=False
        )

    # Get URL ID and verify clicks exist
    url = get_url_by_code(db, short_code)

    clicks_before = (
        db.query(Click)
        .filter(Click.url_id == url.id)
        .count()
    )

    assert clicks_before == 3

    # Delete the URL
    response = client.delete(
        f"/api/v1/urls/{short_code}"
    )

    assert response.status_code == 200

    # Verify associated clicks are deleted
    clicks_after = (
        db.query(Click)
        .filter(Click.url_id == url.id)
        .count()
    )

    assert clicks_after == 0

def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_redirect_url_not_found(client):
    response = client.get(
        "/invalid123",
        follow_redirects=False
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Short URL not found"
    }


def test_delete_url_not_found(client):
    response = client.delete(
        "/api/v1/urls/invalid123"
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Short URL not found"
    }
