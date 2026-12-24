#!/usr/bin/env python3
"""Check a demo folder before it's sent: check.py FOLDER. Exits 1 if anything must be fixed. Standard library only."""
import os
import re
import sys


def check(folder):
    must, look = [], []
    pages = [f for f in sorted(os.listdir(folder)) if f.endswith(".html")]
    if "index.html" not in pages:
        return ["no index.html"], []
    code = ""
    for name in sorted(os.listdir(folder)):
        if name.endswith((".html", ".js", ".css")):
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                code += f.read() + "\n"
    for page in pages:
        with open(os.path.join(folder, page), encoding="utf-8") as f:
            html = f.read()
        text = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[\s\S]*?</\1>", " ", html))
        if not re.search(r"<meta[^>]+noindex", html):
            must.append(f'{page}: add <meta name="robots" content="noindex">')
        if not re.search(r"<meta[^>]+viewport", html):
            must.append(f"{page}: no viewport tag, so phones will shrink it")
        if not re.search(r"sample|made[- ]up|invented|fictional", text, re.I):
            must.append(f"{page}: nothing says the data is made up")
        if re.search(r'type=["\']?password|autocomplete=["\']?cc-', html):
            must.append(f"{page}: a demo must not ask for passwords or cards")
        if re.search(r"lorem ipsum|\[(name|company|link)\]|TODO", text, re.I):
            must.append(f"{page}: placeholder text left in")
        for ref in re.findall(r'(?:src|href)=["\']([^"\'#?]+)', html):
            if not re.match(r"(?:[a-z]+:|//|/)", ref) and not os.path.exists(os.path.join(folder, ref)):
                must.append(f"{page}: missing file {ref}")
        for alt in re.findall(r"<img(?![^>]*\balt=)[^>]*>", html):
            look.append(f"{page}: image without alt text: {alt[:70]}")
    with open(os.path.join(folder, "index.html"), encoding="utf-8") as f:
        if not re.search(r"built (?:\w+ ){0,3}by|made by", re.sub(r"<[^>]+>", " ", f.read()), re.I):
            must.append('index.html: say who made it ("Built by ...")')
    if re.search(r"\b(sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}|ghp_\w{30,})", code):
        must.append("an API key is in the code")
    if re.search(r"\bfetch\(|XMLHttpRequest|new WebSocket|sendBeacon", code):
        look.append("the page makes network requests; a demo should run without them")
    if "prefers-reduced-motion" not in code and re.search(r"@keyframes|requestAnimationFrame|transition:", code):
        look.append("it animates but ignores prefers-reduced-motion")
    for root, _, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            if os.path.getsize(path) > 3_000_000:
                look.append(f"{os.path.relpath(path, folder)} is {os.path.getsize(path) // 1_000_000} MB, slow on a phone")
    links = set(re.findall(r'href=["\'](https?://[^"\']+)', re.sub(r"<link\b[^>]*>", " ", code)))
    links |= set(re.findall(r'["\'`](https?://[^"\'`\s]+)["\'`]', re.sub(r"<link\b[^>]*>", " ", code)))
    for url in sorted(u for u in links if "w3.org/" not in u):
        look.append(f"open this and find the claim on it: {url}")
    outside = re.findall(r'<link\b[^>]*href=["\'](https?://[^"\']+)', code) + re.findall(r'(?:@import\s+|url\()\s*["\']?(https?://[^"\')\s]+)', code)
    hosts = sorted({url.split("/")[2] for url in outside})
    if hosts:
        look.append("fonts or styles load from " + ", ".join(hosts) + ", so check the page still reads well without them")
    if any(f.lower().endswith(".md") for f in os.listdir(folder)):
        look.append("leave the .md notes out when you upload")
    return must, look


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit("usage: check.py FOLDER")
    must, look = check(sys.argv[1])
    for line in must:
        print("FIX   " + line)
    for line in look:
        print("LOOK  " + line)
    print("ready to try by hand" if not must else f"{len(must)} to fix")
    sys.exit(1 if must else 0)
