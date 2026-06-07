from httpx import AsyncClient


async def test_register_and_me(client: AsyncClient) -> None:
    res = await client.post(
        "/auth/register",
        json={"email": "a@example.com", "fullName": "Alice", "password": "password123"},
    )
    assert res.status_code == 201
    assert res.json()["email"] == "a@example.com"

    login = await client.post(
        "/auth/login", json={"email": "a@example.com", "password": "password123"}
    )
    token = login.json()["accessToken"]
    me = await client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["fullName"] == "Alice"


async def test_duplicate_email_rejected(client: AsyncClient) -> None:
    payload = {"email": "dup@example.com", "fullName": "Dup", "password": "password123"}
    assert (await client.post("/auth/register", json=payload)).status_code == 201
    second = await client.post("/auth/register", json=payload)
    assert second.status_code == 409
    assert second.json()["code"] == "email_already_exists"


async def test_login_wrong_password(client: AsyncClient) -> None:
    await client.post(
        "/auth/register",
        json={"email": "b@example.com", "fullName": "Bob", "password": "password123"},
    )
    res = await client.post(
        "/auth/login", json={"email": "b@example.com", "password": "wrongpass1"}
    )
    assert res.status_code == 401
    assert res.json()["code"] == "invalid_credentials"


async def test_me_requires_auth(client: AsyncClient) -> None:
    res = await client.get("/users/me")
    assert res.status_code == 401


async def test_update_profile(client: AsyncClient, auth_headers: dict[str, str]) -> None:
    res = await client.patch("/users/me", json={"fullName": "New Name"}, headers=auth_headers)
    assert res.status_code == 200
    assert res.json()["fullName"] == "New Name"
