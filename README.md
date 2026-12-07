# Beep Engineering Assessment — Backend Track

A small fresher-friendly job feed with a Python search function and a FastAPI endpoint.

## Setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest -q
```

## Run the API

```bash
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for interactive API documentation.

### Endpoint

`GET /jobs?city=Pune&q=analyst&fresher_only=true`

- `city` is optional and matches normalized city names/aliases.
- `q` is an optional case-insensitive substring of the job title.
- `fresher_only` defaults to `true`; set it to `false` to include all experience levels.
- Results are deduplicated and sorted by `posted_on` newest first.

The bundled dataset contains all 325 fictional job listings supplied with the assessment. It is stored in a compact gzip/base64 JSON wrapper to keep the repository upload small; `jobfeed.feed.load()` transparently decodes it and returns the original list of job records.
