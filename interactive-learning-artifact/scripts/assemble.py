#!/usr/bin/env python3
"""Assemble parts/*.html + parts/*.js + reports into one artifact.
Usage: python3 assemble.py [out.html]   (parts present are included in order A,B,C,D)"""
import json, os, sys, html
RUN = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(RUN, "parts")
order = ["A", "B", "C", "D"]
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RUN, "artifact.html")
css = open(os.path.join(RUN, "shell.css")).read()
helpers = open(os.path.join(RUN, "helpers.js")).read()
body, js, notes, cov = [], [], [], []
for k in order:
    f = os.path.join(P, f"{k}.html")
    if not os.path.exists(f):
        continue
    body.append(open(f).read())
    if os.path.exists(os.path.join(P, f"{k}.js")):
        js.append(f"// ===== part {k} =====\ntry {{\n{open(os.path.join(P, f'{k}.js')).read()}\n}} catch (e) {{ console.error('part {k}', e); }}")
    r = os.path.join(P, f"{k}_report.json")
    if os.path.exists(r):
        rep = json.load(open(r))
        notes += rep.get("NOTES", [])
        cov += rep.get("COVERAGE", [])
# v5.2: a recap map may live in any part file; it always renders after the last unit
import re as _re
_joined = "".join(body)
_recap = _re.findall(r'<section id="recap">.*?</section>', _joined, flags=_re.S)
body = [_re.sub(r'<section id="recap">.*?</section>', '', b, flags=_re.S) for b in body] + _recap
notes_html = "\n".join(f"<p>{n}</p>" for n in notes)
tiers = {"deep": "đào sâu", "explain": "giải thích", "mention": "nhắc đến", "skip": "lược bỏ"}
rows = []
for c in cov:
    where = f'<a href="#{c["anchor"]}">{html.escape(c["anchor"], quote=False)}</a>' if c.get("anchor") else html.escape(c.get("reason", ""), quote=False)
    rows.append(f'<tr><td>{html.escape(c.get("item",""), quote=False)}</td><td>{tiers.get(c.get("tier",""), c.get("tier",""))}</td><td>{where}</td><td>{html.escape(str(c.get("line","")), quote=False)}</td></tr>')
cov_html = '<details><summary>Bảng độ phủ (mọi mục trong sách và nơi nó nằm)</summary><table><tr><th>Mục</th><th>Mức</th><th>Ở đâu / lý do</th><th>Dòng</th></tr>' + "".join(rows) + "</table></details>"
doc = f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{os.environ.get('ILA_TITLE','Lesson')}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,650&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<style>{css}</style>
</head>
<body>
<main>
{''.join(body)}
<section id="notes">
<h2>Ghi chú tham khảo</h2>
<div class="notes">
{notes_html}
</div>
</section>
<section id="coverage">
<h2>Độ phủ</h2>
<div class="notes">
{cov_html}
</div>
</section>
</main>
<script>
{helpers}
{chr(10).join(js)}
// ---------- KaTeX (with offline fallback) ----------
window.addEventListener('load',()=>{{if(!window.katex){{document.querySelectorAll('[data-fallback]').forEach(el=>{{el.textContent=el.getAttribute('data-fallback')}});return}}if(window.renderMathInElement)renderMathInElement(document.body,{{delimiters:[{{left:'\\\\[',right:'\\\\]',display:true}},{{left:'\\\\(',right:'\\\\)',display:false}}]}})}});
</script>
</body>
</html>
"""
open(out, "w").write(doc)
print("wrote", out, "parts:", [k for k in order if os.path.exists(os.path.join(P, f"{k}.html"))])
