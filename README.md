# Notion Task Scheduler API

A FastAPI application that connects to a Notion database and provides a REST API for managing tasks.

## Features

- **GET /api/tasks** — Retrieve all tasks from the Notion database
- **POST /api/tasks** — Create a new task in the Notion database
- **GET /api/health** — Health check endpoint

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

Copy the example env file and fill in your Notion credentials:

```bash
cp .env.example .env
```

| Variable | Description |
|---|---|
| `NOTION_API_KEY` | Your Notion integration API key |
| `NOTION_DATA_SOURCE_ID` | The ID of your Notion database |

### 3. Run the development server

```bash
uvicorn api.app:app --reload
```

The API will be available at `http://localhost:8000`.

API documentation is auto-generated at `http://localhost:8000/docs`.

## Deployment

This project includes a `vercel.json` for deployment on [Vercel](https://vercel.com/) with Python 3.12 runtime.
