# Core Monorepo

> Python monorepo with FastAPI microservices, background jobs, and shared packages for distributed API development

## 🚀 Getting Started

### Clone the Project

```bash
git clone https://github.com/frankjony17/python-monorepo
cd python-monorepo
```

### Install Dependencies

```bash
# Install all dependencies for the entire monorepo
make sync

# Or manually with uv
uv sync --all-packages --group dev --group lint
```

### Environment Setup

The monorepo has a global environment file for common configurations, plus individual environment files for each service:

```bash
# Global environment (common configurations)
cp .sample.env .env
```

## 🏗️ Project Structure

```
python-monorepo/
├── apis/                   # FastAPI microservices
│   ├── communication-api/  # Email and notification services (Example of api)
│   └── documents-api/      # Some random api (Example of api)
├── jobs/                   # Background processing services
│   └── some-job/           # Som job project (Pendings).
├── packages/               # Shared libraries and utilities
│   ├── common-api/         # Common API utilities and base classes
│   ├── common-schemas/     # Pydantic models and validation schemas
│   ├── config/             # Environment and settings management
│   ├── database/           # Database utilities and connections
│   ├── decorators/         # Reusable decorators (retry, logging, timing)
│   ├── errors/             # HTTP errors and exception handling
│   └── http-client/        # HTTP client adapter with retry logic
├── docker/                 # Docker configuration and scripts
├── migrations/             # Global database migrations
├── static/                 # Static assets (images, icons, etc.)
├── alembic.ini            # Alembic configuration for migrations
├── docker-compose.yaml    # Docker Compose configuration
├── Makefile               # Development commands and shortcuts
└── pyproject.toml         # Project dependencies and configuration
```

### Directory Purposes

- **`apis/`** - Contains FastAPI microservices that handle HTTP requests and business logic
- **`jobs/`** - Background processing services for data processing and orchestration
- **`packages/`** - Shared libraries used across multiple services to avoid code duplication
- **`docker/`** - Docker configuration files, build scripts, and containerization utilities
- **`migrations/`** - Database schema migrations managed by Alembic
- **`static/`** - Static assets like images, icons, and other files served by the APIs

## ⚡ Development Workflow

### Code Formatting

```bash
# Format all code in the project
make lint

# Format specific directory or file
uv run ruff format packages/config
uv run ruff check --fix packages/config
uv run ty check packages/config

uv run ruff format apis/communication-api
uv run ruff check --fix apis/communication-api
uv run ty check apis/communication-api
```

### Running Tests

- TODO: Pending implementation

### Adding Dependencies

Using [uv](https://docs.astral.sh/uv/) package manager:

```bash
# Add dependency to workspace (available to all packages)
uv add requests fastapi

# Add dependency to specific package
uv add --package packages/database sqlalchemy
uv add --package packages/config pydantic-settings

# Add development dependency to workspace
uv add --group dev pytest

# Add development dependency to specific package
uv add --package packages/database --group dev pytest-asyncio
```

### Creating New Packages

To create a new shared package in the monorepo:

```bash
uv init --package packages/new-package-name
```

## 🚀 Running Services

### Individual APIs

```bash
# Communication API (email services)
uv run uvicorn apis.communication-api.src.communication_api.server:app --reload --port 8008
```

#### VSCode Debug Configuration

For debugging APIs in VSCode, create a `.vscode/launch.json` file with the following configuration:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Communication API",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": ["apis.communication-api.src.communication_api.server:app", "--reload", "--port", "8008"],
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}"
    }
  ]
}
```

![VSCode Debug Configuration](static/vscode_debug.png)

### Background Jobs

- TODO: Pending implementation

### With Docker

```bash
# Start all services with Docker Compose
docker-compose up

# Start specific service
docker-compose up communication-api
```

## 🗄️ Database Migrations

### Using the CLI (Recommended)

The project includes a custom CLI for running migrations with proper schema isolation:

```bash
# Apply all pending migrations
cli migrations run -x schema=documents_api upgrade heads

# Check current migration status
cli migrations run -x schema=documents_api current

# Show migration history
cli migrations run -x schema=documents_api history

# Downgrade one migration
cli migrations run -x schema=documents_api downgrade -1

# Create new migration with autogenerate
cli migrations run -x schema=documents_api revision --autogenerate -m "add new table"
```

### Using Python Wrapper Directly

You can also run migrations directly using the Python wrapper:

```bash
# Apply all pending migrations
uv run python migrations/wrapper.py -x schema=documents_api upgrade heads

# Check current migration status
uv run python migrations/wrapper.py -x schema=documents_api current

# Show migration history
uv run python migrations/wrapper.py -x schema=documents_api history

# Downgrade one migration
uv run python migrations/wrapper.py -x schema=documents_api downgrade -1

# Create new migration with autogenerate
uv run python migrations/wrapper.py -x schema=documents_api revision --autogenerate -m "add new table"
```

## 📦 Dependencies

### Package Manager

This project uses [uv](https://docs.astral.sh/uv/) as the package manager instead of pip or poetry.

### Key Dependencies

- **Python**: 3.12+
- **Web Framework**: FastAPI
- **Database**: PostgreSQL with asyncpg
- **Validation**: Pydantic v2
- **Code Quality**: Ruff + Ty
- **Testing**: pytest
- **Migrations**: Alembic

### Dependency Groups

- **`dev`** - Development tools and utilities
- **`lint`** - Code quality tools (Ruff, Ty)
- **`test`** - Testing framework and utilities

## 📖 Documentation

- Each package has its own `README.md` with detailed usage
- API documentation available at `/docs` when services are running
- Environment configuration documented in `.sample.env`
- Database schema changes tracked in migration files

---

**Need help?** Check individual package READMEs or `.sample.env` for detailed configuration options.
