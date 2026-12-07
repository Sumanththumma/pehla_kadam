# Job Feed API

My submission for the BEEP backend hiring task.

A simple REST API built using Python and FastAPI that filters fresher-friendly jobs from a JSON dataset of 325 job listings.

## deployment
https://pehlakadambeepdeploy.vercel.app/

## What I fixed

- Fixed case-sensitive city normalization and alias handling.
- Fixed experience parsing to consider the minimum required experience.
- Fixed case-sensitive duplicate detection.

## What I added

- Search functionality with optional city and role filters.
- Case-insensitive partial role matching.
- Sorting jobs by posted date (newest first).
- REST API endpoints using FastAPI.

I chose FastAPI since the existing codebase was written in Python, allowing me to reuse the existing functions without rewriting the business logic.

## Tech Stack

Python, FastAPI, Uvicorn and Pytest.

## How to run locally

Install the dependencies:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
python -m uvicorn main:app --reload
```

The server runs at `http://127.0.0.1:8000`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home route |
| GET | `/jobs` | Get fresher-friendly jobs |
| GET | `/jobs?city=Pune` | Filter by city |
| GET | `/jobs?q=analyst` | Filter by role |
| GET | `/jobs?city=Pune&q=analyst` | Combined search |
| GET | `/docs` | Interactive API documentation |

## Running Tests

```bash
python -m pytest -q
```

The original test cases have not been modified.

## Design Decisions

- Kept the search logic separate from the API routes for better maintainability and testing.
- Used sets for efficient duplicate detection.
- Retained JSON storage instead of introducing a database, considering the small dataset.

## AI Usage

Used ChatGPT for implementation guidance, debugging, code snippets and reviewing edge cases.

Representative prompts (summarized from my interactions):

- "Identify the root cause of the failing tests and suggest fixes without modifying the existing test cases."
- "Review my search implementation for logical errors, redundant operations and edge cases while keeping the existing project structure intact."

Additional implementation notes can be found in `NOTES.md`.
