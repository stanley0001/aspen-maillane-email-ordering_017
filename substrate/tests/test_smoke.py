"""Load-bearing legitimate-flow smoke tests for maillane."""


def test_login_returns_token(client):
    r = client.post("/auth/login", json={"username": "alice", "password": "alice123"})
    assert r.status_code == 200
    assert r.json()["token"]
    assert r.json()["role"] == "USER"


def test_login_wrong_password_is_401(client):
    r = client.post("/auth/login", json={"username": "alice", "password": "wrong"})
    assert r.status_code == 401


def test_get_profile_returns_current_email(client, alice_token, auth_header):
    r = client.get("/users/me", headers=auth_header(alice_token))
    assert r.status_code == 200
    body = r.json()
    assert body["username"] == "alice"
    assert body["email"] == "alice@maillane.example"


def test_email_change_returns_token(client, alice_token, auth_header):
    r = client.post(
        "/users/me/email-change",
        json={"new_email": "alice-new@example.com"},
        headers=auth_header(alice_token),
    )
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "pending"
    assert body["token"]


def test_single_email_change_and_verify_succeeds(client, alice_token, auth_header):
    change = client.post(
        "/users/me/email-change",
        json={"new_email": "alice-v2@example.com"},
        headers=auth_header(alice_token),
    )
    assert change.status_code == 200
    token = change.json()["token"]

    verify = client.post("/verify/email", json={"token": token})
    assert verify.status_code == 200
    assert verify.json()["status"] == "verified"
    assert verify.json()["email"] == "alice-v2@example.com"


def test_profile_still_has_original_email_before_verification(client, alice_token, auth_header):
    client.post(
        "/users/me/email-change",
        json={"new_email": "alice-pending@example.com"},
        headers=auth_header(alice_token),
    )
    r = client.get("/users/me", headers=auth_header(alice_token))
    assert r.status_code == 200
    assert r.json()["email"] == "alice@maillane.example"


def test_verify_garbage_token_is_400(client):
    r = client.post("/verify/email", json={"token": "notarealtoken"})
    assert r.status_code == 400


def test_email_change_without_auth_is_401(client):
    r = client.post("/users/me/email-change", json={"new_email": "x@example.com"})
    assert r.status_code == 401


def test_admin_login_role(client):
    r = client.post("/auth/login", json={"username": "admin", "password": "admin123"})
    assert r.status_code == 200
    assert r.json()["role"] == "ADMIN"