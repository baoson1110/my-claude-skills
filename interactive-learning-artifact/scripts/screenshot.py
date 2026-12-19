#!/usr/bin/env python3
"""
Stage 4b "look" step: render the artifact with Playwright in light and dark,
screenshot every unit section and every inline SVG, and tile them into
contact sheets so a human (or the model) can review layout quickly.

    pip install playwright pillow --break-system-packages && python3 -m playwright install chromium
    python3 screenshot.py artifact.html --out shots/ [--width 1100] [--dark-sample 3]

Outputs:
  shots/light/sec-NN-<id>.png, shots/light/svg-NN-<id>.png   (every section, every svg)
  shots/dark/...                                              (first --dark-sample sections + svgs)
  shots/contact-light-N.png, shots/contact-dark-N.png         (6 panels per sheet, 2 columns, ~70 %, tall sections cropped to their top)

Review the contact sheets first: clipping, labels on curves, legends colliding,
raw LaTeX (renderer not loaded / syntax error, shows red with throwOnError:false),
empty boxes. Dark mode: a spot-check of a few panels is enough once the palette
is the standard one. Text correctness is the text audit's job, not this one.
"""
import argparse, os, sys, pathlib

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("artifact"); ap.add_argument("--out", default="shots")
    ap.add_argument("--width", type=int, default=1100)
    ap.add_argument("--dark-sample", type=int, default=3)
    ap.add_argument("--section-selector", default="section, .unit, article, aside.keys")
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright missing: pip install playwright --break-system-packages && python3 -m playwright install chromium"); return 2
    url = pathlib.Path(a.artifact).resolve().as_uri()
    out = pathlib.Path(a.out); (out / "light").mkdir(parents=True, exist_ok=True); (out / "dark").mkdir(exist_ok=True)
    sheets = {"light": [], "dark": []}
    with sync_playwright() as p:
        for theme in ("light", "dark"):
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": a.width, "height": 900}, color_scheme=theme)
            pg.goto(url); pg.wait_for_timeout(1500)   # let KaTeX / JS-drawn SVG settle
            # open every <details> so hidden content is captured
            pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            secs = pg.query_selector_all(a.section_selector)
            svgs = pg.query_selector_all("svg")
            n_secs = len(secs) if theme == "light" else min(len(secs), a.dark_sample)
            n_svgs = len(svgs) if theme == "light" else min(len(svgs), a.dark_sample)
            for i, el in enumerate(secs[:n_secs]):
                sid = (el.get_attribute("id") or f"{i}").replace("/", "_")
                f = out / theme / f"sec-{i:02d}-{sid}.png"
                try: el.screenshot(path=str(f)); sheets[theme].append(f)
                except Exception as e: print("skip section", sid, e)
            for i, el in enumerate(svgs[:n_svgs]):
                sid = (el.get_attribute("id") or f"{i}").replace("/", "_")
                f = out / theme / f"svg-{i:02d}-{sid}.png"
                try: el.screenshot(path=str(f)); sheets[theme].append(f)
                except Exception as e: print("skip svg", sid, e)
            pg.screenshot(path=str(out / theme / "full-page.png"), full_page=True)
            b.close()
            print(f"{theme}: {n_secs} section(s), {n_svgs} svg(s)")
    # contact sheets
    try:
        from PIL import Image
    except ImportError:
        print("pillow missing -> no contact sheets (pip install pillow --break-system-packages)"); return 0
    MAXH, SCALE, COLS = 1400, 0.7, 2
    for theme, files in sheets.items():
        for k in range(0, len(files), 6):
            imgs = []
            for f in files[k:k + 6]:
                im = Image.open(f).convert("RGB")
                if im.height > MAXH: im = im.crop((0, 0, im.width, MAXH))   # top of a tall section is enough
                imgs.append(im.resize((int(im.width * SCALE), int(im.height * SCALE))))
            cw = max(im.width for im in imgs) + 12
            rows = [imgs[i:i + COLS] for i in range(0, len(imgs), COLS)]
            h = sum(max(im.height for im in r) for r in rows) + 12 * len(rows)
            sheet = Image.new("RGB", (cw * COLS, h), "#ffffff" if theme == "light" else "#0b0f17")
            y = 0
            for r in rows:
                for j, im in enumerate(r): sheet.paste(im, (j * cw, y))
                y += max(im.height for im in r) + 12
            sheet.save(out / f"contact-{theme}-{k // 6 + 1}.png")
    print(f"contact sheets written to {out}/ — open them and look.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
