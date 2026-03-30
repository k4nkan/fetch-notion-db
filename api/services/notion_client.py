"""notion client for the API."""

import requests
from api.config import (
    NOTION_API_KEY,
    NOTION_DATA_SOURCE_ID,
    NOTION_VERSION,
    NOTION_BASE_URL,
)

HEADERS = {
    "Authorization": f"Bearer {NOTION_API_KEY}",
    "Content-Type": "application/json",
    "Notion-Version": NOTION_VERSION,
}


def query_all_pages() -> list[dict]:
    """Query all pages from the data source."""
    url = f"{NOTION_BASE_URL}/data_sources/{NOTION_DATA_SOURCE_ID}/query"
    all_pages = []
    next_cursor = None

    while True:
        payload = {
            "filter": {
                "or": [
                    {
                        "property": "ステータス",
                        "status": {
                            "equals": "Not started"
                        }
                    },
                    {
                        "property": "ステータス",
                        "status": {
                            "equals": "In progress"
                        }
                    }
                ]
            }
        }
        if next_cursor:
            payload["start_cursor"] = next_cursor

        response = requests.post(url, headers=HEADERS, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()

        all_pages.extend(data.get("results", []))

        if not data.get("has_more"):
            break

        next_cursor = data.get("next_cursor")

    return all_pages


def create_page(properties: dict) -> dict:
    """Create a new page in the data source."""
    url = f"{NOTION_BASE_URL}/pages"

    payload = {
        "parent": {
            "type": "data_source_id",
            "data_source_id": NOTION_DATA_SOURCE_ID,
        },
        "properties": properties,
    }

    response = requests.post(url, headers=HEADERS, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()
