# Test Task SSI - FastAPI Time Entry Application

A FastAPI application for managing time entries with CRUD operations, built using API-First Architecture principles.

## 🏗️ Architecture (API First)

This application follows an API-First Architecture with the following structure:

```
├── app/
│   ├── api/v1/
│   │   ├── views/          # API route handlers
│   │   └── schemas/        # Pydantic models for request/response
│   ├── test_task_ssi/
│   │   └── time_entry/
│   │       ├── models.py   # SQLAlchemy models
│   │       └── services.py # Business logic
│   └── infrastructure/
│       └── database.py     # Database configuration
├── tests/
│   ├── unit/               # Unit tests
│   ├── integration/        # Integration tests
│   └── conftest.py         # Pytest fixtures
├── helpers/                # Test utilities
└── main.py                 # FastAPI application entry point
```

## 📋 Prerequisites

- Python 3.11+ (3.13 supported locally)
- Docker and Docker Compose (for containerized development)
- Git

## 🛠️ Setup Instructions

### Option 1: Local Development

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd test_task_ssi
   ```

2. **Create and activate virtual environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Option 2: Docker Development (Recommended)

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd test_task_ssi
   ```

2. **Start the application**

   ```bash
   docker compose up web --build
   ```

3. **Access the application**
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## 🧪 Testing

### Local Testing

```bash
# Activate virtual environment
source venv/bin/activate

# Run all tests
pytest tests/ -v

# Run specific test categories
pytest tests/unit/ -v                    # Unit tests only
pytest tests/integration/ -v             # Integration tests only
pytest tests/unit/api/v1/ -v             # API tests only

# Run specific test
pytest tests/unit/api/v1/test_time_entry_routes.py::TestTimeEntryRoutes::test_create_and_get -v
```

### Docker Testing

```bash
# Run all tests in Docker
docker compose run --rm test pytest tests/ -v

# Run specific test categories
docker compose run --rm test pytest tests/unit/ -v
docker compose run --rm test pytest tests/integration/ -v

# Run specific test
docker compose run --rm test pytest tests/unit/api/v1/test_time_entry_routes.py::TestTimeEntryRoutes::test_patch_various_fields -v
```

## 📚 API Documentation

### Swagger UI

Access the interactive API documentation at:

- **Local**: http://localhost:8000/docs
- **Docker**: http://localhost:8000/docs

### Available Endpoints

| Method   | Endpoint                    | Description                             |
| -------- | --------------------------- | --------------------------------------- |
| `GET`    | `/api/v1/time-entries`      | List all time entries (with pagination) |
| `POST`   | `/api/v1/time-entries`      | Create a new time entry                 |
| `GET`    | `/api/v1/time-entries/{id}` | Get a specific time entry               |
| `PATCH`  | `/api/v1/time-entries/{id}` | Update a time entry (partial)           |
| `DELETE` | `/api/v1/time-entries/{id}` | Delete a time entry                     |

### TimeEntry Schema

```json
{
  "project_name": "string (required)",
  "description": "string (optional)",
  "hours": "float (required, positive only)"
}
```

## 🔧 Testing the API

### Using Swagger UI (Recommended)

1. Navigate to http://localhost:8000/docs
2. Click on any endpoint to expand it
3. Click "Try it out" button
4. Fill in the required parameters
5. Click "Execute" to test the endpoint

### Using cURL

```bash
# List all time entries
curl http://localhost:8000/api/v1/time-entries

# Create a new time entry
curl -X POST http://localhost:8000/api/v1/time-entries \
  -H "Content-Type: application/json" \
  -d '{
    "project_name": "My Project",
    "description": "Working on features",
    "hours": 2.5
  }'

# Get a specific time entry
curl http://localhost:8000/api/v1/time-entries/1

# Update a time entry (PATCH)
curl -X PATCH http://localhost:8000/api/v1/time-entries/1 \
  -H "Content-Type: application/json" \
  -d '{"hours": 3.0}'

# Delete a time entry
curl -X DELETE http://localhost:8000/api/v1/time-entries/1
```

### Using HTTPie (Alternative to cURL)

```bash
# Install HTTPie
pip install httpie

# List all time entries
http GET localhost:8000/api/v1/time-entries

# Create a new time entry
http POST localhost:8000/api/v1/time-entries \
  project_name="My Project" \
  description="Working on features" \
  hours:=2.5

# Update a time entry
http PATCH localhost:8000/api/v1/time-entries/1 hours:=3.0
```

## 🐳 Docker Commands

```bash
# Start the application
docker compose up web

# Start in background
docker compose up web -d

# Rebuild and start
docker compose up web --build

# Run tests
docker compose run --rm test pytest tests/ -v

# Stop all services
docker compose down

# View logs
docker compose logs web
docker compose logs test
```

## 📊 Test Coverage

The application includes comprehensive test coverage:

- **Unit Tests**: 26 tests covering services and API routes
- **Integration Tests**: 7 tests covering end-to-end workflows
- **Test Types**:
  - CRUD operations
  - Data validation
  - Error handling
  - Pagination
  - Parametrized tests for various scenarios

## 🔍 Development

### Project Structure Details

- **Models** (`app/test_task_ssi/time_entry/models.py`): SQLAlchemy database models
- **Services** (`app/test_task_ssi/time_entry/services.py`): Business logic layer
- **Schemas** (`app/api/v1/schemas/time_entry.py`): Pydantic models for API
- **Views** (`app/api/v1/views/time_entry.py`): FastAPI route handlers
- **Database** (`app/infrastructure/database.py`): Database configuration

### Key Dependencies

- **FastAPI**: Web framework for building APIs
- **SQLAlchemy**: ORM for database operations
- **Pydantic**: Data validation and serialization
- **Uvicorn**: ASGI server
- **Pytest**: Testing framework
- **SQLite**: Database (development)

## 🚨 Troubleshooting

### Common Issues

1. **Port already in use**

   ```bash
   # Kill process using port 8000
   lsof -ti:8000 | xargs kill -9
   ```

2. **Docker build fails**

   ```bash
   # Clean Docker cache
   docker system prune -a
   docker compose build --no-cache
   ```

3. **Import errors in tests**

   - Ensure you're in the correct directory
   - Check that virtual environment is activated
   - Verify Python path is set correctly

4. **Database issues**
   ```bash
   # Remove database file and restart
   rm data/app.db
   docker compose up web --build
   ```

## 📝 API Examples

### Create Time Entry

```bash
curl -X POST http://localhost:8000/api/v1/time-entries \
  -H "Content-Type: application/json" \
  -d '{
    "project_name": "Website Redesign",
    "description": "Working on new homepage layout",
    "hours": 4.5
  }'
```

### List Time Entries with Pagination

```bash
curl "http://localhost:8000/api/v1/time-entries?skip=0&limit=10"
```

### Update Time Entry

```bash
curl -X PATCH http://localhost:8000/api/v1/time-entries/1 \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Updated description",
    "hours": 5.0
  }'
```

## 🎯 Next Steps

- Add authentication and authorization
- Implement user management
- Add more sophisticated validation
- Set up production database (PostgreSQL)
- Add logging and monitoring
- Implement rate limiting
- Add API versioning

## 📄 License

This project is part of a test task for SSI.
