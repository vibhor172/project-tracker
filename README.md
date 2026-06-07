# Dashboard App

A production-grade full-stack dashboard: **FastAPI** (strict layered architecture) +
**React 18 / Vite / JavaScript / Tailwind / TanStack Query**.

- Landing page, JWT auth (register/login), dashboard with metrics, profile editing, and full
  project CRUD (owner-scoped).
- Backend follows `Router → Handler → Service → Repository → DB` with a Unit of Work,
  generic base repository, DI providers, and a centralized domain-exception → HTTP mapping.

## Prerequisites

- Python 3.11+
- Node 18+

## Run the backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1            # macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
copy .env.example .env                  # macOS/Linux: cp .env.example .env
python -m scripts.seed                  # creates SQLite DB + demo data
uvicorn app.main:app --reload           # http://127.0.0.1:8000
```

- API docs (Swagger): http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health
- Demo login: **demo@example.com / password123**

Uses SQLite by default (zero setup). To use Postgres, set `DATABASE_URL` in `.env` to
`postgresql+asyncpg://user:pass@host:5432/dashboard`.

Run the tests:

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest -q
```

## Run the frontend

```powershell
cd frontend
npm install
npm run dev                             # http://localhost:5173
```

The Vite dev server proxies `/api` → `http://127.0.0.1:8000`, so run the backend first.
Open http://localhost:5173 and sign in with the demo account.

## Project layout

```
backend/          FastAPI app (see context.md §6 for the full module breakdown)
  app/
    dependencies/ config, database, security, uow, providers (DI)
    core/         base model / repository / handler / service / schema
    custom_exceptions/  domain exceptions, mapped to HTTP in main.py
    modules/      auth, users, projects, dashboard (router/handler/service/repository)
  scripts/seed.py demo data seeder
  tests/          pytest (handlers via API + SQLite)
frontend/
  src/
    lib/          apiClient (fetch wrapper + JWT), queryClient
    components/    Button, Input, Card, Modal, States
    layouts/       PublicLayout, DashboardLayout (responsive sidebar)
    features/      auth, projects, dashboard, users (hooks + forms)
    pages/         Landing, Login, Register, Dashboard, Projects, Profile
```

## API surface (`/api/v1`)

| Method | Path | Notes |
|---|---|---|
| POST | `/auth/register` | create user |
| POST | `/auth/login` | returns `accessToken` |
| GET | `/auth/me` | current user |
| GET / PATCH | `/users/me` | profile |
| GET | `/users/{id}` | user by id |
| GET / POST | `/projects` | list (owner-scoped) / create |
| GET / PATCH / DELETE | `/projects/{id}` | owner-checked |
| GET | `/dashboard/summary` | counts + recent projects |

JSON is **camelCase** on the wire (Pydantic alias generator); errors return
`{ "code": str, "message": str }`.
