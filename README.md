# Notion Task Scheduler API

A FastAPI application that connects to a Notion database and provides a REST API for managing tasks.

## Features

- **GET /api/tasks** — Retrieve all tasks from the Notion database
- **POST /api/tasks** — Create a new task in the Notion database
- **GET /api/health** — Health check endpoint (no auth required)
- **API Key authentication** — All task endpoints are protected by `X-API-Key` header

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — Web framework
- [Pydantic](https://docs.pydantic.dev/) — Data validation
- [Requests](https://requests.readthedocs.io/) — HTTP client for Notion API
- [Uvicorn](https://www.uvicorn.org/) — ASGI server

## Project Structure

```
api/
├── app.py                 # FastAPI application entry point
├── config.py              # Environment variables and validation
├── dependencies.py        # Shared dependencies (auth)
├── routes/
│   └── tasks.py           # Task API endpoints
├── services/
│   └── notion_client.py   # Notion API client
├── mappers/
│   └── task_mapper.py     # Notion ↔ API data mapping
└── schemas/
    └── task.py            # Pydantic request/response models
```

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Copy the example env file and fill in your credentials:

```bash
cp .env.example .env
```

| Variable | Description |
|---|---|
| `NOTION_API_KEY` | Your Notion integration API key |
| `NOTION_DATA_SOURCE_ID` | The ID of your Notion database |
| `PASSWORD` | API key for authenticating requests |

### 3. Run the development server

```bash
uvicorn api.app:app --reload
```

The API will be available at `http://localhost:8000`.

API documentation is auto-generated at `http://localhost:8000/docs`.

## Authentication

All `/api/tasks` endpoints require the `X-API-Key` header:

```bash
# Get all tasks
curl -H "X-API-Key: your_password" http://localhost:8000/api/tasks

# Create a task
curl -X POST \
  -H "X-API-Key: your_password" \
  -H "Content-Type: application/json" \
  -d '{"title": "New Task"}' \
  http://localhost:8000/api/tasks
```

| Status | Meaning |
|---|---|
| `422` | `X-API-Key` header is missing |
| `401` | `X-API-Key` value is incorrect |
| `200` | Authenticated successfully |

## Deployment

This project includes a `vercel.json` for deployment on [Vercel](https://vercel.com/).

Make sure to add all environment variables (`NOTION_API_KEY`, `NOTION_DATA_SOURCE_ID`, `PASSWORD`) in your Vercel project settings under **Settings → Environment Variables**.
