# FastAPI Project

A simple FastAPI application.

## Getting Started

### Option 1: Using uv (Recommended)

```bash
# Install uv (if not installed)
pip install uv

# Install dependencies
uv sync

# Run the server
uv run uvicorn api:app --reload
```

### Option 2: Using pip

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install fastapi uvicorn

# Run the server
uvicorn api:app --reload
```

## Usage

Open http://127.0.0.1:8000 in your browser.

API docs: http://127.0.0.1:8000/docs
