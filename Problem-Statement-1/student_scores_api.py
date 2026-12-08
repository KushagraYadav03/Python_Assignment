
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit


students = [
    {"student_id": 1, "student": {"full_name": "Aarav Sharma"}, "score": 88},
    {"student_id": 2, "student": {"full_name": "Diya Patel"}, "score": 76},
    {"student_id": 3, "student": {"full_name": "Kabir Singh"}, "score": 92},
    {"student_id": 4, "student": {"full_name": "Ananya Gupta"}, "score": 81},
    {"student_id": 5, "student": {"full_name": "Ishaan Verma"}, "score": 69}
]


class StudentHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        path = urlsplit(self.path).path

        if path == "/student_performances":
            data = json.dumps(students).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()

            self.wfile.write(data)

        else:
            self.send_error(404, "Endpoint not found")


def main():
    server = HTTPServer(("127.0.0.1", 8000), StudentHandler)

    print("Server started at http://127.0.0.1:8000")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        server.server_close()


if __name__ == "__main__":
    main()
