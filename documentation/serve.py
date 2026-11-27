"""Read-only, loopback-only documentation server; Python standard library only."""
import argparse
import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent

def documents():
    paths = [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]
    return [{"path": f.relative_to(ROOT).as_posix(), "text": f.read_text(encoding="utf-8")} for f in paths if f.is_file() and f.resolve().is_relative_to(ROOT)]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = unquote(urlsplit(self.path).path)
        if path == "/api/documents":
            self.send_content(json.dumps(documents()).encode(), "application/json; charset=utf-8")
            return
        allowed = {"/": "index.html", "/index.html": "index.html", "/app.js": "app.js", "/style.css": "style.css"}
        file = SITE / allowed[path] if path in allowed else None
        if path in {"/media/milestone-1-window.png", "/media/milestone-2-loop.png", "/media/milestone-3-player.png", "/media/milestone-4-jump.png", "/media/milestone-5-platforms.png", "/media/milestone-6-coins.png", "/media/milestone-7-enemy.png", "/media/milestone-8-health.png", "/media/milestone-9-game-over.png", "/media/milestone-9-restart.png", "/media/milestone-10-exit.png", "/media/milestone-10-victory.png", "/media/milestone-11-projectile.png", "/media/milestone-12-meadow.png", "/media/milestone-12-jump.png", "/media/milestone-12-projectile.png", "/media/milestone-12-victory.png", "/media/milestone-12-game-over.png", "/media/final-qa-native.png"}:
            file = ROOT / "docs/screenshots" / path.rsplit("/", 1)[-1]
        if path in {"/data/milestone-2-native-results.json", "/data/milestone-3-native-results.json", "/data/milestone-4-native-results.json", "/data/milestone-4-native-attempt1.json", "/data/milestone-5-native-results.json", "/data/milestone-6-native-results.json", "/data/milestone-7-native-results.json", "/data/milestone-8-native-results.json", "/data/milestone-9-native-results.json", "/data/milestone-10-native-results.json", "/data/milestone-11-native-results.json", "/data/milestone-12-native-results.json", "/data/final-native-results.json", "/data/final-ce-native-results.json", "/data/final-native-attempt3.json", "/data/final-fresh-native-results.json", "/data/final-npm-audit.json", "/data/final-repository-audit.json", "/data/final-documentation-results.json", "/data/final-native-attempt1.json", "/data/final-native-attempt2.json", "/data/final-fresh-native-attempt1.json", "/data/milestone-11-native-attempt1.json", "/data/milestone-11-native-attempt2.json", "/data/milestone-11-native-attempt3.json", "/data/milestone-11-native-attempt4.json"}:
            file = ROOT / "docs/testing" / path.rsplit("/", 1)[-1]
        if path.startswith("/vendor/"):
            candidate = (SITE / "node_modules" / path[len("/vendor/"):]).resolve()
            if candidate.is_relative_to(SITE / "node_modules") and candidate.suffix in {".js", ".mjs", ".css", ".woff", ".woff2"}:
                file = candidate
        if file is None or not file.is_file():
            self.send_error(404)
            return
        content_type = "text/javascript" if file.suffix in {".js", ".mjs"} else mimetypes.guess_type(file)[0] or "application/octet-stream"
        self.send_content(file.read_bytes(), content_type)

    def send_content(self, data, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not (SITE / "node_modules/mermaid/dist/mermaid.esm.min.mjs").is_file():
        parser.error("Missing website libraries. Run: npm ci --prefix documentation (from the repository root).")
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Documentation: http://127.0.0.1:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
