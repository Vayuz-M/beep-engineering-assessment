"""Utilities for loading, normalizing, and searching the fictional job feed."""
import base64
import gzip
import base64
import gzip
import json
import re
from pathlib import Path

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path=None):
    """Load job records, including the compact repository representation."""
    data_path = Path(path) if path is not None else Path(__file__).resolve().parent.parent / "data" / "jobs.json"
    with data_path.open(encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict) and data.get("_encoding") == "gzip+base64":
        raw = gzip.decompress(base64.b64decode(data["_payload"]))
        data = json.loads(raw.decode("utf-8"))
    return data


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
    numbers = re.findall(r"\d+(?:\.\d+)?", e)
    if not numbers:
        return None
    return float(numbers[0]) if "." in numbers[0] else int(numbers[0])


def is_fresher(job):
    years = min_years(job.get("experience", ""))
    return years is not None and years <= 1


def _normalized_key(value):
    return " ".join(str(value or "").split()).casefold()


def dedupe(jobs):
    """Keep the first occurrence of each company/title/city posting, ignoring case."""
    seen, out = set(), []
    for job in jobs:
        key = (
            _normalized_key(job.get("company")),
            _normalized_key(job.get("title")),
            _normalized_key(normalize_city(job.get("city", ""))),
        )
        if key not in seen:
            seen.add(key)
            out.append(job)
    return out


def fresher_feed(jobs):
    """Return deduplicated fresher-friendly jobs with normalized city names."""
    return [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter by city and title substring; return newest postings first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in dedupe(jobs)
    ]
    if city:
        wanted_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if normalize_city(job.get("city", "")).casefold() == wanted_city
        ]
    if role_contains:
        needle = str(role_contains).strip().casefold()
        results = [
            job for job in results
            if needle in str(job.get("title", "")).casefold()
        ]
    return sorted(results, key=lambda job: str(job.get("posted_on", "")), reverse=True)
