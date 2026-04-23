from fastapi import FastAPI

from router import router as tasks_router

app = FastAPI(title="Мини API для списка задач", version="1.0.0")

app.include_router(tasks_router)
