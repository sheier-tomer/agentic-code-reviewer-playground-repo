import pytest
from httpx import AsyncClient
from src.main import app


@pytest.mark.asyncio
async def test_create_user():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/users/", json={
            "email": "newuser@example.com",
            "password": "password123",
            "name": "New User"
        })
        assert response.status_code == 200
        assert response.json()["email"] == "newuser@example.com"


@pytest.mark.asyncio
async def test_get_user():
    async with AsyncClient(app=app, base_url="http://test") as client:
        create_response = await client.post("/users/", json={
            "email": "getuser@example.com",
            "password": "password123"
        })
        user_id = create_response.json()["id"]
        response = await client.get(f"/users/{user_id}")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_list_users():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/users/")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_delete_user():
    async with AsyncClient(app=app, base_url="http://test") as client:
        create_response = await client.post("/users/", json={
            "email": "delete@example.com",
            "password": "password123"
        })
        user_id = create_response.json()["id"]
        response = await client.delete(f"/users/{user_id}")
        assert response.status_code == 200
