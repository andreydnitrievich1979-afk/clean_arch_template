# Установка зависимостей
install:
	pip install fastapi uvicorn

# Запуск приложения в режиме разработки
dev:
	uvicorn src.api.main:app --reload

# Очистка проекта от кэша Python
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +