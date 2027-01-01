#!/usr/bin/env python3
"""Local GitHub-style Markdown viewer for the library (stdlib only).

Usage (run from the library folder):
    python agents/scripts/md_viewer.py --folder .
    python agents/scripts/md_viewer.py --folder . --open
    python agents/scripts/md_viewer.py --folder seasons/<season> --port 8787 --start <file>

It never stops another program. If the port is taken, it uses the next free one, and if a viewer for the same
folder is already running, --open just opens that one.

Serves the library folder on http://127.0.0.1:<port>/ and the large files next to it, nothing else:

    /                      viewer page (GitHub-style markdown rendering)
    /api/tree?dir=<rel>    list .md files under <rel> (default: --folder; dir= for the whole library)
    /api/file?path=<rel>   raw markdown text of one file
    /raw/<rel>             raw asset bytes (images, SVG, ...)
Markdown is rendered in the browser with marked + github-markdown-css (jsdelivr CDN).
"""
import argparse
import json
import mimetypes
import socket
import sys
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML_FILE = HERE / "md_viewer.html"


REPO = HERE.parents[1]  # the library folder: <library>/agents/scripts/md_viewer.py
LARGE = REPO.parent / "FRClibrary-LargeFiles"  # large files kept next to the library; links to them also work
DEFAULT_PORT = 8787

MIME_EXTRA = {
    ".md": "text/markdown; charset=utf-8",
    ".svg": "image/svg+xml",
    ".webp": "image/webp",
    ".avif": "image/avif",
    ".json": "application/json; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
}


def rel_to_repo(p: Path) -> str:
    return p.resolve().relative_to(REPO).as_posix()


def safe_target(rel: str):
    """Resolve a repo-relative path; return None if it escapes the repo root."""
    rel = (rel or "").replace("\\", "/").lstrip("/")
    base = LARGE if rel.split("/")[0] == LARGE.name else REPO
    try:
        target = (base.parent / rel if base is LARGE else base / rel).resolve()
        target.relative_to(base)
        return target
    except Exception:
        return None


def resolve_folder(arg: str):
    """Return (folder_rel, start_rel) for the --folder argument."""
    cand = Path(arg)
    if not cand.is_absolute():
        cand = (Path.cwd() / cand).resolve()
    if not cand.exists():
        cand = (REPO / arg).resolve()
    try:
        cand.relative_to(REPO)
    except Exception:
        sys.exit(f"--folder must be inside the library: {REPO}")
    if cand.is_file():
        return rel_to_repo(cand.parent), rel_to_repo(cand)
    return rel_to_repo(cand), ""


class Handler(BaseHTTPRequestHandler):
    server_version = "md-viewer/1.0"
    folder_rel = ""
    start_rel = ""

    def log_message(self, fmt, *args):
        if "/api/" in (args[0] if args else ""):
            return
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, code, body: bytes, ctype: str, cache: str = "no-cache"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _json(self, obj, code=200):
        self._send(code, json.dumps(obj).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(parsed.path)
        qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)

        if path in ("/", "/index.html"):
            try:
                html = HTML_FILE.read_text(encoding="utf-8")
            except OSError:
                self._send(500, b"md_viewer.html not found next to md_viewer.py", "text/plain; charset=utf-8")
                return
            start = self.start_rel
            if not start or safe_target(start) is None or not safe_target(start).exists():
                # default: the folder's README, then its game summary, else first markdown file
                folder = safe_target(self.folder_rel)
                names = ("README.md", "game-summary.md")
                pick = next((folder / n for n in names if (folder / n).exists()), None) if folder and folder.is_dir() else None
                if pick is None:
                    cands = sorted(p for p in (folder.rglob("*.md") if folder else []) if p.is_file())
                    pick = cands[0] if cands else None
                start = rel_to_repo(pick) if pick else ""
            cfg = {"folder": self.folder_rel, "start": start}
            html = html.replace("/*__MDV_CONFIG__*/{}", json.dumps(cfg))
            self._send(200, html.encode("utf-8"), "text/html; charset=utf-8")
            return

        if path == "/api/info":
            self._json({"app": "md-viewer", "repo": str(REPO), "folder": self.folder_rel})
            return

        if path == "/api/tree":
            if "dir" in qs:
                d = qs["dir"][0]
            else:
                d = self.folder_rel
            target = safe_target(d)
            files = []
            if target is not None and target.is_dir():
                files = sorted(rel_to_repo(p) for p in target.rglob("*.md") if p.is_file())
            self._json({"dir": d, "files": files})
            return

        if path == "/api/file":
            rel = (qs.get("path", [""])[0] or "")
            target = safe_target(rel)
            if target is None or not target.is_file():
                self._send(404, b"not found", "text/plain; charset=utf-8")
                return
            try:
                text = target.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                self._send(500, str(exc).encode("utf-8"), "text/plain; charset=utf-8")
                return
            self._send(200, text.encode("utf-8"), "text/markdown; charset=utf-8")
            return

        if path.startswith("/raw/"):
            rel = path[len("/raw/"):]
            target = safe_target(rel)
            if target is None or not target.is_file():
                self._send(404, b"not found", "text/plain; charset=utf-8")
                return
            ext = target.suffix.lower()
            ctype = MIME_EXTRA.get(ext) or mimetypes.guess_type(str(target))[0] or "application/octet-stream"
            try:
                data = target.read_bytes()
            except OSError as exc:
                self._send(500, str(exc).encode("utf-8"), "text/plain; charset=utf-8")
                return
            self._send(200, data, ctype, cache="private, max-age=60")
            return

        self._send(404, b"not found", "text/plain; charset=utf-8")


def in_use(host, port):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex((host, port)) == 0


def same_viewer(host, port, folder_rel):
    """True if a viewer for this library and folder already answers on the port."""
    try:
        with urllib.request.urlopen(f"http://{host}:{port}/api/info", timeout=1) as r:
            info = json.load(r)
        return info.get("app") == "md-viewer" and info.get("repo") == str(REPO) and info.get("folder") == folder_rel
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser(description="Local GitHub-style Markdown viewer.")
    ap.add_argument("--folder", default=".", help="folder to list in the sidebar (default: the current folder)")
    ap.add_argument("--start", default="", help="file to open first (library-relative or relative to --folder)")
    ap.add_argument("--port", type=int, default=DEFAULT_PORT)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--open", action="store_true", help="open the page in the browser")
    args = ap.parse_args()

    folder_rel, start_rel = resolve_folder(args.folder)
    if args.start:
        s = args.start.replace("\\", "/")
        cand = safe_target(f"{folder_rel}/{s}") if not s.startswith(folder_rel + "/") else safe_target(s)
        if cand is not None and cand.exists():
            start_rel = rel_to_repo(cand)
        else:
            print(f"warning: --start not found: {args.start}", file=sys.stderr)

    Handler.folder_rel = folder_rel
    Handler.start_rel = start_rel

    port = args.port
    while in_use(args.host, port):
        if args.open and same_viewer(args.host, port, folder_rel):
            print(f"Already running: http://{args.host}:{port}/", flush=True)
            webbrowser.open(f"http://{args.host}:{port}/")
            return
        port += 1
        if port > args.port + 50:
            sys.exit("No free port found. Choose one with --port.")
    if port != args.port:
        print(f"Port {args.port} is in use by another program, so using {port}.", flush=True)

    httpd = _ReusableThreadingHTTPServer((args.host, port), Handler)
    print(f"Markdown viewer: http://{args.host}:{port}/  (folder: {folder_rel})", flush=True)
    if args.open:
        webbrowser.open(f"http://{args.host}:{port}/")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


class _ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    main()

