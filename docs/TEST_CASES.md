# Test Cases

| ID | Area | Scenario | Expected result |
|----|------|----------|-----------------|
| TC01 | GET | Get all posts | 200, list of 100 |
| TC02 | GET | Get post 1 / 50 / 100 | 200, fields userId, id, title, body with correct types |
| TC03 | GET | Check Content-Type header | application/json |
| TC04 | GET | Response time of /posts | under 3 seconds |
| TC05 | GET | Filter posts by userId=1 | 10 posts, all userId 1 |
| TC06 | GET | Comments of post 1 | 5 comments, valid emails, postId 1 |
| TC07 | GET | Get users | 10 users, unique ids, emails contain @ |
| TC08 | GET | Filter todos by completed=true | all items completed |
| TC09 | Negative | Get post 0 / 101 / 9999 | 404 |
| TC10 | Negative | Unknown endpoint | 404 |
| TC11 | POST | Create post with valid data | 201, data echoed, id returned |
| TC12 | POST | Short, long (500 chars), special-character title | 201, title unchanged |
| TC13 | POST | Empty title and body | 201 (observation, see BUG_REPORTS) |
| TC14 | PUT | Replace post 1 | 200, updated title |
| TC15 | PATCH | Change title only | 200, title updated, other fields kept |
| TC16 | DELETE | Delete post 1 | 200 |
