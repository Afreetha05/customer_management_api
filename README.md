# Customer Management API

A REST API for managing customer records, built as a backend practice project with FastAPI and PostgreSQL.

## Tech stack

- FastAPI
- Pydantic
- SQLAlchemy
- PostgreSQL (Supabase)
- Alembic
- pytest

## Features

- Create, retrieve, update and delete customer records
- Validate request data with Pydantic
- Handle duplicate email addresses
- Manage database schema changes with Alembic
- Run basic API tests against a separate test database

## Getting started

1. Create and activate a Python virtual environment.
2. Install the dependencies:
   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic python-dotenv alembic psycopg2-binary pytest httpx
   ```
3. Create a `.env` file in the project root with your PostgreSQL connection URLs:
   ```env
   DATABASE_URL=your_postgresql_url
   TEST_DATABASE_URL=your_test_postgresql_url
   ```
   Keep this file out of version control. Use a separate database for testing.
4. Start the API from the project root:
   ```bash
   uvicorn main:app --reload
   ```
5. Open [Swagger UI](http://127.0.0.1:8000/docs) to explore and try the endpoints.

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/health` | Check API health |
| GET | `/customers/` | List customers |
| GET | `/customers/{id}` | Get a customer by ID |
| POST | `/customers/` | Create a customer |
| PUT | `/customers/{id}` | Update a customer |
| PATCH | `/customers/{id}` | Partially update a customer |
| DELETE | `/customers/{id}` | Delete a customer |

Example request body for creating a customer:

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone_number": "9876543210"
}
```

## Database migrations

Alembic tracks changes to the database schema. Review the migration files in `alembic/versions/` before applying them.

The initial migration in this project is a baseline for an existing `customers` table. A fresh database needs that baseline schema created before applying subsequent migrations. Check the database URL selection in `alembic/env.py` before running migration commands, as the project can target the test database.

## Tests

With the test database configured and its schema initialized, run:

```bash
pytest
```

The tests use a separate database. Test records may persist between runs, so check for duplicate test emails if a repeated run fails.
