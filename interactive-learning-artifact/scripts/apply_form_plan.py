#!/usr/bin/env python3
"""
Apply per-unit form-retrofit plans (references/form-retrofit.md) to an artifact.

    python3 apply_form_plan.py artifact.html --plans plans/ --out artifact_structured.html

Plan schema (one JSON per unit, plans/uN.json):
  {"unit":"u3", "lede": "<p class=\"lede\">…</p>" | null,
   "replace": {"u3-1": "<div class=\"idea\" id=\"u3-1\">…</div>"},
   "insert_after": {"u3-7": "<div class=\"callout warn\">…</div>"},
   "takeaway": "<aside class=\"takeaway\">…</aside>" | null, "notes": [...]}

What it does, in order: inline assets/structure.css if the artifact lacks it; per unit, insert the
lede after p.unit-q, apply replacements (the replacement must carry the same id), insert blocks
after their anchors, place the takeaway before the key-terms box (or unitnote, or section end);
then de-duplicate callouts/pull quotes against the paragraph directly above; then print the
integrity report. Exit 1 if a number or an id was lost or a number appeared that the original
did not have.
"""
import re, json, sys, os, html, argparse
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

SECTION_OPEN = r'<section\b[^>]*\bid="%s"[^>]*>'
UNIT_Q  = r'<p class="(?:unit-q|uq|unit-question)">.*?</p>\n?'          # the unit's question, if the build has one
LEDE_FALLBACK = r'<h2[^>]*>.*?</h2>\n?(?:\s*<p class="coord">.*?</p>\n?)?'  # else right after the heading (+ coord line)
END_ANCHOR = r'<div class="(?:terms keyterms|keyterms|terms)[^"]*"[^>]*>|<p class="unitnote">|<div class="unitnote">|<p class="foot">'

def find_section(doc, uid):
    m = re.search(SECTION_OPEN % uid, doc)
    if not m: return None
    nxt = re.search(r'<section\b', doc[m.end():])
    return m.start(), (m.end() + nxt.start()) if nxt else len(doc)

def elem_span(sec, pid):
    m = re.search(r'<p id="%s"[^>]*>.*?</p>' % re.escape(pid), sec, re.S)
    if m: return m.span()
    m = re.search(r'<div class="idea" id="%s">' % re.escape(pid), sec)
    if not m: return None
    i, depth = m.end(), 1
    while depth:
        n = re.search(r'<div\b|</div>', sec[i:])
        if not n: return None
        i += n.end(); depth += 1 if n.group(0).startswith('<div') else -1
    return m.start(), i

def plain(h):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))).strip()

def dedupe(doc):
    """A callout/pull quote must not repeat the paragraph above it on the same screen."""
    removed, dropped = [], []
    pat = re.compile(r'(<div class="callout warn">.*?</div>|<blockquote class="pull">.*?</blockquote>)', re.S)
    pos = 0
    while True:
        m = pat.search(doc, pos)
        if not m: break
        block = m.group(0)
        inner = (re.search(r'<p>(.*?)</p>', block, re.S).group(1).strip() if block.startswith('<div')
                 else re.sub(r'^<blockquote class="pull">|</blockquote>$', '', block).strip())
        prev = doc[:m.start()].rstrip()
        pm = re.search(r'(<p id="[^"]+"[^>]*>)((?:(?!</p>).)*)(</p>)\s*(?:</ul>|</ol>|</div>)*\s*$', prev, re.S)
        if not pm or not inner:
            pos = m.end(); continue
        body = pm.group(2)
        hit = inner if inner in body else None
        if hit is None:
            # source paragraphs are often hard-wrapped: match with whitespace-insensitive regex
            wm = re.search(r'\s+'.join(re.escape(w) for w in inner.split()), body)
            if wm: hit = wm.group(0)
        if hit is None and plain(inner) in plain(body):
            # same words, different inline markup: locating by plain text is unsafe -> report
            print(f"NOTE dedupe: same sentence, different markup (fix by hand): {plain(inner)[:70]!r}")
        if hit is None:
            pos = m.end(); continue
        if body.strip().startswith(hit):
            # duplicate of the topic sentence: the paragraph needs it, drop the block
            doc = doc[:m.start()].rstrip('\n') + '\n' + doc[m.end():].lstrip('\n')
            dropped.append(plain(inner)[:60]); pos = m.start(); continue
        newbody = re.sub(r'\s{2,}', ' ', body.replace(hit, '', 1)).strip()
        if not re.search(r'[.!?]', plain(newbody)):
            pos = m.end(); continue
        doc = doc[:pm.start(2)] + newbody + doc[pm.end(2):]
        removed.append(plain(inner)[:60])
        pos = m.start() - (len(body) - len(newbody)) + len(block)
    return doc, removed, dropped

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('artifact'); ap.add_argument('--plans', default='plans'); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    src = open(a.artifact, encoding='utf8').read(); out = src

    if 'aside.takeaway' not in out:
        css = open(os.path.join(HERE, '..', 'assets', 'structure.css'), encoding='utf8').read()
        out = out.replace('</style>', '\n' + css + '\n</style>', 1)

    plans = sorted((f for f in os.listdir(a.plans) if re.fullmatch(r'u\d+\.json', f)), key=lambda f: int(f[1:-5]))
    n_edits = 0
    for f in plans:
        plan = json.load(open(os.path.join(a.plans, f)))
        uid = plan.get('unit') or f[:-5]
        span = find_section(out, uid)
        if not span: sys.exit(f"{uid}: section not found")
        st, en = span; sec = out[st:en]
        if plan.get('lede'):
            m = re.search(UNIT_Q, sec, re.S) or re.search(LEDE_FALLBACK, sec, re.S)
            if not m: sys.exit(f"{uid}: no unit question or heading to place the lede after")
            sec = sec[:m.end()] + plan['lede'] + '\n' + sec[m.end():]
        for pid, new in (plan.get('replace') or {}).items():
            sp = elem_span(sec, pid)
            if not sp: sys.exit(f"{uid}: replace target {pid} not found")
            if f'id="{pid}"' not in new: sys.exit(f"{uid}: replacement for {pid} drops the id")
            sec = sec[:sp[0]] + new + sec[sp[1]:]; n_edits += 1
        for pid, new in (plan.get('insert_after') or {}).items():
            sp = elem_span(sec, pid)
            if not sp: sys.exit(f"{uid}: insert target {pid} not found")
            sec = sec[:sp[1]] + '\n\n' + new + sec[sp[1]:]; n_edits += 1
        if plan.get('takeaway'):
            m = re.search(END_ANCHOR, sec)
            pos = m.start() if m else sec.rfind('</section>')
            sec = sec[:pos] + plan['takeaway'] + '\n\n' + sec[pos:]
        out = out[:st] + sec + out[en:]

    out, removed, dropped = dedupe(out)
    open(a.out, 'w', encoding='utf8').write(out)

    def text(doc):
        d = re.sub(r'<script.*?</script>|<style.*?</style>', '', doc, flags=re.S)
        return html.unescape(re.sub(r'<[^>]+>', ' ', d))
    num = re.compile(r'(?<![\w.])[+\-−]?\d(?:[\d,]*\d)?(?:\.\d+)?%?')   # no trailing comma: "1998," == "1998."
    b, af = Counter(num.findall(text(src))), Counter(num.findall(text(out)))
    lost = {k: v - af[k] for k, v in b.items() if af[k] < v}
    new = set(af) - set(b)
    ids_lost = set(re.findall(r'\bid="([^"]+)"', src)) - set(re.findall(r'\bid="([^"]+)"', out))
    def lostc(pat):
        cb, ca = Counter(re.findall(pat, src)), Counter(re.findall(pat, out))
        return {k: v for k, v in cb.items() if ca[k] < v}
    print(f"plans applied: {len(plans)}, replace/insert edits: {n_edits}, "
          f"de-duplicated: {len(removed)} sentence(s) removed from paragraphs, {len(dropped)} block(s) dropped")
    print("numeric tokens lost:", lost or "none"); print("numeric tokens NEW:", new or "none")
    print("ids lost:", ids_lost or "none")
    print("<strong> lost:", lostc(r'<strong>(.*?)</strong>') or "none",
          "| refs lost:", lostc(r'<span class="ref">(.*?)</span>') or "none",
          "| hrefs lost:", lostc(r'href="([^"]+)"') or "none")
    print("devices:", dict(Counter(re.findall(
        r'<(p class="lede"|aside class="takeaway"|ul class="pts"|ol class="pts"|table class="contrast"|div class="callout warn"|blockquote class="pull"|b class="ri")', out))))
    if lost or new or ids_lost:
        print("INTEGRITY FAIL"); return 1
    print("INTEGRITY OK -> run visual_audit.js, screenshot.py, and the audit's check_form")
    return 0

if __name__ == '__main__':
    sys.exit(main())
