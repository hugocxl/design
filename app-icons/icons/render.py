#!/usr/bin/env python3
"""Render icon variants and rebuild the live review page.

    python3 render.py [app...]     # default: all apps

Writes /tmp/app-icons/v2/<app>-<n>.png (1024px) and <app>-<n>-64.png, then index.html.
The page at http://localhost:8765/v2/ reloads itself when anything changes.
"""
import importlib
import json
import subprocess
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
OUT = Path("/tmp/app-icons/v2")
APPS = ["tab", "snapshot", "screencap", "filmatte", "superroutine", "macbox"]
NAMES = {"tab": "Tab", "snapshot": "Snapshot", "screencap": "Screencap", "filmatte": "Filmatte",
         "superroutine": "Superroutine", "macbox": "MacBox"}


# Rows on the review page, in order, and a note beside each title.
PAGE = ["screencap", "snapshot", "superroutine", "filmatte", "macbox"]
NOTES = {"snapshot": " — twelve different art styles", "screencap": " — twelve different art styles", "superroutine": " — twelve different art styles",
         "filmatte": " — chosen", "macbox": " — chosen"}


def render_one(app, i, label, fn):
    try:
        svg = fn()
        (OUT / f"{app}-{i}.svg").write_text(svg)
        for px, suffix in ((1024, ""), (64, "-64")):
            subprocess.run(["rsvg-convert", "-w", str(px), "-h", str(px), "-o", str(OUT / f"{app}-{i}{suffix}.png")],
                           input=svg.encode(), check=True)
        return label
    except Exception:
        traceback.print_exc()
        return None


def render_app(name):
    """name is a module: <app>.py, or <app>_<set>.py which sets APP = "<app>" and its own START."""
    mod = importlib.import_module(name)
    app = getattr(mod, "APP", name)
    with ThreadPoolExecutor(8) as ex:
        start = getattr(mod, "START", 1)  # number of the first entry in VARIANTS
        items = list(enumerate(mod.VARIANTS, start))
        labels = list(ex.map(lambda a: render_one(app, a[0], a[1][0], a[1][1]), items))
    pairs = [[i, l] for (i, _), l in zip(items, labels)]
    (OUT / f"{name}.json").write_text(json.dumps(pairs))
    print(f"{name}: " + ", ".join(f"{i}={l}" for i, l in pairs))


# The main page shows only numbers from here up (the current round); all.html shows everything.
FROM = {"screencap": 44, "snapshot": 40, "superroutine": 45}


def page():
    v = str(int(time.time() * 1000))
    build("index.html", v, FROM)
    build("all.html", v, {})
    (OUT / "version.txt").write_text(v)


def build(name, v, start):
    rows = []
    for app in PAGE:
        # An app's row is its own file plus any <app>_<set>.json sets, in number order.
        files = [OUT / f"{app}.json"] + sorted(OUT.glob(f"{app}_*.json"))
        labels = []
        for f in files:
            if f.exists():
                labels += [x if isinstance(x, list) else [n, x] for n, x in enumerate(json.loads(f.read_text()), 1)]
        labels = sorted((x for x in labels if x[0] >= start.get(app, 0)), key=lambda x: x[0])
        cells = "".join(
            f'<figure><a href="{app}-{i}.png?{v}" target="_blank"><img src="{app}-{i}.png?{v}" width="230" height="230"></a>'
            f'<div class="small"><img src="{app}-{i}.png?{v}" width="64"><img src="{app}-{i}.png?{v}" width="32"><img src="{app}-{i}.png?{v}" width="16"></div>'
            f'<figcaption><b>{app} {i}</b><br>{label}</figcaption></figure>'
            for i, label in labels if label)
        rows.append(f'<section><h2>{NAMES[app]}{NOTES.get(app, "")}</h2><div class="row">{cells}</div></section>')
    (OUT / name).write_text(f"""<!doctype html><meta charset="utf-8"><title>App icons</title>
<style>body{{margin:0;font:13px -apple-system,system-ui;background:#f4f4f6;color:#151515}}
body.dark{{background:#1c1c1e;color:#eee}} h2{{margin:18px 20px 0;font-size:15px}}
.row{{display:flex;flex-wrap:wrap;gap:6px;padding:6px 12px 10px}} figure{{margin:0;text-align:center;width:236px}}
.small{{display:flex;gap:12px;align-items:center;justify-content:center;height:68px}} figcaption{{opacity:.8}}
button{{position:fixed;top:10px;right:12px}}</style>
<button onclick="document.body.classList.toggle('dark')">light / dark</button>
{''.join(rows)}
<script>setInterval(async()=>{{const t=await (await fetch('version.txt?'+Date.now())).text();if(t.trim()!=='{v}')location.reload()}},1500)</script>""")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for a in sys.argv[1:] or APPS:
        render_app(a)
    page()
