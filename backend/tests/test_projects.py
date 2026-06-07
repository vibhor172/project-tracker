from httpx import AsyncClient


async def test_create_and_list_project(client: AsyncClient, auth_headers: dict[str, str]) -> None:
    res = await client.post(
        "/projects",
        json={"name": "My Project", "description": "desc"},
        headers=auth_headers,
    )
    assert res.status_code == 201
    body = res.json()
    assert body["name"] == "My Project"
    assert body["status"] == "active"

    listed = await client.get("/projects", headers=auth_headers)
    assert listed.status_code == 200
    data = listed.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


async def test_get_update_delete_project(
    client: AsyncClient, auth_headers: dict[str, str]
) -> None:
    created = await client.post("/projects", json={"name": "P"}, headers=auth_headers)
    pid = created.json()["id"]

    got = await client.get(f"/projects/{pid}", headers=auth_headers)
    assert got.status_code == 200

    updated = await client.patch(
        f"/projects/{pid}", json={"status": "archived"}, headers=auth_headers
    )
    assert updated.json()["status"] == "archived"

    deleted = await client.delete(f"/projects/{pid}", headers=auth_headers)
    assert deleted.status_code == 204

    missing = await client.get(f"/projects/{pid}", headers=auth_headers)
    assert missing.status_code == 404
    assert missing.json()["code"] == "project_not_found"


async def test_owner_isolation(client: AsyncClient) -> None:
    # User 1 creates a project.
    await client.post(
        "/auth/register",
        json={"email": "o1@example.com", "fullName": "O1", "password": "password123"},
    )
    t1 = (
        await client.post(
            "/auth/login", json={"email": "o1@example.com", "password": "password123"}
        )
    ).json()["accessToken"]
    created = await client.post(
        "/projects", json={"name": "Secret"}, headers={"Authorization": f"Bearer {t1}"}
    )
    pid = created.json()["id"]

    # User 2 cannot access it.
    await client.post(
        "/auth/register",
        json={"email": "o2@example.com", "fullName": "O2", "password": "password123"},
    )
    t2 = (
        await client.post(
            "/auth/login", json={"email": "o2@example.com", "password": "password123"}
        )
    ).json()["accessToken"]
    res = await client.get(f"/projects/{pid}", headers={"Authorization": f"Bearer {t2}"})
    assert res.status_code == 403
    assert res.json()["code"] == "not_project_owner"

    # And it doesn't appear in user 2's list.
    listed = await client.get("/projects", headers={"Authorization": f"Bearer {t2}"})
    assert listed.json()["total"] == 0


async def test_dashboard_summary(client: AsyncClient, auth_headers: dict[str, str]) -> None:
    for name, status in [("A", "active"), ("B", "active"), ("C", "archived")]:
        await client.post(
            "/projects", json={"name": name, "status": status}, headers=auth_headers
        )
    res = await client.get("/dashboard/summary", headers=auth_headers)
    assert res.status_code == 200
    data = res.json()
    assert data["totalProjects"] == 3
    assert data["activeProjects"] == 2
    assert data["archivedProjects"] == 1
    assert len(data["recentProjects"]) == 3
