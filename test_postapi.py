
import requests

BASE = "https://jsonplaceholder.typicode.com"

def test_create_post_returns_201():
    data = {
        "title": "Testing",
        "body": "This is a test post",
        "userId": 1
    }
    r = requests.post(f"{BASE}/posts", json=data)
    assert r.status_code == 201

def test_create_post_has_title():
    data = {
        "title": "Testing",
        "body": "This is a test post",
        "userId": 1
    }
    r = requests.post(f"{BASE}/posts", json=data)
    assert r.json()["title"] == "Testing"

def test_create_post_has_user_id():
    data = {
        "title": "Testing",
        "body": "This is a test post",
        "userId": 1
    }
    r = requests.post(f"{BASE}/posts", json=data)
    assert r.json()["userId"] == 1
