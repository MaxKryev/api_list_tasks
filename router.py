from fastapi import APIRouter, Depends

from schemas import TaskCreate, TaskResponse
from service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])

_task_service = TaskService()


async def get_task_service() -> TaskService:
    return _task_service


@router.post("", response_model=TaskResponse, status_code=201)
async def create_task(
    payload: TaskCreate, service: TaskService = Depends(get_task_service)
):
    return await service.create_task(payload)


@router.get("", response_model=list[TaskResponse])
async def get_all_tasks(service: TaskService = Depends(get_task_service)):
    return await service.get_all_tasks()


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task_by_id(
    task_id: int, service: TaskService = Depends(get_task_service)
):
    return await service.get_task_by_id(task_id)
