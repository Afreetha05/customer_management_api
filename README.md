# Customer Management API

A REST API built as a backend practice project to manage customer records. It uses FastAPI for HTTP endpoints, Pydantic for request and response schemas, SQLAlchemy for database access, PostgreSQL (Supabase) for storage, and Alembic for migrations.

## What I implemented

- Customer CRUD: create, list, retrieve, update and delete customer records.
- Request validation and response schemas using Pydantic.
- SQLAlchemy models and database sessions for PostgreSQL.
- Duplicate email handling (HTTP 409) and not-found handling (HTTP 404).
- Full and partial updates; PATCH updates only the fields supplied.
- Alembic migration setup, including a baseline and a migration for the customer phone number.
- Basic API tests using pytest and FastAPI TestClient, with a separate test database.

## Project structure

```text
customer_management_api/
├── main.py
├── models.py
├── schemas.py
├── database.py
├── init_test_db.py
├── test_main.py
├── alembic.ini
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       ├── a625eed1bb01_baseline_customers_table.py
│       └── 87d3c8e397d0_add_phone_number_to_customers.py
├── .gitignore
└── README.md
```

## File responsibilities

| File or folder | Purpose |
| --- | --- |
| `main.py` | Defines FastAPI routes, handles customer operations and returns HTTP responses. |
| `models.py` | Defines the SQLAlchemy `Customer` model and its database columns. |
| `schemas.py` | Defines Pydantic schemas for creating, updating and returning customer data. |
| `database.py` | Loads database URLs, creates SQLAlchemy engines and session factories, and provides the database session dependency. |
| `init_test_db.py` | Creates tables from the SQLAlchemy models in the test database. |
| `test_main.py` | Contains basic API tests and overrides the database dependency to use the test database. |
| `alembic.ini` | Alembic configuration. |
| `alembic/env.py` | Configures Alembic's database connection and migration environment. |
| `alembic/versions/` | Stores migration revisions, including the baseline and phone number change. |
| `alembic/script.py.mako` | Template used to generate migration files. |
| `.gitignore` | Excludes local files such as `.env` and the virtual environment from Git. |

## How a POST request works

1. The client sends customer data to `POST /customers/`.
2. FastAPI uses the Pydantic creation schema to validate the request.
3. The endpoint uses a SQLAlchemy session and the `Customer` model to create the record, checking for duplicate email addresses.
4. The session commits the change to PostgreSQL.
5. The API returns the customer data in the response schema.

Alembic manages changes to the table structure separately; it does not run for each request.

## API endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/health` | Check API health |
| GET | `/customers/` | List customers |
| GET | `/customers/{id}` | Retrieve a customer |
| POST | `/customers/` | Create a customer |
| PUT | `/customers/{id}` | Update a customer |
| PATCH | `/customers/{id}` | Partially update a customer |
| DELETE | `/customers/{id}` | Delete a customer |

Example POST body:

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone_number": "9876543210"
}
```

## Local setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic python-dotenv alembic psycopg2-binary pytest httpx
   ```

3. Create a `.env` file in the project root with your own PostgreSQL URLs:

   ```env
   DATABASE_URL=your_postgresql_url
   TEST_DATABASE_URL=your_test_postgresql_url
   ```

   Keep `.env` out of version control and use a separate database for tests.

4. Ensure the database schema is initialized as described below.
5. Start the API:

   ```bash
   uvicorn main:app --reload
   ```

6. Open http://127.0.0.1:8000/docs to try the endpoints in Swagger UI.

## Database migrations and tests

The initial Alembic revision is a baseline for an existing `customers` table; it does not create that table on a fresh database. The subsequent revision adds `phone_number`. Review `alembic/env.py` and its `TESTING` setting to confirm the target database before running migration commands.

For a fresh test database, configure `TEST_DATABASE_URL` and run `python init_test_db.py` to create tables from the current models. This does not replay migrations. If the schema matches the current models, the test database can be stamped with `alembic stamp head` after confirming Alembic targets it.

Run the basic tests with:

```bash
pytest
```

Test records may persist between runs, so a repeated test can encounter a duplicate email.
