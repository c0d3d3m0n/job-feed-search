"""HTTP API for searching the local job feed."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search


JOBS_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobFeedHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            self.send_error(404, "Not Found")
            return

        params = parse_qs(request.query)
        results = search(
            load(JOBS_PATH),
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
        )
        body = json.dumps(results).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8000), JobFeedHandler)
    print("Serving job feed at http://127.0.0.1:8000/jobs")
    server.serve_forever()


if __name__ == "__main__":
    main()
