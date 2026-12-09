def test_total_clicks(client):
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

    # Request analytics
    response = client.get(
        f"/api/v1/urls/{short_code}/stats"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["short_code"] == short_code
    assert data["total_clicks"] == 3

def test_daily_clicks(client):
    # Create a short URL
    create_response = client.post(
        "/api/v1/urls/",
        json={
            "original_url": "https://www.github.com"
        }
    )

    short_code = create_response.json()["short_code"]

    # Generate three clicks
    for _ in range(3):
        client.get(
            f"/{short_code}",
            follow_redirects=False
        )

    # Request analytics
    response = client.get(
        f"/api/v1/urls/{short_code}/stats"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data["daily_clicks"]) == 1
    assert data["daily_clicks"][0]["clicks"] == 3

def test_analytics_url_not_found(client):
    response = client.get(
        "/api/v1/urls/invalid123/stats"
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Short URL not found"
    }

