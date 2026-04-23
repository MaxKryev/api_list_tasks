from typing import AsyncGenerator

import pytest
from httpx import ASGITransport, AsyncClient

from main import app
from router import get_task_service
from service import TaskService


@pytest.fixture
def get_service() -> TaskService:
    return TaskService()


@pytest.fixture
def test_app(get_service: TaskService):
    app.dependency_overrides[get_task_service] = lambda: get_service
    yield app
    app.dependency_overrides.clear()


@pytest.fixture
async def client(test_app) -> AsyncGenerator[AsyncClient, None]:
    async with AsyncClient(
        transport=ASGITransport(app=test_app), base_url="http://test"
    ) as ac:
        yield ac
