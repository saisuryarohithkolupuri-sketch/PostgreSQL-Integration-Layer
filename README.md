# PostgreSQL Integration Layer

A simple Flask application that integrates with PostgreSQL using SQLAlchemy.

## Setup

1. Install dependencies:

```powershell
pip install -r requirements.txt
```

2. Configure your database connection in `.env`:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/task13_db
FLASK_ENV=development
```

3. Create the PostgreSQL database if it does not already exist:

```powershell
psql -U postgres -W -d postgres -c "CREATE DATABASE task13_db;"
```

4. Run the app:

```powershell
python app.py
```

## API Endpoints

- `GET /tasks` — list all tasks
- `GET /tasks/<id>` — get a task by ID
- `POST /tasks` — create a task
- `PUT /tasks/<id>` — update a task
- `DELETE /tasks/<id>` — delete a task
- `GET /health` — health check

## Notes

If `psql` is not available on your system, install PostgreSQL or use Docker to run a local database.
