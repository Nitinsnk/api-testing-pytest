"""API tests for the /posts, /comments, /users and /todos endpoints.

Target: JSONPlaceholder (a free practice API). Override with BASE_URL env var.
"""
import re

import pytest

POST_KEYS = {"userId": int, "id": int, "title": str, "body": str}


# ---------- GET: read ----------

@pytest.mark.smoke
def test_get_all_posts_returns_100(api):
    r = api.get("/posts")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    assert len(r.json()) == 100


@pytest.mark.parametrize("post_id", [1, 50, 100])  # first, middle, last (boundary)
def test_get_single_post_has_correct_schema(api, post_id):
    r = api.get(f"/posts/{post_id}")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == post_id
    for key, expected_type in POST_KEYS.items():
        assert key in data, f"missing field: {key}"
        assert isinstance(data[key], expected_type), f"wrong type for {key}"


def test_response_is_json(api):
    r = api.get("/posts/1")
    assert "application/json" in r.headers["Content-Type"]


def test_response_time_is_acceptable(api):
    r = api.get("/posts")
    assert r.elapsed.total_seconds() < 3, "GET /posts took longer than 3 seconds"


def test_filter_posts_by_user_id(api):
    r = api.get("/posts", params={"userId": 1})
    assert r.status_code == 200
    posts = r.json()
    assert len(posts) == 10
    assert all(p["userId"] == 1 for p in posts)


def test_comments_belong_to_the_requested_post(api):
    r = api.get("/posts/1/comments")
    assert r.status_code == 200
    comments = r.json()
    assert len(comments) == 5
    assert all(c["postId"] == 1 for c in comments)
    assert all(re.match(r"[^@\s]+@[^@\s]+\.[^@\s]+", c["email"]) for c in comments)


def test_users_have_unique_ids_and_valid_emails(api):
    r = api.get("/users")
    assert r.status_code == 200
    users = r.json()
    assert len(users) == 10
    ids = [u["id"] for u in users]
    assert len(ids) == len(set(ids)), "duplicate user ids found"
    assert all("@" in u["email"] for u in users)


def test_filter_todos_by_completed_status(api):
    r = api.get("/todos", params={"completed": "true"})
    assert r.status_code == 200
    assert len(r.json()) > 0
    assert all(t["completed"] is True for t in r.json())


# ---------- GET: negative ----------

@pytest.mark.negative
@pytest.mark.parametrize("bad_id", [0, 101, 9999])  # outside the valid range 1-100
def test_get_post_outside_valid_range_returns_404(api, bad_id):
    r = api.get(f"/posts/{bad_id}")
    assert r.status_code == 404


@pytest.mark.negative
def test_unknown_endpoint_returns_404(api):
    r = api.get("/this-endpoint-does-not-exist")
    assert r.status_code == 404


# ---------- POST: create ----------

def test_create_post_returns_201_and_echoes_data(api):
    payload = {"title": "QA test post", "body": "created by pytest", "userId": 1}
    r = api.post("/posts", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data


@pytest.mark.parametrize(
    "payload",
    [
        {"title": "a", "body": "min length title", "userId": 1},
        {"title": "x" * 500, "body": "very long title", "userId": 2},
        {"title": "Special chars <>&\"' ✓", "body": "unicode and symbols", "userId": 3},
    ],
    ids=["short-title", "long-title", "special-characters"],
)
def test_create_post_data_driven(api, payload):
    r = api.post("/posts", json=payload)
    assert r.status_code == 201
    assert r.json()["title"] == payload["title"]


@pytest.mark.negative
@pytest.mark.observation
def test_create_post_with_empty_body_is_accepted(api):
    """OBSERVATION: the API returns 201 even when title and body are empty.
    A real product would normally reject this with 400/422 (see docs/BUG_REPORTS.md)."""
    r = api.post("/posts", json={"title": "", "body": "", "userId": 1})
    assert r.status_code == 201


# ---------- PUT / PATCH: update ----------

def test_put_replaces_the_post(api):
    payload = {"id": 1, "title": "updated title", "body": "updated body", "userId": 1}
    r = api.put("/posts/1", json=payload)
    assert r.status_code == 200
    assert r.json()["title"] == "updated title"
    assert r.json()["id"] == 1


def test_patch_changes_only_the_given_field(api):
    r = api.patch("/posts/1", json={"title": "patched title"})
    assert r.status_code == 200
    data = r.json()
    assert data["title"] == "patched title"
    assert data["id"] == 1
    assert "body" in data  # other fields are kept


# ---------- DELETE ----------

def test_delete_post_returns_200(api):
    r = api.delete("/posts/1")
    assert r.status_code == 200
