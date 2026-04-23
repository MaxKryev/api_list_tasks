import asyncio

from fastapi import HTTPException

from schemas import TaskCreate, TaskResponse


class TaskService:
    def __init__(self):
        self._tasks: list[TaskResponse] = []
        self._next_id = 1
        self._lock = asyncio.Lock()

    async def create_task(self, data: TaskCreate) -> TaskResponse:
        new_task = TaskResponse(id=self._next_id, **data.model_dump())
        async with self._lock:
            self._tasks.append(new_task)
            self._next_id += 1
        return new_task

    async def get_all_tasks(self) -> list[TaskResponse]:
        async with self._lock:
            return list(self._tasks)

    async def get_task_by_id(self, task_id: int) -> TaskResponse:
        async with self._lock:
            task = next((t for t in self._tasks if t.id == task_id), None)

        if not task:
            raise HTTPException(
                status_code=404, detail=f"Задача с ID {task_id} не найдена"
            )
        return task
