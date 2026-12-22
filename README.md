# API Testing with Pytest

Automated REST API tests written in Python (Pytest + Requests) against the free practice API [JSONPlaceholder](https://jsonplaceholder.typicode.com). Runs on every push through GitHub Actions and publishes an HTML report.

## What is tested (22 tests)
- **GET**: list size, single-resource schema and data types, filters (`?userId=`, `?completed=`), nested route (`/posts/1/comments`), email format, unique IDs, JSON content-type, response time under 3 s
- **POST**: status 201, response echoes the request, data-driven cases (short, long, special-character titles)
- **PUT / PATCH / DELETE**: status codes and updated fields
- **Negative**: IDs outside the valid range (0, 101, 9999) and unknown endpoint return 404
- **Observation**: API accepts an empty POST body (see `docs/BUG_REPORTS.md`)

## Run locally
```bash
pip install -r requirements.txt
pytest --html=report.html --self-contained-html
```
Use another server: `BASE_URL=http://localhost:3000 pytest`

## Structure
```
tests/conftest.py        API client wrapper + fixture
tests/test_posts_api.py  test cases
docs/TEST_CASES.md       test case table
docs/BUG_REPORTS.md      observation write-up
.github/workflows/       CI pipeline
```

## Tech
Python, Pytest, Requests, pytest-html, GitHub Actions
