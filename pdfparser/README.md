# PDF Parser API

Reference: https://github.com/opendataloader-project/opendataloader-pdf

This project provides a FastAPI-based API to convert PDF files into Markdown using the `opendataloader-pdf` library.

## Prerequisites

- **Python 3.12+**
- **Java 11+** (Required by `opendataloader-pdf`)

## Installation

1. Install dependencies:
   ```bash
   pip install fastapi uvicorn python-multipart opendataloader-pdf
   ```
   Or if using `uv` or `poetry` (assuming `pyproject.toml` configuration):
   ```bash
   uv sync
   # or
   poetry install
   ```

2. Verify Java installation:
   ```bash
   java -version
   ```

## Running the Server

Start the API server:
```bash
python main.py
```
Or use `uvicorn` directly:
```bash
uvicorn main:app --reload
```

The server will start at `http://0.0.0.0:8000`.

## API Usage

### Convert PDF to Markdown

**Endpoint:** `POST /convert`

**Example using `curl`:**
```bash
curl -X POST -F "file=@your_document.pdf" http://localhost:8000/convert
```

**Response:**
```json
{
  "filename": "your_document.pdf",
  "markdown": "# Document Title\n\nContent..."
}
```

## Testing

### Mock Test (No Dependencies)
Run the included mock test to verify API logic (does not require Java or `opendataloader-pdf`):
```bash
python -m unittest test_main_mocked.py
```

### Integration Test
Run the full integration test (requires `opendataloader-pdf` and Java installed):
```bash
python -m unittest test_integration.py
```
