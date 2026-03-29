"""Task routes for the API."""

from fastapi import APIRouter, Depends
from api.schemas.task import TaskResponse, TaskCreateRequest
from api.services.notion_client import query_all_pages, create_page
from api.mappers.task_mapper import (
    map_notion_page_to_task,
    map_task_create_to_notion_properties,
)
from api.dependencies import verify_api_key

# dependencies=[...] applies the auth check to ALL routes in this router
router = APIRouter(
    prefix="/api/tasks", tags=["tasks"], dependencies=[Depends(verify_api_key)]
)


@router.get("", response_model=list[TaskResponse])
def get_tasks() -> list[TaskResponse]:
    """Get all tasks."""
    pages = query_all_pages()
    return [map_notion_page_to_task(page) for page in pages]


@router.post("", response_model=TaskResponse)
def post_task(body: TaskCreateRequest) -> TaskResponse:
    """Create a new task."""
    properties = map_task_create_to_notion_properties(body)
    created_page = create_page(properties)
    return map_notion_page_to_task(created_page)
