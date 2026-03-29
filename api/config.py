"""Configuration for the API."""

import os
from dotenv import load_dotenv

load_dotenv()

NOTION_BASE_URL = "https://api.notion.com/v1"
NOTION_VERSION = "2026-03-11"
NOTION_API_KEY = os.getenv("NOTION_API_KEY")
NOTION_DATA_SOURCE_ID = os.getenv("NOTION_DATA_SOURCE_ID")
PASSWORD = os.getenv("PASSWORD")


def validate_env() -> None:
    """Validate that the environment variables are set."""
    if not NOTION_API_KEY:
        raise ValueError("NOTION_API_KEY is not set")
    if not NOTION_DATA_SOURCE_ID:
        raise ValueError("NOTION_DATA_SOURCE_ID is not set")
    if not PASSWORD:
        raise ValueError("PASSWORD is not set")
