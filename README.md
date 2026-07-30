# Task Manager API

REST API для управления задачами, разработанный на **FastAPI** и **SQLAlchemy**.

---

## 🚀 Возможности
- Создание задач
- Получение списка задач (с пагинацией)
- Получение задачи по ID
- Обновление задач
- Удаление задач
- Поиск по названию или описанию
- Фильтрация по статусу (`todo`, `in_progress`, `done`)
- Фильтрация по приоритету (`low`, `medium`, `high`)

---

## 🛠 Стек технологий
- **FastAPI** — веб-фреймворк
- **SQLAlchemy** — ORM для работы с базой данных
- **SQLite** — база данных
- **Pydantic** — валидация данных

---

## 🏃 Запуск проекта

### 1. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 2. Запуск сервера
```bash
uvicorn app.main:app --reload
```

Сервер будет доступен по адресу:
```
http://127.0.0.1:8000
```

---

## 📖 Документация API
Автоматическая документация доступна по адресам:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---
## 📌 Примеры запросов

### Создание задачи
```bash
curl -X POST "http://127.0.0.1:8000/tasks/" \
-H "Content-Type: application/json" \
-d '{
  "title": "Купить продукты",
  "description": "Молоко, хлеб, яйца",
  "priority": "high",
  "status": "todo",
  "deadline": "2026-12-31T23:59:59"
}'
```

### Получение списка задач (с фильтрацией и пагинацией)
```bash
curl -X GET "http://127.0.0.1:8000/tasks/?status=todo&priority=high&skip=0&limit=5"
```

### Получение задачи по ID
```bash
curl -X GET "http://127.0.0.1:8000/tasks/1"
```

### Обновление задачи
```bash
curl -X PUT "http://127.0.0.1:8000/tasks/1" \
-H "Content-Type: application/json" \
-d '{
  "title": "Купить продукты (обновлено)",
  "status": "in_progress"
}'
```

### Удаление задачи
```bash
curl -X DELETE "http://127.0.0.1:8000/tasks/1"
```

---
