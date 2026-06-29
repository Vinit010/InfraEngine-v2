"""
InfraEngine API — main FastAPI application.

Run locally with:
    uvicorn app.main:app --reload

Interactive API docs available at /docs once running.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import Base, engine
from app.routers import auth, queries, proposals, admin, experts

# Create tables on startup if they don't exist yet.
# For real production use, prefer Alembic migrations (see alembic/ folder)
# instead of relying on this — but this keeps local dev (SQLite) frictionless.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="InfraEngine API",
    description="Middleware connecting clients posting optimization queries with experts who solve them.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(queries.router)
app.include_router(proposals.router)
app.include_router(admin.router)
app.include_router(experts.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "infraengine-api"}


@app.get("/health")
def health():
    return {"status": "healthy"}
