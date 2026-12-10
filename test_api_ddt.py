import csv
import os
import time
from pathlib import Path
import pytest
import requests

BASE_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")
MAX_SECONDS = 2.0
CSV_PATH = Path(__file__).with_name("api_data.csv")


def load_rows():
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


ROWS = load_rows()


@pytest.fixture
def call():
    def _call(method, path, **kwargs):
        start = time.perf_counter()
        r = requests.request(method, BASE_URL + path, timeout=10, **kwargs)
        return r, time.perf_counter() - start

    return _call


@pytest.mark.parametrize("row", ROWS, ids=[r["test_id"] for r in ROWS])
def test_post_id_boundaries(call, row):
    r, secs = call("GET", f"/posts/{row['post_id']}")
    assert secs < MAX_SECONDS
    assert r.status_code == int(row["expected_status"])