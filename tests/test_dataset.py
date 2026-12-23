from jobfeed.feed import load, search


def test_bundled_dataset_is_complete():
    jobs = load()
    assert len(jobs) == 325
    assert len({job["id"] for job in jobs}) == 325


def test_search_on_real_data_is_sorted_and_normalized():
    found = search(load(), city="bangalore")
    assert found
    assert {job["city"] for job in found} == {"Bengaluru"}
    dates = [job["posted_on"] for job in found]
    assert dates == sorted(dates, reverse=True)
