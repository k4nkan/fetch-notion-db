"""Task mappers for the API."""

from api.schemas.task import TaskResponse, TaskCreateRequest


ESTIMATE_TO_MINUTES = {
    "- 0.5h": 30,
    "- 1h": 60,
    "- 1.5h": 90,
    "- 2h": 120,
    "-3h": 180,
    "- 4h": 240,
    "4h -": 300,
}

PRIORITY_TO_VALUE = {
    "高": 3,
    "中": 2,
    "低": 1,
}


def extract_plain_text(items: list[dict]) -> str:
    """Extract plain text from a list of rich text items."""
    return "".join(item.get("plain_text", "") for item in items)


def map_notion_page_to_task(page: dict) -> TaskResponse:
    """Map a Notion page to a task response."""
    properties = page.get("properties", {})

    title_items = properties.get("Name", {}).get("title", [])
    summary_items = properties.get("タスク概要", {}).get("rich_text", [])
    deadline_obj = properties.get("締切", {}).get("date")
    estimate_obj = properties.get("見積もり", {}).get("select")
    priority_obj = properties.get("重要度", {}).get("select")
    task_types = properties.get("タスクタイプ", {}).get("multi_select", [])
    status_obj = properties.get("ステータス", {}).get("status")

    estimate_label = estimate_obj["name"] if estimate_obj else None
    priority_label = priority_obj["name"] if priority_obj else None

    return TaskResponse(
        id=page["id"],
        title=extract_plain_text(title_items),
        summary=extract_plain_text(summary_items) or None,
        deadline=deadline_obj["start"] if deadline_obj else None,
        estimate_label=estimate_label,
        estimate_minutes=ESTIMATE_TO_MINUTES.get(estimate_label),
        priority_label=priority_label,
        priority_value=PRIORITY_TO_VALUE.get(priority_label),
        task_types=[item["name"] for item in task_types],
        status=status_obj["name"] if status_obj else None,
    )


def map_task_create_to_notion_properties(body: TaskCreateRequest) -> dict:
    """Map a task create request to Notion properties."""
    properties = {"Name": {"title": [{"text": {"content": body.title}}]}}

    if body.summary:
        properties["タスク概要"] = {"rich_text": [{"text": {"content": body.summary}}]}

    if body.deadline:
        properties["締切"] = {"date": {"start": body.deadline}}

    if body.estimate_label:
        properties["見積もり"] = {"select": {"name": body.estimate_label}}

    if body.priority_label:
        properties["重要度"] = {"select": {"name": body.priority_label}}

    if body.task_types:
        properties["タスクタイプ"] = {
            "multi_select": [{"name": name} for name in body.task_types]
        }

    if body.status:
        properties["ステータス"] = {"status": {"name": body.status}}

    return properties
