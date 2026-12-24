#!/usr/bin/env python3
"""Screenshot a demo at laptop, small-window and phone size: shot.py FOLDER [OUT]. Add --full for the whole page.
Uses whichever Chrome, Edge, Brave or Chromium is installed. Standard library only."""
import functools
import http.server
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

SIZES = {"desktop": (1440, 900), "small-window": (1100, 800), "phone": (390, 844)}
NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser", "chrome", "msedge"]
PATHS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
# Chrome won't open a window as narrow as a phone, so the page goes in a frame of the right size.
FRAME = """<!DOCTYPE html><title>wait</title><style>body{margin:0;background:#888}iframe{border:0;display:block;width:%dpx;height:%dpx}</style>
<iframe src="/index.html" onload="setTimeout(()=>{const d=this.contentDocument.documentElement;document.title='size '+d.scrollWidth+' '+d.scrollHeight},1500)"></iframe>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        m = re.match(r"/__frame-(\d+)-(\d+)$", self.path)
        if not m:
            return super().do_GET()
        body = (FRAME % (int(m[1]), int(m[2]))).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def browser():
    found = [p for p in PATHS if os.path.exists(p)] + [p for p in map(shutil.which, NAMES) if p]
    return found[0] if found else sys.exit("No Chrome, Edge, Brave or Chromium found. Open the page by hand at 1440x900, 1100x800 and 390x844.")


def run(exe, url, size, extra, done):
    """Chrome sometimes finishes its work and never quits, so stop it once the result is there."""
    profile = tempfile.mkdtemp()
    try:
        with tempfile.TemporaryFile() as out:
            p = subprocess.Popen([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={profile}",
                                  "--window-size=%d,%d" % size, "--virtual-time-budget=5000", *extra, url], stdout=out, stderr=subprocess.DEVNULL)
            end = time.time() + 30
            while time.time() < end and p.poll() is None:
                out.seek(0)
                if done(out.read()):
                    time.sleep(0.5)
                    break
                time.sleep(0.2)
            if p.poll() is None:
                p.terminate()
                try:
                    p.wait(5)
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait()
            out.seek(0)
            return out.read().decode("utf-8", "replace")
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def main():
    args = [a for a in sys.argv[1:] if a != "--full"]
    if not args or not os.path.isfile(os.path.join(args[0], "index.html")):
        sys.exit("usage: shot.py FOLDER [OUT] [--full]   (FOLDER needs an index.html)")
    full = "--full" in sys.argv
    out = os.path.abspath(args[1] if len(args) > 1 else tempfile.mkdtemp(prefix="demo-shots-"))
    os.makedirs(out, exist_ok=True)
    exe = browser()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=args[0]))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    bad = 0
    for name, (w, h) in SIZES.items():
        base = f"http://127.0.0.1:{server.server_port}/__frame-{w}-"
        size = re.search(r"<title>size (\d+) (\d+)", run(exe, f"{base}{h}", (max(w, 500), h), ["--dump-dom"], lambda o: b"</html>" in o))
        if size and int(size[1]) > w:
            print(f"FIX   {name}: the page is {size[1]}px wide in a {w}px window, so it scrolls sideways")
            bad = 1
        if full and size:
            h = min(int(size[2]), 8000)
        path = os.path.join(out, name + ".png")
        if os.path.exists(path):
            os.remove(path)
        run(exe, f"{base}{h}", (max(w, 500), h), [f"--screenshot={path}"], lambda o: os.path.exists(path) and os.path.getsize(path) > 0)
        ok = os.path.exists(path)
        print(path if ok else f"FIX   {name}: no screenshot, open it by hand at {w}x{h}")
        bad = bad or not ok
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
