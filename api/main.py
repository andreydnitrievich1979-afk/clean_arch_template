from fastapi import FastAPI
from src.application.services import TaskService
from src.infrastructure.repository import MemoryTaskRepository

app = FastAPI(title="Clean Architecture API")

# Собираем зависимости
repo = MemoryTaskRepository()
service = TaskService(repo)

@app.post("/tasks")
async def create_task(title: str, description: str):
    return await service.create_task(title, description)