# Bug Reports / Observations

## OBS-01: POST /posts accepts empty title and body

- **Severity:** Medium (missing input validation)
- **Endpoint:** `POST /posts`
- **Steps:**
  1. Send `POST /posts` with body `{"title": "", "body": "", "userId": 1}`
- **Expected:** 400 or 422 with a validation message
- **Actual:** 201 Created, response contains the empty values and a new id
- **Test:** `test_create_post_with_empty_body_is_accepted`
- **Note:** JSONPlaceholder is a fake API that does not save data, so this is expected for a mock. In a real product this would be a validation bug.

## OBS-02: Created data is not persisted

- **Severity:** Low (documented behaviour)
- **Steps:** `POST /posts`, then `GET /posts/101`
- **Expected:** the new post is returned
- **Actual:** 404, because the API only simulates writes
- **Impact:** write tests can only check the response, not the stored data
