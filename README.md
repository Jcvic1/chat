# Chat Application

A modern chat application built with FastAPI backend and React frontend(BONUS), using PostgreSQL database, and Docker containerization.

## Features

### Backend
- **FastAPI** with async support and automatic OpenAPI documentation
- **PostgreSQL** database with SQLAlchemy ORM
- **Alembic** for database migrations
- **Pydantic** schemas with comprehensive validation
- **Repository pattern** for data access layer
- **Service layer** for business logic separation
- **Logging** with configurable levels
- **Unit and integration tests** with pytest
- **Docker** containerization with multi-stage builds
- **Makefile** for common development tasks

### Frontend
- **React** with TypeScript for type safety
- **Vite** for fast development and building
- **Tailwind CSS** with shadcn/ui components
- **Light/Dark mode** toggle
- **Responsive design** for all screen sizes
- **Chat management** (create, delete, view)
- **Character count validation** for inputs
- **Loading states** and error handling

## API Endpoints

### Chats
- **POST** `/api/v1/chats/` - Create a new chat
  - Request body: `{ "title": "string" }`
  - Validation: 1-200 characters, trimmed

- **GET** `/api/v1/chats/` - List all chats
  - Returns: Array of chats with metadata

- **GET** `/api/v1/chats/{id}` - Get chat with messages
  - Query params: `limit` (default: 20, max: 100)
  - Returns: Chat object with messages array (sorted by `created_at`)

- **DELETE** `/api/v1/chats/{id}` - Delete chat with all messages
  - Returns: 204 No Content
  - Cascade deletion of all associated messages

### Messages
- **POST** `/api/v1/chats/{id}/messages/` - Send message to chat
  - Request body: `{ "text": "string" }`
  - Validation: 1-5000 characters
  - Returns: Created message object

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Git

### Running with Docker Compose

1. **Clone the repository:**
```bash
git clone <repository-url>
cd chat
```

2. **Set up environment variables(optional):**
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

3. **Start the application:**
```bash
docker-compose up --build
```

4. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - PostgreSQL: localhost:5432

### Stopping the application
```bash
docker-compose down
```

To remove volumes (deletes database data):
```bash
docker-compose down -v
```

## Development

### Backend Development

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create and activate virtual environment:**
```bash
python -m venv venv
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up database:**
```bash
# Run migrations
alembic upgrade head

# Initialize with test data (optional)
make init-db
```

5. **Start development server:**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Start development server:**
```bash
npm run dev
```

## Database Migrations

### Create new migration:
```bash
cd backend
alembic revision --autogenerate -m "Migration description"
```

### Apply migrations:
```bash
alembic upgrade head
```

### Rollback migration:
```bash
alembic downgrade -1
```

## Testing

### Run backend tests:
```bash
cd backend
pytest tests/ -v
```

### Run specific test file:
```bash
pytest tests/unit/test_services.py -v
```

### Run tests with coverage:
```bash
pytest tests/ --cov=app --cov-report=html
```

### Run frontend tests:
```bash
cd frontend
npm test
```

## Makefile Commands

The project includes a comprehensive Makefile for common tasks:

### Backend
- `make backend-install` - Install backend dependencies
- `make backend-dev` - Start backend development server
- `make backend-test` - Run backend tests
- `make backend-lint` - Run linters (flake8, mypy, bandit)
- `make backend-format` - Format code with Black and isort
- `make backend-clean` - Clean temporary files

### Frontend
- `make frontend-install` - Install frontend dependencies
- `make frontend-dev` - Start frontend development server

### Docker & Database
- `make docker-build` - Build Docker images
- `make docker-up` - Start Docker containers
- `make docker-down` - Stop Docker containers
- `make migrate` - Run database migrations
- `make init-db` - Initialize database with test data
- `make reset-db` - Reset database (⚠️ deletes all data)


## Environment Variables

### Backend (.env)
```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/chat_db

# Application
LOG_LEVEL=INFO
APP_ENV=development

# Security
SECRET_KEY=your-secret-key-here
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:3000/api/v1
VITE_APP_NAME=Chat App
```

## API Usage Examples

### Create a chat
```bash
curl -X POST "http://localhost:8000/api/v1/chats/" \
  -H "Content-Type: application/json" \
  -d '{"title": "Team Discussion"}'
```

### Send a message
```bash
curl -X POST "http://localhost:8000/api/v1/chats/1/messages/" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello everyone!"}'
```

### Get chat with messages
```bash
curl "http://localhost:8000/api/v1/chats/1?limit=50"
```

### List all chats
```bash
curl "http://localhost:8000/api/v1/chats/"
```

### Delete a chat
```bash
curl -X DELETE "http://localhost:8000/api/v1/chats/1"
```

## Design Patterns

### Repository Pattern
The application uses the Repository pattern to separate data access logic from business logic:
- `BaseRepository` - Generic base class with common CRUD operations
- `ChatRepository` - Chat-specific data access methods
- `MessageRepository` - Message-specific data access methods

### Service Layer
Business logic is encapsulated in service classes:
- `ChatService` - Handles chat-related business logic
- `MessageService` - Handles message-related business logic

### Dependency Injection
FastAPI's dependency injection system is used extensively for:
- Database session management
- Repository instantiation
- Service layer access
- Authentication (extensible)

## Error Handling

The application includes comprehensive error handling:

### HTTP Status Codes
- `200` - Success
- `201` - Created
- `204` - No Content
- `400` - Bad Request (validation errors)
- `404` - Not Found (resource not found)
- `422` - Unprocessable Entity (input validation)
- `500` - Internal Server Error

### Custom Exceptions
- `NotFoundException` - Resource not found
- `ValidationException` - Input validation failed
- `BusinessLogicException` - Business rule violation

## Logging

Structured logging is implemented using loguru's logging module:
- Console output in development
- File logging in production
- Configurable log levels (DEBUG, INFO, WARNING, ERROR)
- JSON format for production logging

## Monitoring

### Health Check
```bash
curl "http://localhost:8000/health"
```

### Code Style
- Backend: Follow PEP 8, use Black for formatting
- Frontend: Use ESLint and Prettier
- Type hints: Required for all Python functions
- TypeScript: Strict mode enabled

---

# Приложение для чата

Современное приложение для чатов с бэкендом на FastAPI и фронтендом на React(БОНУС), использующее базу данных PostgreSQL и контейнеризацию Docker.

## Возможности

### Бэкенд
- **FastAPI** с поддержкой async и автоматической документацией OpenAPI
- **PostgreSQL** база данных с SQLAlchemy ORM
- **Alembic** для миграций базы данных
- **Pydantic** схемы с комплексной валидацией
- **Паттерн Repository** для слоя доступа к данным
- **Сервисный слой** для разделения бизнес-логики
- **Логирование** с настраиваемыми уровнями
- **Модульные и интеграционные тесты** с pytest
- **Docker** контейнеризация с многоэтапной сборкой
- **Makefile** для общих задач разработки

### Фронтенд
- **React** с TypeScript для типобезопасности
- **Vite** для быстрой разработки и сборки
- **Tailwind CSS** с компонентами shadcn/ui
- **Переключение светлой/темной темы**
- **Адаптивный дизайн** для всех размеров экрана
- **Управление чатами** (создание, удаление, просмотр)
- **Валидация количества символов** для ввода
- **Состояния загрузки** и обработка ошибок

## API Эндпоинты

### Чаты
- **POST** `/api/v1/chats/` - Создать новый чат
  - Тело запроса: `{ "title": "string" }`
  - Валидация: 1-200 символов, обрезка пробелов

- **GET** `/api/v1/chats/` - Список всех чатов
  - Возвращает: Массив чатов с метаданными

- **GET** `/api/v1/chats/{id}` - Получить чат с сообщениями
  - Параметры запроса: `limit` (по умолчанию: 20, максимум: 100)
  - Возвращает: Объект чата с массивом сообщений (отсортировано по `created_at`)

- **DELETE** `/api/v1/chats/{id}` - Удалить чат со всеми сообщениями
  - Возвращает: 204 No Content
  - Каскадное удаление всех связанных сообщений

### Сообщения
- **POST** `/api/v1/chats/{id}/messages/` - Отправить сообщение в чат
  - Тело запроса: `{ "text": "string" }`
  - Валидация: 1-5000 символов
  - Возвращает: Созданный объект сообщения

## Быстрый старт

### Предварительные требования
- Docker и Docker Compose
- Git

### Запуск с помощью Docker Compose

1. **Клонируйте репозиторий:**
```bash
git clone <url-репозитория>
cd chat
```

2. **Настройте переменные окружения(необязательно):**
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

3. **Запустите приложение:**
```bash
docker-compose up --build
```

4. **Откройте приложение:**
   - Фронтенд: http://localhost:3000
   - Бэкенд API: http://localhost:8000
   - Документация API: http://localhost:8000/docs
   - PostgreSQL: localhost:5432

### Остановка приложения
```bash
docker-compose down
```

Для удаления томов (удаляет данные базы данных):
```bash
docker-compose down -v
```

## Разработка

### Разработка бэкенда

1. **Перейдите в директорию бэкенда:**
```bash
cd backend
```

2. **Создайте и активируйте виртуальное окружение:**
```bash
python -m venv venv
# На macOS/Linux:
source venv/bin/activate
# На Windows:
venv\Scripts\activate
```

3. **Установите зависимости:**
```bash
pip install -r requirements.txt
```

4. **Настройте базу данных:**
```bash
# Выполните миграции
alembic upgrade head

# Инициализируйте тестовыми данными (опционально)
make init-db
```

5. **Запустите сервер разработки:**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Разработка фронтенда

1. **Перейдите в директорию фронтенда:**
```bash
cd frontend
```

2. **Установите зависимости:**
```bash
npm install
```

3. **Запустите сервер разработки:**
```bash
npm run dev
```

## Миграции базы данных

### Создание новой миграции:
```bash
cd backend
alembic revision --autogenerate -m "Описание миграции"
```

### Применение миграций:
```bash
alembic upgrade head
```

### Откат миграции:
```bash
alembic downgrade -1
```

## Тестирование

### Запуск тестов бэкенда:
```bash
cd backend
pytest tests/ -v
```

### Запуск конкретного тестового файла:
```bash
pytest tests/unit/test_services.py -v
```

### Запуск тестов с покрытием:
```bash
pytest tests/ --cov=app --cov-report=html
```

### Запуск тестов фронтенда:
```bash
cd frontend
npm test
```

## Команды Makefile

Проект включает комплексный Makefile для общих задач:

### Бэкенд
- `make backend-install` - Установить зависимости бэкенда
- `make backend-dev` - Запустить сервер разработки бэкенда
- `make backend-test` - Запустить тесты бэкенда
- `make backend-lint` - Запустить линтеры (flake8, mypy, bandit)
- `make backend-format` - Форматировать код с Black и isort
- `make backend-clean` - Очистить временные файлы

### Фронтенд
- `make frontend-install` - Установить зависимости фронтенда
- `make frontend-dev` - Запустить сервер разработки фронтенда

### Docker & База данных
- `make docker-build` - Собрать Docker образы
- `make docker-up` - Запустить Docker контейнеры
- `make docker-down` - Остановить Docker контейнеры
- `make migrate` - Выполнить миграции базы данных
- `make init-db` - Инициализировать базу данных тестовыми данными
- `make reset-db` - Сбросить базу данных (⚠️ удаляет все данные)

## Переменные окружения

### Бэкенд (.env)
```env
# База данных
DATABASE_URL=postgresql://user:password@localhost:5432/chat_db

# Приложение
LOG_LEVEL=INFO
APP_ENV=development

# Безопасность
SECRET_KEY=your-secret-key-here
```

### Фронтенд (.env)
```env
VITE_API_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Chat Application
```

## Примеры использования API

### Создать чат
```bash
curl -X POST "http://localhost:8000/api/v1/chats/" \
  -H "Content-Type: application/json" \
  -d '{"title": "Обсуждение команды"}'
```

### Отправить сообщение
```bash
curl -X POST "http://localhost:8000/api/v1/chats/1/messages/" \
  -H "Content-Type: application/json" \
  -d '{"text": "Всем привет!"}'
```

### Получить чат с сообщениями
```bash
curl "http://localhost:8000/api/v1/chats/1?limit=50"
```

### Список всех чатов
```bash
curl "http://localhost:8000/api/v1/chats/"
```

### Удалить чат
```bash
curl -X DELETE "http://localhost:8000/api/v1/chats/1"
```

## Шаблоны проектирования

### Паттерн Repository
Приложение использует паттерн Repository для разделения логики доступа к данным и бизнес-логики:
- `BaseRepository` - Базовый класс с общими CRUD операциями
- `ChatRepository` - Методы доступа к данным для чатов
- `MessageRepository` - Методы доступа к данным для сообщений

### Сервисный слой
Бизнес-логика инкапсулирована в сервисных классах:
- `ChatService` - Обрабатывает бизнес-логику чатов
- `MessageService` - Обрабатывает бизнес-логику сообщений

### Внедрение зависимостей
Система внедрения зависимостей FastAPI используется для:
- Управления сессиями базы данных
- Создания экземпляров репозиториев
- Доступа к сервисному слою
- Аутентификации (расширяемо)

## Обработка ошибок

Приложение включает комплексную обработку ошибок:

### HTTP коды состояния
- `200` - Успех
- `201` - Создано
- `204` - Нет содержимого
- `400` - Неверный запрос (ошибки валидации)
- `404` - Не найдено (ресурс не найден)
- `422` - Необрабатываемый объект (валидация ввода)
- `500` - Внутренняя ошибка сервера

### Пользовательские исключения
- `NotFoundException` - Ресурс не найден
- `ValidationException` - Ошибка валидации ввода
- `BusinessLogicException` - Нарушение бизнес-правил

## Логирование

Структурированное логирование реализовано с использованием модуля logging loguru:
- Вывод в консоль в разработке
- Логирование в файл в production
- Настраиваемые уровни логирования (DEBUG, INFO, WARNING, ERROR)
- Формат JSON для production логирования

## Мониторинг

### Проверка состояния
```bash
curl "http://localhost:8000/health"
```

### Стиль кода
- Бэкенд: Следуйте PEP 8, используйте Black для форматирования
- Фронтенд: Используйте ESLint и Prettier
- Аннотации типов: Обязательны для всех функций Python
- TypeScript: Включен строгий режим

