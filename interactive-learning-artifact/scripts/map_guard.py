"""Stage 4: guard JS-drawn maps (overview, part maps) against every predict's answer fragments."""
import json, glob, pathlib, sys
from playwright.sync_api import sync_playwright
G={}
for f in glob.glob("parts/*_report.json"): G.update(json.load(open(f)).get("PREDICT_GUARDS",{}))
G.update({"forbidden":["inflated","thổi phồng","virtually identical","gần như giống hệt","regardless of N","bất kể N","vẫn overfit","bagging tốt hơn","generally preferable","vẫn kém","không cải thiện","more than offset","bù lại"]})
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1240,"height":900})
    pg.goto(pathlib.Path("ch06-ensemble-methods.html").resolve().as_uri()); pg.wait_for_timeout(3000)
    for sel in ["#overview","#map2","#map3","#map4","section.unit h2"]:
        txt=" ".join(pg.eval_on_selector_all(sel,"es=>es.map(e=>e.textContent)")).lower()
        hits=[(k,f) for k,fs in G.items() for f in fs if f.lower() in txt]
        print(sel, "hits:", hits)
    b.close()
