#!/usr/bin/env python3
"""
Render every card that carries a diagram or a formula into preview-diagrams.html
(light AND dark, using the deck's own CSS pulled from build_content_apkg.py, plus
MathJax so formulas render like they do in Anki), and optionally screenshot
each card with Playwright/Chromium so you can LOOK at the result before shipping.

  python3 scripts/preview_diagrams.py [cards.csv] [--build build_content_apkg.py]
                                      [--out preview-diagrams.html]
                                      [--chapter 05] [--ids id1,id2]
                                      [--png preview_png/]

Selection: any card whose front/back contains <svg, class="diag", \\( or \\[.
--png needs `pip install playwright && playwright install chromium` (the Cowork
container already has Chromium at /opt/pw-browsers). One PNG per card, light on
top and dark below, so a single glance shows both themes.
"""
import argparse, csv, html as htmlmod, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("csv", nargs="?", default="cards.csv")
ap.add_argument("--build", default="build_content_apkg.py")
ap.add_argument("--out", default="preview-diagrams.html")
ap.add_argument("--chapter", default=None, help="only this chapter (e.g. 05)")
ap.add_argument("--ids", default=None, help="comma-separated card_ids")
ap.add_argument("--png", default=None, help="directory for per-card PNG screenshots")
ap.add_argument("--all", action="store_true", help="include cards without diagram/formula too")
ap.add_argument("--mathjax", default="auto",
                help="'cdn', 'auto' (local npm copy, installed on demand, CDN fallback) or a path to tex-chtml.js")
a = ap.parse_args()

CDN = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"
def mathjax_src():
    """Anki ships MathJax itself; the preview needs its own copy. Sandboxed containers
    often block CDNs but allow the npm registry, so keep a local copy under ~/.cache."""
    if a.mathjax == "cdn":
        return CDN
    if a.mathjax not in ("auto", "cdn"):
        return "file://" + os.path.abspath(a.mathjax)
    cache = os.path.expanduser("~/.cache/book-flashcards")
    local = os.path.join(cache, "node_modules", "mathjax", "es5", "tex-chtml.js")
    if not os.path.exists(local):
        import subprocess
        os.makedirs(cache, exist_ok=True)
        print("installing mathjax@3 into", cache, "(one-off, ~25 MB) ...")
        subprocess.run(["npm", "install", "--prefix", cache, "mathjax@3", "--silent"], check=False)
    if os.path.exists(local):
        return "file://" + local
    print("WARNING: no local MathJax, falling back to CDN (may be blocked in the container)")
    return CDN
MJ = mathjax_src()

# ---- deck CSS straight from the build script (never a stale copy) ----
src = open(a.build, encoding="utf-8").read()
m = re.search(r'^CSS = """(.*?)"""', src, re.S | re.M)
if not m:
    sys.exit(f"could not find CSS = \"\"\"...\"\"\" in {a.build}")
CSS = m.group(1)
# Anki scopes to .card / .nightMode.card; the preview wraps each card in those classes.

rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8")))
NEEDLE = re.compile(r"<svg|class=\"diag\"|\\\(|\\\[")

def wanted(r):
    if a.ids and r["card_id"] not in a.ids.split(","):
        return False
    if a.chapter and r["chapter"] != a.chapter:
        return False
    if a.all:
        return True
    return bool(NEEDLE.search(r.get("front", "") + r.get("back", "")))

sel = [r for r in rows if wanted(r)]
if not sel:
    sys.exit("no cards selected")

def fix_amp(s):
    return re.sub(r"&(?!#?\w+;)", "&amp;", (s or "").strip())

def render_card(r, night):
    cls = "card nightMode" if night else "card"
    cid = htmlmod.escape(r["card_id"])
    src_ = fix_amp(r.get("source", ""))
    if r["type"] == "cloze":
        text = fix_amp(r["front"])
        # show the answer side: reveal cloze text, styled like Anki's .cloze
        text = re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r'<span class="cloze">\1</span>', text)
        body = f'<div class="a">{text}</div>'
    else:
        body = (f'<div class="q">{fix_amp(r["front"])}</div><hr id="answer">'
                f'<div class="a">{fix_amp(r["back"])}</div>')
    return (f'<div class="{cls}" id="{cid}-{"dark" if night else "light"}">'
            f'{body}<div class="src">{src_}</div>'
            f'<div class="label" style="margin-top:8px">{cid} &middot; {r["type"]} &middot; {"dark" if night else "light"}</div></div>')

parts = []
for r in sel:
    parts.append(f'<section class="pair" data-id="{htmlmod.escape(r["card_id"])}">'
                 f'{render_card(r, False)}{render_card(r, True)}</section>')

page = f"""<!doctype html><html><head><meta charset="utf-8">
<title>preview - {htmlmod.escape(os.path.basename(a.csv))}</title>
<script src="{MJ}" async></script>
<style>
body {{ margin:0; background:#888; font-family:sans-serif; }}
.pair {{ display:flex; flex-direction:column; gap:0; width:420px; margin:18px auto; box-shadow:0 2px 12px rgba(0,0,0,.3); }}
.card {{ width:420px; box-sizing:border-box; }}
{CSS}
</style></head><body>
<p style="text-align:center;color:#fff;padding:8px 0 0">{len(sel)} cards &middot; 420px wide (phone width) &middot; light over dark</p>
{''.join(parts)}
</body></html>"""
open(a.out, "w", encoding="utf-8").write(page)
print(f"wrote {a.out}: {len(sel)} cards -> " + ", ".join(r["card_id"] for r in sel[:12]) + (" ..." if len(sel) > 12 else ""))

if a.png:
    os.makedirs(a.png, exist_ok=True)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("pip install playwright  (and: playwright install chromium)")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 480, "height": 900}, device_scale_factor=2)
        pg.goto("file://" + os.path.abspath(a.out))
        # wait for MathJax to finish typesetting
        try:
            pg.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise", timeout=20000)
            pg.evaluate("() => MathJax.startup.promise")
            n = pg.evaluate("() => document.querySelectorAll('mjx-container').length")
            print(f"MathJax typeset {n} formulas")
        except Exception as e:
            print("WARNING: MathJax did not finish:", str(e)[:120])
        pg.wait_for_timeout(500)
        for r in sel:
            el = pg.query_selector(f'section[data-id="{r["card_id"]}"]')
            out = os.path.join(a.png, f'{r["card_id"]}.png')
            el.screenshot(path=out)
        b.close()
    print(f"screenshots: {len(sel)} PNG in {a.png}/  -> open them and LOOK (overflow, overlap, unreadable text, raw LaTeX)")
