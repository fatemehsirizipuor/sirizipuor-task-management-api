# Fatemeh Sirizi — Task Management API

A standalone task-management REST API built with Django and Django REST Framework.

**Project owner:** Fatemeh Sirizi  
**Project:** Task Management API

## Features

- User registration
- JWT access and refresh tokens
- Create, read, update, and delete tasks
- Task status tracking: `todo`, `in_progress`, `done`
- Optional due dates
- Per-user task isolation
- Filtering by status and due date
- Search by title and description
- Ordering and paginated responses
- Django admin interface

## Requirements

- Python 3.10+
- pip

## Setup

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/`.

## Authentication

Register:

```http
POST /api/auth/register/
Content-Type: application/json

{
  "username": "fatemeh",
  "email": "fatemeh@example.com",
  "password": "Choose-A-Strong-Password-123!"
}
```

Obtain tokens:

```http
POST /api/auth/token/
Content-Type: application/json

{
  "username": "fatemeh",
  "password": "Choose-A-Strong-Password-123!"
}
```

Use the returned access token:

```http
Authorization: Bearer <access-token>
```

Refresh:

```http
POST /api/auth/token/refresh/
Content-Type: application/json

{"refresh": "<refresh-token>"}
```

## Task endpoints

All task endpoints require authentication.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/tasks/` | List your tasks |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/{id}/` | Retrieve a task |
| PUT/PATCH | `/api/tasks/{id}/` | Update a task |
| DELETE | `/api/tasks/{id}/` | Delete a task |

Example task:

```json
{
  "title": "Prepare project documentation",
  "description": "Write API usage and setup instructions.",
  "status": "in_progress",
  "due_date": "2026-12-31"
}
```

Optional query parameters:

- `?status=todo`
- `?due_date=2026-12-31`
- `?search=documentation`
- `?ordering=due_date`
- `?ordering=-created_at`
- `?page=2`

## Tests

```bash
python manage.py test
```

## Security notes

- Set a strong, unique `SECRET_KEY` in production.
- Set `DEBUG=False` in production.
- Configure `ALLOWED_HOSTS` for the deployment environment.
- Use HTTPS in production.
- Use a production-grade database and configure backups.
- Review token lifetimes and password policies before deployment.

## Project structure

```text
.
├── accounts/
├── config/
├── tasks/
├── .env.example
├── manage.py
├── requirements.txt
└── README.md
```

## License

No license is granted by this repository unless a separate license file is added.
