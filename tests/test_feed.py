from jobfeed.feed import normalize_city, min_years, dedupe, search


def test_city_aliases_ignore_case():
    assert normalize_city("bangalore") == "Bengaluru"
    assert normalize_city("Bangalore") == "Bengaluru"
    assert normalize_city("PUNE") == "Pune"


def test_min_years_takes_the_lowest_number():
    assert min_years("0-2 yrs") == 0
    assert min_years("1-3 years") == 1
    assert min_years("5+ years") == 5


def test_dedupe_ignores_case_and_tracking_params():
    a = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "url": "https://x/1"}
    b = {"company": "Acme Labs", "title": "DATA ANALYST", "city": "pune", "url": "https://x/1?utm_source=feed"}
    assert len(dedupe([a, b])) == 1


def test_search_filters_and_sorts_newest_first():
    jobs = [
        {"company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-01-01"},
        {"company": "B", "title": "Backend Engineer", "city": "Pune", "experience": "Fresher", "posted_on": "2026-02-01"},
        {"company": "C", "title": "Data Analyst", "city": "Mumbai", "experience": "3-5 years", "posted_on": "2026-03-01"},
    ]
    found = search(jobs, city="pune", role_contains="analyst")
    assert [j["company"] for j in found] == ["A"]
    assert found[0]["city"] == "Pune"


def test_search_can_include_non_fresher_jobs():
    jobs = [{"company": "A", "title": "Analyst", "city": "Delhi", "experience": "3-5 years", "posted_on": "2026-01-01"}]
    assert len(search(jobs, fresher_only=False)) == 1
    assert search(jobs) == []
