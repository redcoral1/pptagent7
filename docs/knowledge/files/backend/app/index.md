# backend/app/

* [api/](/files/backend/app/api/index.md) - 5 file(s)
* [models/](/files/backend/app/models/index.md) - 3 file(s)
* [schemas/](/files/backend/app/schemas/index.md) - 3 file(s)
* [services/](/files/backend/app/services/index.md) - 2 file(s)
* [__init__.py](/files/backend/app/__init__.py.md) - Package init.
* [agentic_db_schema.py](/files/backend/app/agentic_db_schema.py.md) - Python module (agentic_db_schema.py).
* [database.py](/files/backend/app/database.py.md) - Creates the PostgreSQL SQLAlchemy engine and session factory, provides a database-session dependency, and configures database behavior.
* [main.py](/files/backend/app/main.py.md) - Configures the FastAPI application, initializes database schema and startup data, and serves health checks and the frontend when available.
* [secretsmanager.py](/files/backend/app/secretsmanager.py.md) - Loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values.
* [security.py](/files/backend/app/security.py.md) - This module implements JWT access-token creation and verification, password and refresh-token utilities, and FastAPI dependencies for authenticated users and…
