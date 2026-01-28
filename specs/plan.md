# Fleet Management API - Development Plan

## Overview
This document outlines the development strategy and timeline for building the Fleet Management API following the Spec Driven Development methodology.

## Development Phases

### Phase 1: Project Foundation & Setup (Day 1)
**Goal**: Establish project structure and core dependencies

**Tasks**:
1. Initialize Python project with Flask/FastAPI framework
2. Set up project structure (app, models, routes, tests, utils)
3. Configure development environment (virtual environment, requirements.txt)
4. Set up Docker environment for database and services
5. Initialize Git repository with proper commit conventions
6. Create database migration framework (Alembic)

**Deliverables**:
- Project scaffold with proper directory structure
- Virtual environment configured
- Docker Compose file for database services
- Initial requirements.txt with core dependencies
- .gitignore and README.md

**Dependencies**: Constitution.md, Data Model

---

### Phase 2: Database & Models (Day 1-2)
**Goal**: Implement database schema and ORM models

**Tasks**:
1. Create database models using SQLAlchemy ORM
   - Vehicle model with all attributes and validations
   - MaintenanceRecord model
   - Driver model
   - VehicleAssignment model
2. Implement model relationships and constraints
3. Create database indexes for performance
4. Set up Alembic migrations for schema management
5. Create seed data for testing
6. Add model-level validation logic

**Deliverables**:
- SQLAlchemy models in `src/models/`
- Initial database migration
- Seed data script
- Model tests with ≥80% coverage

**Dependencies**: Data Model specification

---

### Phase 3: Core API Implementation (Day 2-3)
**Goal**: Build all RESTful endpoints

**Subtask 3A: Vehicle Endpoints**
- GET /vehicles (list with filtering and pagination)
- GET /vehicles/{vehicle_id}
- POST /vehicles (create)
- PUT /vehicles/{vehicle_id} (update)
- PATCH /vehicles/{vehicle_id}/status (status change)
- DELETE /vehicles/{vehicle_id}

**Subtask 3B: Maintenance Endpoints**
- GET /vehicles/{vehicle_id}/maintenance (list)
- GET /maintenance/{maintenance_id}
- POST /vehicles/{vehicle_id}/maintenance (create)
- PUT /maintenance/{maintenance_id} (update)
- DELETE /maintenance/{maintenance_id}

**Subtask 3C: Driver Endpoints**
- GET /drivers (list with filtering)
- GET /drivers/{driver_id}
- POST /drivers (create)
- PUT /drivers/{driver_id} (update)
- PATCH /drivers/{driver_id}/status (status change)
- DELETE /drivers/{driver_id}

**Subtask 3D: Assignment Endpoints**
- GET /assignments (list with filtering)
- GET /assignments/{assignment_id}
- POST /assignments (create)
- PUT /assignments/{assignment_id} (update)
- PATCH /assignments/{assignment_id}/complete
- DELETE /assignments/{assignment_id}

**Subtask 3E: System Endpoints**
- GET /health (health check)

**Deliverables**:
- All endpoints implemented in `src/routes/`
- Request/response validation using Pydantic
- Error handling with proper HTTP status codes
- Input validation at API boundaries
- API response wrapper with standardized format

**Dependencies**: API Specification, OpenAPI Contract, Database Models

---

### Phase 4: Business Logic & Validation (Day 3)
**Goal**: Implement service layer with validation and business rules

**Tasks**:
1. Create service layer for each entity (`src/services/`)
   - VehicleService
   - MaintenanceService
   - DriverService
   - AssignmentService
2. Implement business logic:
   - Vehicle status transitions
   - Maintenance scheduling
   - Driver license expiry validation
   - Assignment conflict detection (prevent duplicate active assignments)
3. Add input validation:
   - Email format validation
   - Phone number format validation (Mexican)
   - License plate format validation
   - Date range validation
   - Enum validation
4. Error handling and custom exceptions

**Deliverables**:
- Service classes with business logic
- Custom exception classes
- Input validators
- Service layer tests with ≥80% coverage

**Dependencies**: API Specification, Database Models

---

### Phase 5: Testing & Quality Assurance (Day 4)
**Goal**: Ensure code quality and test coverage

**Tasks**:
1. Unit tests for all models
   - Model instantiation
   - Validation rules
   - Relationships
2. Integration tests for all API endpoints
   - Happy path scenarios
   - Error scenarios
   - Validation errors
   - Pagination and filtering
3. Service layer tests
   - Business logic validation
   - Error handling
4. Test data fixtures
5. Code coverage reporting (target ≥80%)
6. Performance testing for database queries

**Deliverables**:
- Test suite in `tests/` directory
- pytest configuration
- Test coverage report (≥80%)
- Performance baseline

**Dependencies**: All implementation tasks completed

---

### Phase 6: Documentation & Deployment (Day 5)
**Goal**: Complete documentation and prepare for deployment

**Tasks**:
1. API documentation:
   - OpenAPI specification validation
   - Swagger UI integration
   - ReDoc integration
2. Code documentation:
   - Google-style docstrings
   - Type hints complete
   - README.md with setup instructions
3. Deployment preparation:
   - Docker image creation
   - Docker Compose configuration
   - Environment configuration (.env example)
   - Deployment guide
4. Code review and refactoring
5. Final testing in Docker environment

**Deliverables**:
- Complete OpenAPI documentation
- Swagger UI accessible at /docs
- ReDoc accessible at /redoc
- Comprehensive README.md
- Docker image and Docker Compose setup
- Deployment documentation

**Dependencies**: All phases completed

---

## Technology Stack

### Backend
- **Framework**: FastAPI (async support, automatic OpenAPI docs)
- **ORM**: SQLAlchemy with async support
- **Database**: PostgreSQL (configurable via Docker)
- **Validation**: Pydantic v2
- **Testing**: pytest, pytest-cov, pytest-asyncio
- **Database Migrations**: Alembic

### Development Tools
- **Language**: Python 3.11+
- **Package Manager**: pip with requirements.txt
- **Environment**: virtual environment (venv)
- **Containerization**: Docker & Docker Compose
- **Version Control**: Git
- **Code Quality**: Black, Flake8, isort, mypy

### Documentation
- **API Docs**: Swagger UI (automatic from FastAPI)
- **Spec**: OpenAPI 3.0.0
- **Code Docs**: Google-style docstrings

---

## Project Structure

```
assigment_1/
├── src/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app entry point
│   ├── config.py               # Configuration management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── vehicle.py
│   │   ├── maintenance.py
│   │   ├── driver.py
│   │   └── assignment.py
│   ├── schemas/                # Pydantic models
│   │   ├── __init__.py
│   │   ├── vehicle.py
│   │   ├── maintenance.py
│   │   ├── driver.py
│   │   └── assignment.py
│   ├── routes/                 # API endpoints
│   │   ├── __init__.py
│   │   ├── vehicles.py
│   │   ├── maintenance.py
│   │   ├── drivers.py
│   │   ├── assignments.py
│   │   └── health.py
│   ├── services/               # Business logic
│   │   ├── __init__.py
│   │   ├── vehicle_service.py
│   │   ├── maintenance_service.py
│   │   ├── driver_service.py
│   │   └── assignment_service.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   └── session.py
│   ├── exceptions/
│   │   ├── __init__.py
│   │   └── custom_exceptions.py
│   └── utils/
│       ├── __init__.py
│       ├── validators.py
│       ├── formatters.py
│       └── helpers.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py            # Pytest fixtures
│   ├── test_models/
│   ├── test_routes/
│   ├── test_services/
│   └── test_integration/
├── migrations/                # Alembic migrations
│   └── versions/
├── specs/
│   ├── constitution.md
│   ├── data_model.md
│   ├── spec.md
│   ├── plan.md
│   └── tasks.md
├── contracts/
│   └── openapi.yaml
├── docker-compose.yaml
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
└── Dockerfile
```

---

## Implementation Guidelines

### Code Quality Standards
1. **PEP 8 Compliance**: All code follows PEP 8 guidelines
2. **Type Hints**: All functions must have type hints
3. **Docstrings**: Google-style docstrings for all public functions
4. **Testing**: Minimum 80% code coverage
5. **Error Handling**: Consistent error response format

### Commit Strategy
- **Format**: `[TASK_ID] Brief description`
- **Example**: `[TASK_3A] Implement GET /vehicles endpoint`
- **Body**: Explain what and why, not how

### Database
- Use SQLAlchemy ORM for all database operations
- Use Alembic for schema migrations
- Each model has `created_at` and `updated_at` timestamps

### API Design
- RESTful conventions with proper HTTP methods
- Consistent URL patterns (plural nouns for resources)
- Pagination with `limit` and `offset`
- Filtering via query parameters
- Standardized response format with metadata

### Error Handling
- Custom exception classes for different error scenarios
- Standardized error response format
- Appropriate HTTP status codes
- Descriptive error messages

---

## Milestones & Dates

| Phase | Task | Target Date | Status |
|-------|------|-------------|--------|
| 1 | Project Setup | Jan 28 | Not Started |
| 2 | Database Models | Jan 29 | Not Started |
| 3A | Vehicle Endpoints | Jan 30 | Not Started |
| 3B | Maintenance Endpoints | Jan 30 | Not Started |
| 3C | Driver Endpoints | Jan 31 | Not Started |
| 3D | Assignment Endpoints | Jan 31 | Not Started |
| 3E | System Endpoints | Jan 31 | Not Started |
| 4 | Business Logic | Feb 1 | Not Started |
| 5 | Testing & QA | Feb 2 | Not Started |
| 6 | Documentation | Feb 3 | Not Started |

---

## Success Criteria

✓ All endpoints implemented according to specification
✓ Minimum 80% code coverage across all modules
✓ All validation rules implemented
✓ API documentation complete and accessible
✓ Docker setup working with database
✓ No PEP 8 violations
✓ All tests passing
✓ Production-ready error handling

---

## Next Steps

1. Begin Phase 1: Project Foundation & Setup
2. Initialize Git repository
3. Set up Python virtual environment
4. Create initial project structure
5. Configure Docker for PostgreSQL
