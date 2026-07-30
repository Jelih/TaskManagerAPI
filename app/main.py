from fastapi import FastAPI

from .database import Base, engine
from .routers.tasks import router as task_router

app = FastAPI(
    title="Task Manager API",
    description="""
## REST API для управления задачами

### Возможности

- Создание задач
- Просмотр списка задач
- Получение задачи по ID
- Обновление задач
- Удаление задач
- Поиск
- Фильтрация

Разработано на FastAPI + SQLAlchemy.
""",
    version="1.0.0",
    contact={
        "name": "Developer",
        "email": "developer@example.com",
    },
)

Base.metadata.create_all(bind=engine)

app.include_router(task_router)


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Task Manager API is running!"
    }