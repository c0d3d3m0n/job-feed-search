Broke: experience ranges used their upper bound; city aliases and duplicate keys were case-sensitive.
Changed: parse the lowest experience value, canonicalize cities, and deduplicate company/title/city case-insensitively.
Added `search(jobs, city=None, role_contains=None, fresher_only=True)` and a standard-library `GET /jobs` endpoint.
Results are JSON sorted newest first; run locally with `python -m jobfeed.server` at `http://127.0.0.1:8000`.
Verified: `pytest -q` passes (3 tests); the endpoint smoke test returned HTTP 200.
Threw away: a framework dependency in favor of the standard library. No live deployment was created.
