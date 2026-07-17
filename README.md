# Tri9T AI Backend Assignment

## Overview

This project is a FastAPI-based backend application that processes technical manuals written in Markdown, stores them in a SQLite database, compares document versions, detects stale content, manages user selections, and generates software QA test cases using the Google Gemini API.

---

## Features

- Markdown document ingestion
- Hierarchical document parsing
- SQLite database integration using SQLAlchemy
- SHA-256 hash generation for document nodes
- Document version comparison
- Staleness detection
- Browse document sections
- Search document content
- Create and manage selections
- AI-powered QA test case generation using Google Gemini
- Swagger API documentation

---

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Google Gemini API
- Pydantic
- Uvicorn
- python-dotenv

---

## Project Structure

```
assignment/
│
├── app/
│   ├── api/
│   │   ├── browse.py
│   │   ├── generate.py
│   │   ├── ingest.py
│   │   ├── selection.py
│   │   ├── staleness.py
│   │   └── version.py
│   │
│   ├── database/
│   │   └── database.py
│   │
│   ├── models/
│   │   └── models.py
│   │
│   ├── services/
│   │   ├── hashing.py
│   │   ├── ingestion.py
│   │   ├── llm.py
│   │   ├── parser.py
│   │   ├── staleness.py
│   │   └── versioning.py
│   │
│   └── tests/
│       └── test_parser.py
│
├── data/
│   ├── ct200_manual.md
│   └── ct200_manual_v2.md
│
├── main.py
├── requirements.txt
├── README.md
├── approach.md
└── tri9t.db
```

---

## Installation

### Clone the repository

```bash
git clone <repository_url>
cd assignment
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install fastapi uvicorn sqlalchemy pydantic python-dotenv google-generativeai markdown pytest
```

---

## Environment Variables

Create a `.env` file in the project root.

```
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

Server

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Document

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /ingest | Parse and store markdown document |

---

### Browse

| Method | Endpoint |
|---------|----------|
| GET | /browse/sections |
| GET | /browse/node/{id} |
| GET | /browse/search |

---

### Version Comparison

| Method | Endpoint |
|---------|----------|
| GET | /version/compare |

---

### Selection

| Method | Endpoint |
|---------|----------|
| POST | /selection/create |
| GET | /selection/{id} |
| DELETE | /selection/{id} |

---

### Staleness Detection

| Method | Endpoint |
|---------|----------|
| GET | /staleness |

---

### AI Test Generation

| Method | Endpoint |
|---------|----------|
| POST | /generate/{node_id} |

---

## Database Tables

- Document
- DocumentVersion
- Node
- Selection
- SelectionNode
- GeneratedTestCase

---

## Workflow

1. Parse Markdown document.
2. Create hierarchical nodes.
3. Generate SHA-256 hash for each node.
4. Store data in SQLite.
5. Compare document versions.
6. Detect stale content.
7. Create user selections.
8. Generate AI-based QA test cases.

---

## Testing

Run unit tests

```bash
python -m pytest
```

---

## Known Limitations

- AI test case generation depends on a valid Google Gemini API key.
- Requests may fail if the free-tier API quota is exhausted.
- Version comparison currently matches nodes by heading.

---

## Future Improvements

- PDF document support
- Authentication and authorization
- Export generated test cases
- Background task processing
- Improved semantic version comparison
- Better AI prompt optimization

---

## Author

Deeksha K V

Information Science and Engineering

CMR Institute of Technology