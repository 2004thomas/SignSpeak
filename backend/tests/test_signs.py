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

def test_update_sign(client):
    create_response = client.post(
        "/api/v1/signs",
        json={
            "concept": "HELLO",
            "malayalam_text": "നമസ്കാരം",
            "english_gloss": "HELLO",
            "category": "Greetings",
        },
    )

    sign_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/signs/{sign_id}",
        json={"concept": "GOOD MORNING"},
    )

    assert response.status_code == 200
    assert response.json()["concept"] == "GOOD MORNING"
    assert response.json()["malayalam_text"] == "നമസ്കാരം"
    assert response.json()["is_verified"] is False


def test_update_missing_sign(client):
    response = client.patch(
        "/api/v1/signs/999",
        json={"concept": "HELLO"},
    )

    assert response.status_code == 404


def test_update_sign_with_empty_payload(client):
    response = client.patch(
        "/api/v1/signs/1",
        json={},
    )

    assert response.status_code == 422


def test_update_sign_cannot_set_verified_status(client):
    response = client.patch(
        "/api/v1/signs/1",
        json={"is_verified": True},
    )

    assert response.status_code == 422

def test_update_sign_rejects_verification_field_with_valid_data(client):
    create_response = client.post(
        "/api/v1/signs",
        json={
            "concept": "HELLO",
            "malayalam_text": "നമസ്കാരം",
            "english_gloss": "HELLO",
        },
    )

    sign_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/signs/{sign_id}",
        json={
            "concept": "GOOD MORNING",
            "is_verified": True,
        },
    )

    assert response.status_code == 422

    get_response = client.get(f"/api/v1/signs/{sign_id}")

    assert get_response.json()["concept"] == "HELLO"
    assert get_response.json()["is_verified"] is False

def test_delete_sign(client):
    create_response = client.post(
        "/api/v1/signs",
        json={
            "concept": "HELLO",
            "malayalam_text": "നമസ്കാരം",
            "english_gloss": "HELLO",
        },
    )

    sign_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/signs/{sign_id}")

    assert response.status_code == 204

    get_response = client.get(f"/api/v1/signs/{sign_id}")

    assert get_response.status_code == 404


def test_delete_missing_sign(client):
    response = client.delete("/api/v1/signs/999")

    assert response.status_code == 404