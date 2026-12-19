#!/usr/bin/env python3
"""Telemetry: information density of every rendered SVG in the artifact (labels, marks, size).
Prints the thinnest figures so the cold read can ask whether each shows something the prose does not.
Usage: python3 figure_stats.py artifact.html   (needs playwright; figures drawn by JS are rendered first)"""
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 900})
    pg.goto('file://' + __import__('os').path.abspath(sys.argv[1])); pg.wait_for_timeout(2500)
    rows = pg.evaluate("""()=>[...document.querySelectorAll('svg')].map(s=>{const r=s.getBoundingClientRect();
      const f=s.closest('figure');return {sec:(s.closest('section')||{}).id||'',cap:(f?.querySelector('figcaption')?.textContent||'').trim().slice(0,70),
      labels:s.querySelectorAll('text').length,marks:s.querySelectorAll('path,line,rect,circle,polyline,polygon').length,w:Math.round(r.width),h:Math.round(r.height)}})""")
    b.close()
import statistics as st
print(f"{len(rows)} svg(s); median labels {st.median([r['labels'] for r in rows]) if rows else 0}, median marks {st.median([r['marks'] for r in rows]) if rows else 0}")
thin = [r for r in rows if r['labels'] <= 6]
print(f"{len(thin)} thin figure(s) (<= 6 labels) -- ask of each: does it show something the prose does not?")
for r in thin[:40]:
    print(f"  {r['sec']:>9}  labels {r['labels']:>2}  marks {r['marks']:>3}  {r['w']}x{r['h']}  {r['cap']}")
