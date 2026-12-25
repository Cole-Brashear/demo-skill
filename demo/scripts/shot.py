#!/usr/bin/env python3
"""Screenshot a demo at laptop, small-window and phone size: shot.py FOLDER [OUT]. Add --full for the whole page.
Also counts the words the page shows, results included. With --full, the phone picture comes in screen-size pieces.
Uses whichever Chrome, Edge, Brave or Chromium is installed. Standard library only."""
import concurrent.futures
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

MAX_WORDS = 200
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
FRAME = """<!DOCTYPE html><title>wait</title><style>body{margin:0;background:#888}iframe{border:0;display:block;width:%dpx;height:%dpx;margin-top:-%dpx}</style>
<iframe src="/index.html" onload="setTimeout(()=>{const d=this.contentDocument.documentElement;document.title='size '+d.scrollWidth+' '+d.scrollHeight+' '+(d.querySelector('body').innerText.match(/[\\p{L}\\p{N}][^\\s]*/gu)||[]).length},1500)"></iframe>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        m = re.match(r"/__frame-(\d+)-(\d+)-(\d+)$", self.path)
        if not m:
            return super().do_GET()
        body = (FRAME % (int(m[1]), int(m[2]), int(m[3]))).encode()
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
    base = f"http://127.0.0.1:{server.server_port}/__frame-"

    def measure(size):
        w, h = size
        page = run(exe, f"{base}{w}-{h}-0", (max(w, 500), h), ["--dump-dom"], lambda o: b"</html>" in o)
        found = re.search(r"<title>size (\d+) (\d+) (\d+)", page)
        return [int(n) for n in found.groups()] if found else None

    def shoot(job):
        name, w, h, page_height, top = job
        path = os.path.join(out, name + ".png")
        run(exe, f"{base}{w}-{page_height}-{top}", (max(w, 500), h), [f"--screenshot={path}"], lambda o: os.path.exists(path) and os.path.getsize(path) > 0)
        return path if os.path.exists(path) else f"FIX   {name}: no screenshot, open it by hand at {w}x{h}"

    for old in os.listdir(out):
        if re.fullmatch(r"(%s)(-\d+)?\.png" % "|".join(SIZES), old):
            os.remove(os.path.join(out, old))
    lines, jobs = [], []
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for (name, (w, h)), size in zip(SIZES.items(), pool.map(measure, SIZES.values())):
            if size and size[0] > w:
                lines.append(f"FIX   {name}: the page is {size[0]}px wide in a {w}px window, so it scrolls sideways")
            if size and name == "desktop":
                words = f"the page shows {size[2]} words"
                lines.append(f"LOOK  {words}, over {MAX_WORDS}: cut what the reader can do without" if size[2] > MAX_WORDS else f"ok    {words}")
            tall = min(size[1], 8000) if full and size else h
            if name == "phone" and tall > h:
                jobs += [(f"{name}-{n + 1}", w, min(h, tall - top), tall, top) for n, top in enumerate(range(0, tall, h))]
            else:
                jobs.append((name, w, tall, tall, 0))
        lines += pool.map(shoot, jobs)
    print("\n".join(lines))
    sys.exit(1 if any(line.startswith("FIX") for line in lines) else 0)


if __name__ == "__main__":
    main()
