import pytest
import requests


BASE = "https://httpbin.org"


def test_get_ok():
    r = requests.get(f"{BASE}/get", params={"q": "pytest"}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["args"]["q"] == "pytest"


def test_post_json():
    payload = {"name": "test"}
    r = requests.post(f"{BASE}/post", json=payload, timeout=10)
    assert r.status_code == 200
    assert r.json()["json"] == payload


@pytest.fixture
def api_client():
    s = requests.Session()
    s.headers.update({"User-Agent": "pytest-demo"})
    return s


def test_with_session(api_client):
    r = api_client.get(f"{BASE}/headers", timeout=10)
    assert r.status_code == 200