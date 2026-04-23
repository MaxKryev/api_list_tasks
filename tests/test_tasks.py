import pytest
from httpx import AsyncClient

from schemas import TaskStatus
from tests.conftest import get_service


@pytest.mark.asyncio
async def test_create_task(client: AsyncClient, get_service):
    payload = {"title": "Купить молоко", "description": "2 литра", "status": "new"}
    response = await client.post("/tasks", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Купить молоко"
    assert data["description"] == "2 литра"
    assert data["status"] == "new"
    assert get_service._next_id == 2


@pytest.mark.asyncio
async def test_get_all_tasks(client: AsyncClient):
    await client.post("/tasks", json={"title": "Задача 1", "status": "new"})
    await client.post("/tasks", json={"title": "Задача 2", "status": "in_progress"})

    response = await client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Задача 1"
    assert data[1]["status"] == "in_progress"


@pytest.mark.asyncio
async def test_get_task_by_id(client: AsyncClient):
    await client.post("/tasks", json={"title": "Тест задача", "status": "done"})

    response = await client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json()["title"] == "Тест задача"


@pytest.mark.asyncio
async def test_get_task_by_id_not_found(client: AsyncClient):
    response = await client.get("/tasks/100")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == f"Задача с ID 100 не найдена"


@pytest.mark.asyncio
async def test_create_task_validation_error(client: AsyncClient):
    response = await client.post("/tasks", json={"title": "", "status": "invalid"})
    assert response.status_code == 422
    assert "title" in str(response.json()["detail"])
