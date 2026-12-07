# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests with `pytest -q`. See `ISSUE.md` for the completed task requirements.

Run the backend API from the project root with `python -m jobfeed.server`.
It serves `GET /jobs` on `http://127.0.0.1:8000`; optional `city` and `q`
parameters filter the fresher feed, for example `/jobs?city=Pune&q=analyst`.
