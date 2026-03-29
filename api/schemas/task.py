"""Task schemas for the API."""

from typing import Optional, List
from pydantic import BaseModel


class TaskResponse(BaseModel):
    """Response schema for a task."""

    id: str
    title: str
    summary: Optional[str] = None
    deadline: Optional[str] = None
    estimate_label: Optional[str] = None
    estimate_minutes: Optional[int] = None
    priority_label: Optional[str] = None
    priority_value: Optional[int] = None
    task_types: List[str] = []
    status: Optional[str] = None


class TaskCreateRequest(BaseModel):
    """Request schema for creating a task."""

    title: str
    summary: Optional[str] = None
    deadline: Optional[str] = None
    estimate_label: Optional[str] = None
    priority_label: Optional[str] = None
    task_types: List[str] = []
    status: Optional[str] = "Not started"
