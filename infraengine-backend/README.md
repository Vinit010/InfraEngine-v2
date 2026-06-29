# InfraEngine API (Middleware)

FastAPI backend for the InfraEngine platform — handles auth, queries, proposals,
and admin matching. Built against SQLAlchemy so it runs on SQLite today and
PostgreSQL later with a one-line config change.

## Stack

- **FastAPI** — API framework, auto-generates interactive docs at `/docs`
- **SQLAlchemy** — ORM (works identically against SQLite or Postgres)
- **Alembic** — database migrations
- **python-jose + passlib** — JWT auth + bcrypt password hashing
- **SQLite** (now) → **PostgreSQL** (later, same code)

## 1. Setup

```bash
cd infraengine-backend
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and at minimum change `SECRET_KEY` to something random:

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Paste that into `.env` as `SECRET_KEY=...`.

## 2. Create the database

You have two options:

**Option A — quick start (recommended first time):** the app creates tables
automatically on first run. Skip to step 3.

**Option B — using Alembic migrations (recommended once you're iterating on
the schema, and required if you want a clean migration history before
switching to Postgres):**

```bash
alembic upgrade head
```

## 3. Seed sample data (optional but recommended)

This creates sample clients, experts, queries, and proposals so you can see
the platform working immediately, matching what the frontend mock data had:

```bash
python3 -m app.seed
```

It will print out test login credentials, e.g.:
```
Admin login:  admin@infraengine.dev / admin12345
Client login: ops@northwindretail.com / password123
Expert login: asha.rao@example.com / password123
```

## 4. Run the API

```bash
uvicorn app.main:app --reload
```

Visit **http://localhost:8000/docs** — this is FastAPI's interactive API
explorer. You can try every endpoint directly from the browser, including
logging in and using the returned token to authorize further requests (click
the "Authorize" button at the top of that page).

## API overview

| Endpoint | Method | Who | Purpose |
|---|---|---|---|
| `/auth/signup/client` | POST | anyone | create a client account |
| `/auth/signup/expert` | POST | anyone | apply as an expert (starts pending) |
| `/auth/login` | POST | anyone | get a JWT token |
| `/auth/me` | GET | logged in | get your own profile |
| `/queries` | POST | client | post a new query |
| `/queries` | GET | anyone | list/filter queries |
| `/queries/{id}` | GET | anyone | get one query |
| `/queries/{id}/proposals` | POST | approved expert | submit a proposal |
| `/queries/{id}/proposals` | GET | anyone | list proposals on a query |
| `/experts` | GET | anyone | browse approved experts |
| `/experts/{id}` | GET | anyone | one expert's public profile |
| `/admin/experts/pending` | GET | admin | list experts awaiting approval |
| `/admin/experts/{id}/approve` | PATCH | admin | approve an expert |
| `/admin/experts/{id}/reject` | PATCH | admin | reject an expert |
| `/admin/queries/{id}/assign` | POST | admin | assign a proposal's expert to the query |

All protected endpoints expect `Authorization: Bearer <token>` from the login response.

## 5. Switching to real PostgreSQL later

1. Get a Postgres connection string — either local:
   ```bash
   # macOS (Homebrew)
   brew install postgresql@16
   brew services start postgresql@16
   createdb infraengine
   ```
   or a hosted one (Supabase, Railway, Render, Neon, RDS — any of them give
   you a URL in the same format).

2. Update `.env`:
   ```
   DATABASE_URL=postgresql://USER:PASSWORD@localhost:5432/infraengine
   ```

3. Run migrations against the new database:
   ```bash
   alembic upgrade head
   ```

4. (Optional) re-seed:
   ```bash
   python3 -m app.seed
   ```

Nothing else changes — same models, same routes, same code.

## 6. Connecting the frontend to this API

The frontend you already have (`infraengine-platform/`) currently uses mock
data in `js/data.js`. To connect it to this real backend:

1. Make sure this API is running (`uvicorn app.main:app --reload`, default
   `http://localhost:8000`).
2. In `infraengine-platform/.env`-equivalent — since it's static HTML, instead
   add a constant at the top of `js/data.js`:
   ```js
   const API_BASE = 'http://localhost:8000';
   ```
3. Replace each mock function in `data.js` with a `fetch()` call, e.g.:
   ```js
   async function getAllQueries() {
     const res = await fetch(`${API_BASE}/queries`);
     return res.json();
   }
   ```
   Since every page already calls these same function names (`getAllQueries()`,
   `getExpertById()`, etc.) rather than touching mock arrays directly, this is
   the only file that needs to change — but every call site that uses these
   functions will need an `await` and the calling function will need to be
   `async` too (currently they assume synchronous mock data).
4. For forms (submit-query, become-expert, the proposal form), replace the
   `alert(...)` placeholder in each page's `<script>` with a real
   `fetch(..., { method: 'POST', ... })` call to the matching endpoint above,
   including the JWT token once you've added a login page (not built yet —
   see "What's not built yet" below).

## What's NOT built yet

- **No login/signup pages in the frontend** — the API supports auth fully,
  but the static site has no login form yet. You'll want to add
  `pages/login.html` and `pages/signup.html` that call `/auth/login` and
  `/auth/signup/...`, then store the returned token (e.g. in memory or a
  cookie) for subsequent requests.
- **No file uploads** — if you want clients/experts to attach files, that's a
  separate piece (likely S3 or similar) not covered here.
- **No email notifications** — proposal submitted, match confirmed, etc.
  aren't sent anywhere yet.
- **CORS** is configured for `localhost` — update `ALLOWED_ORIGINS` in `.env`
  once you deploy the frontend to a real domain.

## Project structure

```
infraengine-backend/
├── app/
│   ├── main.py              # FastAPI app, wires up all routers
│   ├── seed.py               # populates sample data
│   ├── core/
│   │   ├── config.py          # settings from .env
│   │   ├── database.py        # SQLAlchemy engine/session
│   │   ├── security.py        # password hashing, JWT
│   │   └── deps.py             # get_current_user, require_role
│   ├── models/                 # SQLAlchemy ORM models (User, Query, Proposal)
│   ├── schemas/                 # Pydantic request/response shapes
│   └── routers/                  # auth, queries, proposals, experts, admin
├── alembic/                        # migrations
├── requirements.txt
├── .env.example
└── README.md
```
