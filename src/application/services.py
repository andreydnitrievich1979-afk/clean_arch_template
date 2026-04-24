from src.domain.entities import Task

class TaskService:
    def __init__(self, repository):
        # Мы получаем репозиторий через конструктор (Dependency Injection)
        self.repository = repository

    async def create_task(self, title: str, description: str) -> Task:
        # Создаем бизнес-объект
        new_task = Task(id=None, title=title, description=description)
        # Сохраняем через репозиторий
        return await self.repository.add(new_task)