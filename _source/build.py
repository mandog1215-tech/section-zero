"""Builds the Section Zero site from _source/pages into the plain HTML
files GitHub Pages serves. Run from the repo root:

    python3 _source/build.py

Each page source starts with a comment block of settings (path, title,
description, nav, subnav) and then its body. {{root}} becomes the
relative path back to the site root; {{circuits}} becomes the circuit
sheet drawn from circuits.json. Jekyll ignores folders that start with
an underscore, so nothing in _source is published.
"""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

NAV = [
    ("formation-lap", "Formation Lap", "projects/formation-lap/"),
    ("games", "Games", "index.html#games"),
    ("roadmap", "Roadmap", "development/"),
    ("studio", "Studio", "studio.html"),
]

SUBNAVS = {
    "airportsim": ("AirportSim", [
        ("overview", "Overview", "projects/airportsim/"),
        ("airlines", "The Airlines", "projects/airportsim/airlines.html"),
        ("world", "The Living World", "projects/airportsim/world.html"),
        ("media", "Screenshots", "projects/airportsim/media.html"),
    ]),
}

FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">')


def settings_and_body(text):
    m = re.match(r"\s*<!--(.*?)-->\s*(.*)\Z", text, re.S)
    if not m:
        raise SystemExit("page is missing its settings block")
    cfg = {}
    for line in m.group(1).strip().splitlines():
        key, _, value = line.partition(":")
        cfg[key.strip()] = value.strip()
    return cfg, m.group(2)


def circuit_sheet():
    data = json.load(open(os.path.join(HERE, "circuits.json")))
    cards = []
    for c in data:
        cards.append(
            '<div class="circuit"><svg viewBox="0 0 200 200" aria-hidden="true">'
            '<path d="%s"/></svg><b>%s</b><span>%.3f km · %d turns</span></div>'
            % (c["d"], html.escape(c["name"]), c["km"], c["turns"]))
    return '<div class="circuits">' + "".join(cards) + "</div>"


def header(root, nav):
    links = []
    for key, label, href in NAV:
        current = ' aria-current="page"' if key == nav else ""
        links.append('<a href="%s%s"%s>%s</a>' % (root, href, current, label))
    return ('<header class="site-head"><div class="wrap">'
            '<a class="brand" href="%sindex.html"><img src="%sfavicon.svg" alt="" width="32" height="32">'
            '<span>Section Zero<small>Interactive</small></span></a>'
            '<nav class="nav" aria-label="Main">%s</nav></div></header>'
            % (root, root, "".join(links)))


def subnav(root, spec):
    if not spec:
        return ""
    group, _, current = spec.partition(":")
    title, items = SUBNAVS[group]
    links = []
    for key, label, href in items:
        mark = ' aria-current="page"' if key == current else ""
        links.append('<a href="%s%s"%s>%s</a>' % (root, href, mark, label))
    return ('<nav class="subnav" aria-label="%s sections"><div class="wrap"><b>%s</b>%s</div></nav>'
            % (title, title, "".join(links)))


def footer(root, extra_fine):
    fine = "&copy; 2026 Section Zero Interactive."
    if extra_fine:
        fine += " " + extra_fine
    return (
        '<footer class="site-foot"><div class="wrap">'
        '<div><h4>Section Zero Interactive</h4><p>An independent game studio. The games on this site are its work, presented here as they stand.</p>'
        '<p class="fine">%s</p></div>'
        '<div><h4>Games</h4><ul>'
        '<li><a href="{r}projects/formation-lap/">Formation Lap</a></li>'
        '<li><a href="{r}projects/airportsim/">AirportSim</a></li>'
        '<li><a href="{r}projects/worldforge/">WorldForge</a></li>'
        '<li><a href="{r}projects/blacksite/">Blacksite</a></li></ul></div>'
        '<div><h4>AirportSim</h4><ul>'
        '<li><a href="{r}projects/airportsim/airlines.html">The Airlines</a></li>'
        '<li><a href="{r}projects/airportsim/world.html">The Living World</a></li>'
        '<li><a href="{r}projects/airportsim/media.html">Screenshots</a></li></ul></div>'
        '<div><h4>Studio</h4><ul>'
        '<li><a href="{r}index.html">Home</a></li>'
        '<li><a href="{r}development/">Roadmap</a></li>'
        '<li><a href="{r}studio.html">The Studio</a></li></ul></div>'
        '</div></footer>' % fine).replace("{r}", root)


def build():
    pages = sorted(f for f in os.listdir(os.path.join(HERE, "pages")) if f.endswith(".html"))
    for name in pages:
        cfg, body = settings_and_body(open(os.path.join(HERE, "pages", name), encoding="utf-8").read())
        path = cfg["path"]
        depth = path.count("/")
        root = "../" * depth
        body = body.replace("{{root}}", root)
        if "{{circuits}}" in body:
            body = body.replace("{{circuits}}", circuit_sheet())
        out = (
            "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
            '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>%s</title>\n<meta name=\"description\" content=\"%s\">\n"
            '<link rel="icon" href="%sfavicon.svg" type="image/svg+xml">\n'
            '<link rel="icon" href="%sfavicon-32.png" sizes="32x32" type="image/png">\n'
            '<link rel="icon" href="%sfavicon-192.png" sizes="192x192" type="image/png">\n'
            '<link rel="apple-touch-icon" href="%sapple-touch-icon.png">\n%s\n'
            '<link rel="stylesheet" href="%sstyle.css?v=20261216">\n</head>\n<body>\n'
            "%s\n%s\n<main>\n%s\n</main>\n%s\n</body>\n</html>\n"
        ) % (html.escape(cfg["title"]), html.escape(cfg["description"], quote=True),
             root, root, root, root, FONT, root,
             header(root, cfg.get("nav", "")), subnav(root, cfg.get("subnav", "")),
             body.strip(), footer(root, cfg.get("fine", "")))
        dest = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(dest) or ROOT, exist_ok=True)
        open(dest, "w", encoding="utf-8").write(out)
        print("built", path)


if __name__ == "__main__":
    build()
