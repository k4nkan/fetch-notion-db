"""Shared dependencies for the API."""

from fastapi import Header, HTTPException
from api.config import PASSWORD


def verify_api_key(x_api_key: str = Header()) -> None:
    """Check that the X-API-Key header matches the PASSWORD env variable.

    Raises 401 if the header is missing or wrong.
    This function is used as a FastAPI dependency — FastAPI automatically
    extracts the header and calls this function before the route handler.
    """
    if x_api_key != PASSWORD:
        raise HTTPException(status_code=401, detail="Invalid API key")
