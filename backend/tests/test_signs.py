def test_create_sign(client):
    response = client.post(
        "/api/v1/signs",
        json={
            "concept": "HELLO",
            "malayalam_text": "നമസ്കാരം",
            "english_gloss": "HELLO",
            "video_path": "assets/isl_videos/hello.mp4",
            "category": "Greetings",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] == 1
    assert data["concept"] == "HELLO"
    assert data["is_verified"] is False


def test_get_all_signs(client):
    client.post(
        "/api/v1/signs",
        json={
            "concept": "HELLO",
            "malayalam_text": "നമസ്കാരം",
            "english_gloss": "HELLO",
        },
    )

    response = client.get("/api/v1/signs")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_sign_by_id(client):
    client.post(
        "/api/v1/signs",
        json={
            "concept": "HELLO",
            "malayalam_text": "നമസ്കാരം",
            "english_gloss": "HELLO",
        },
    )

    response = client.get("/api/v1/signs/1")

    assert response.status_code == 200
    assert response.json()["concept"] == "HELLO"


def test_get_missing_sign(client):
    response = client.get("/api/v1/signs/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Sign not found"


def test_create_sign_validation(client):
    response = client.post(
        "/api/v1/signs",
        json={
            "concept": "",
            "malayalam_text": "നമസ്കാരം",
            "english_gloss": "HELLO",
        },
    )

    assert response.status_code == 422