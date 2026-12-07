"""Utilities for loading, normalizing, and searching the fictional job feed."""
import json
import re
from pathlib import Path

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}


def load(path=None):
    """Load job records; default to this project's data/jobs.json."""
    data_path = Path(path) if path is not None else Path(__file__).resolve().parent.parent / "data" / "jobs.json"
    with data_path.open(encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize whitespace, casing, and known city aliases."""
    if city is None:
        return None
    cleaned = " ".join(str(city).strip().split())
    if not cleaned:
        return ""
    return CITY_ALIASES.get(cleaned.casefold(), cleaned.title())


def min_years(experience):
    """Return the minimum years accepted; fresher/intern roles count as zero."""
    if not experience:
        return None
    e = str(experience).strip().casefold()
    if "fresher" in e or "intern" in e:
        return 0
    numbers = re.findall(r"\\d+(?:\\.\\d+)?", e)
    return float(numbers[0]) if numbers and "." in numbers[0] else (int(numbers[0]) if numbers else None)


def is_fresher(job):
    years = min_years(job.get("experience", ""))
    return years is not None and years <= 1


def _normalized_key(value):
    return " ".join(str(value or "").split()).casefold()


def dedupe(jobs):
    """Keep the first occurrence of each company/title/city posting, ignoring case."""
    seen, out = set(), []
    for job in jobs:
        key = (_normalized_key(job.get("company")), _normalized_key(job.get("title")),
               _normalized_key(normalize_city(job.get("city", ""))))
        if key not in seen:
            seen.add(key)
            out.append(job)
    return out


def fresher_feed(jobs):
    return [dict(job, city=normalize_city(job.get("city", "")))
            for job in dedupe(jobs) if is_fresher(job)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter by city and title substring; return newest postings first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(job, city=normalize_city(job.get("city", ""))) for job in dedupe(jobs)
    ]
    if city:
        wanted = normalize_city(city).casefold()
        results = [j for j in results if normalize_city(j.get("city", "")).casefold() == wanted]
    if role_contains:
        needle = str(role_contains).strip().casefold()
        results = [j for j in results if needle in str(j.get("title", "")).casefold()]
    return sorted(results, key=lambda j: str(j.get("posted_on", "")), reverse=True)
