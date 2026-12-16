#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown"]
# ///
"""Browse this repo in a web browser: Markdown as pages, folders as lists, files to download.

It reads the files as they are on disk at each request, so there is nothing to build and an
edit shows on the next reload. It listens on this computer only (127.0.0.1) and only reads.

    uv run web/app.py [port]        # default 8739, then open http://127.0.0.1:8739/

It can also write the whole site out as plain files, for a host that only serves files:

    uv run web/app.py --export _site [--base /learn]     # --base: the folder the site sits in
"""
import html
import mimetypes
import re
import shutil
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parent.parent
PORT = 8739
BASE = ""        # set by --base: the site's folder on the host, e.g. /learn
EXPORT = False   # set by --export: pages are written as <path>/index.html
NAV = [("Home", ""), ("3D printing", "3d-printing"), ("Logbook", "LOGBOOK.md"),
       ("Ideas", "ideas"), ("All files", "_files")]
IMG = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
TEXT = {".py", ".scad", ".txt", ".toml", ".json", ".sh", ".csv", ".yml", ".yaml", ".service"}
SKIP = {"__pycache__", "out", "node_modules", "_site", "_files"}
esc = html.escape


def visible(name):
    return not name.startswith(".") and name not in SKIP


def resolve(rel):
    """A path inside the repo, or None. Refuses dot files and anything that climbs out."""
    parts = [p for p in rel.split("/") if p]
    if not all(visible(p) and p != ".." for p in parts):
        return None
    p = ROOT.joinpath(*parts).resolve()
    return p if p.is_relative_to(ROOT) and p.exists() else None


def href(p):
    rel = p.relative_to(ROOT).as_posix()
    if rel == ".":
        return BASE + "/"
    slash = p.is_dir() or (EXPORT and p.suffix.lower() == ".md")
    return BASE + "/" + quote(rel) + ("/" if slash else "")


def size(n):
    for unit in ("B", "kB", "MB"):
        if n < 1024:
            return f"{n:.0f} {unit}"
        n /= 1024
    return f"{n:.1f} GB"


def front_matter(text):
    """Split '---' front matter off the top. Returns (list of (key, value), rest)."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return [], text
    pairs = []
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        value = value.split("#")[0].strip()
        if sep and value and value != "[]":
            pairs.append((key.strip(), value))
    return pairs, text[m.end():]


def render_md(path):
    pairs, text = front_matter(path.read_text(encoding="utf-8", errors="replace"))
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])

    def link_path(m):  # `some/path.md` in backticks becomes a link when the file exists
        target = resolve(html.unescape(m.group(1)))
        return f'<a href="{href(target)}">{m.group(0)}</a>' if target else m.group(0)

    body = re.sub(r"<code>([^<\s]+)</code>", link_path, body)

    def absolute(m):  # a link written relative to this file becomes a full site path
        url, _, frag = html.unescape(m.group(2)).partition("#")
        if not url or re.match(r"[a-z][a-z0-9+.-]*:|/", url):
            return m.group(0)
        target = resolve((path.parent / unquote(url)).resolve().relative_to(ROOT).as_posix()) \
            if (path.parent / unquote(url)).resolve().is_relative_to(ROOT) else None
        return f'{m.group(1)}="{href(target)}{"#" + frag if frag else ""}"' if target else m.group(0)

    body = re.sub(r'\b(href|src)="([^"]*)"', absolute, body)
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    meta = "".join(f"<span><b>{esc(k)}</b> {esc(v)}</span>" for k, v in pairs)
    return (f'<p class="meta">{meta}</p>' if meta else "") + body


def listing(folder):
    rows = []
    for p in sorted(folder.iterdir(), key=lambda p: (p.is_file(), p.name.lower())):
        if visible(p.name):
            note = "folder" if p.is_dir() else size(p.stat().st_size)
            rows.append(f'<li><a href="{href(p)}">{esc(p.name)}{"/" if p.is_dir() else ""}</a> <small>{note}</small></li>')
    return f'<ul class="files">{"".join(rows)}</ul>'


def crumbs(p):
    out, cur = [], p
    while cur != ROOT:
        out.append(f'<a href="{href(cur)}">{esc(cur.name)}</a>')
        cur = cur.parent
    return " / ".join(reversed(out))


def page(title, body, p=ROOT):
    nav = "".join(f'<a href="{BASE}/{u}{"/" if u and (EXPORT or "." not in u) else ""}">{t}</a>' for t, u in NAV)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><link rel="stylesheet" href="{BASE}/web/style.css"></head>
<body><header><nav>{nav}</nav><div class="crumbs">{crumbs(p)}</div></header>
<main>{body}</main></body></html>""".encode()


def folder_page(p, files_only=False):
    readme = p / "README.md"
    body = render_md(readme) if readme.exists() and not files_only else ""
    return page(p.name if p != ROOT else "learn", body + f"<h2>Files</h2>{listing(p)}", p)


def export(out):
    """Write every page and file under `out`, for a host that only serves files."""
    out = Path(out).resolve()
    shutil.rmtree(out, ignore_errors=True)

    def write(rel, data):
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)

    def walk(folder):
        rel = folder.relative_to(ROOT)
        write(rel / "index.html", folder_page(folder))
        for p in sorted(folder.iterdir()):
            if not visible(p.name) or p.resolve() == out:
                continue
            if p.is_dir():
                walk(p)
            elif p.suffix.lower() == ".md":
                write(p.relative_to(ROOT) / "index.html", page(p.stem, render_md(p), p))
            else:
                write(p.relative_to(ROOT), p.read_bytes())

    walk(ROOT)
    write("_files/index.html", folder_page(ROOT, files_only=True))
    write(".nojekyll", b"")
    print(f"wrote {sum(1 for f in out.rglob('*') if f.is_file())} files to {out}")


class Handler(BaseHTTPRequestHandler):
    def send(self, data, ctype="text/html; charset=utf-8", status=200, name=None):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        if name:
            self.send_header("Content-Disposition", f'attachment; filename="{name}"')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path.rstrip("/") == "/_files":
            return self.send(folder_page(ROOT, files_only=True))
        p = resolve(unquote(url.path))
        if p is None:
            return self.send(page("Not found", "<h1>Not found</h1>"), status=404)
        if p.is_dir():
            if not url.path.endswith("/"):
                self.send_response(301)
                self.send_header("Location", url.path + "/")
                return self.end_headers()
            return self.send(folder_page(p))
        ext = p.suffix.lower()
        raw = url.query in ("raw", "dl")
        if ext == ".md" and not raw:
            return self.send(page(p.stem, render_md(p), p))
        if (ext in TEXT or ext in IMG or ext == ".stl") and not raw:
            link = f'<p><a class="button" href="{href(p)}?dl">Download {esc(p.name)}</a> <small>{size(p.stat().st_size)}</small></p>'
            if ext in IMG:
                view = f'<img src="{href(p)}?raw" alt="{esc(p.name)}">'
            elif ext in TEXT:
                view = f"<pre>{esc(p.read_text(encoding='utf-8', errors='replace'))}</pre>"
            else:
                view = ""
            return self.send(page(p.name, f"<h1>{esc(p.name)}</h1>{link}{view}", p))
        ctype = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        self.send(p.read_bytes(), ctype, name=p.name if url.query == "dl" else None)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--base" in args:
        BASE = "/" + args[args.index("--base") + 1].strip("/")
    if "--export" in args:
        EXPORT = True
        export(args[args.index("--export") + 1])
        sys.exit()
    port = int(args[0]) if args else PORT
    print(f"http://127.0.0.1:{port}/")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
