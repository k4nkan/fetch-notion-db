"""FastAPI application for the Task Scheduler API."""

from fastapi import FastAPI
from api.config import validate_env
from api.routes.tasks import router as tasks_router

validate_env()

app = FastAPI(title="Task Scheduler API")

app.include_router(tasks_router)


@app.get("/api/health")
def health() -> dict:
    """Health check endpoint."""
    return {"ok": True}
