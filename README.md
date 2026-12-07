# JobFeed API

A lightweight, Python-powered REST API for discovering fresher-friendly job opportunities through intelligent filtering, data normalization and duplicate detection.

Built as part of the **BEEP Backend Engineering Hiring Assignment**.

## Features

- Fresher eligibility detection based on minimum experience requirements.
- Case-insensitive city normalization with city alias support.
- Duplicate job detection using hash-based lookups.
- Search by city and job title.
- Case-insensitive partial keyword matching.
- Job listings sorted by posting date, newest first.
- Interactive API documentation powered by Swagger UI.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core business logic |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Pytest | Unit testing |
| JSON | Data storage |

## Project Structure

```text
job-feed/
├── data/
│   └── jobs.json
├── jobfeed/
│   └── feed.py
├── tests/
│   └── test_feed.py
├── main.py
├── requirements.txt
├── NOTES.md
├── ISSUE.md
├── .gitignore
└── README.md
```

## Getting Started

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the server

```bash
python -m uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Reference

### Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/jobs` | Retrieve fresher-friendly jobs |
| GET | `/jobs?city=Pune` | Filter jobs by city |
| GET | `/jobs?q=analyst` | Search by job title |
| GET | `/jobs?city=Pune&q=analyst` | Combine city and role filters |
| GET | `/docs` | Interactive API documentation |

### Query Parameters

| Parameter | Type | Required | Description |
|---|---|---|---|
| `city` | String | No | City name or supported alias |
| `q` | String | No | Partial job title keyword |

### Example Request

```bash
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```

The endpoint returns a JSON array of matching fresher-friendly jobs, sorted by posting date in descending order.

## Application Architecture

```text
Client Request
      |
      v
FastAPI Route Handler
      |
      v
Search & Filtering Logic
      |
      v
JSON Response
```

The API layer is separated from the core business logic to improve maintainability, reusability and independent testing.

## Bug Fixes

- Corrected experience parsing to identify the minimum required experience.
- Fixed case-sensitive city alias resolution.
- Improved duplicate detection through normalized comparison keys.

## Testing

Run the original test suite:

```bash
python -m pytest -q
```

The original assignment tests have been retained without modification.

## Design Decisions

- Retained JSON-based storage to avoid unnecessary database infrastructure.
- Used Python sets for efficient duplicate detection.
- Reused existing functions instead of duplicating business logic.
- Selected FastAPI for its lightweight architecture and automatic API documentation.

## AI Usage Disclosure

ChatGPT was used for guided implementation, debugging, code examples, technical explanations and code review. The solution was developed iteratively, with an emphasis on understanding the implementation and its underlying engineering concepts.

Additional implementation details are available in `NOTES.md`.

## Author

**Sumanth Thumma**

[GitHub](https://github.com/Sumanththumma)

Built with Python and FastAPI.
