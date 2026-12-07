"""FastAPI entry point for the Beep job-search API."""
from fastapi import FastAPI, Query
from jobfeed.feed import load, search

app = FastAPI(title="Beep Job Search API", version="1.0.0")


@app.get("/jobs")
def get_jobs(city: str | None = Query(default=None), q: str | None = Query(default=None),
             fresher_only: bool = Query(default=True)):
    return search(load(), city=city, role_contains=q, fresher_only=fresher_only)
