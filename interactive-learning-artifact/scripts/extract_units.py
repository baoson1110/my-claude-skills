#!/usr/bin/env python3
"""
Stage 4c input builder. Writes one text file per unit (pass A) plus one
whole-body file in reading order (pass B).

    python3 extract_units.py artifact.html --out coldread/

The one rule that matters: a cold reader must see EVERYTHING a reader sees.
An earlier version pulled only <p id>, <figcaption> and the key-terms box, and
silently dropped every widget -- predict-before-reveal, the self-test, any
interactive panel. Content living only in a widget then looked *missing* to the
reader, which produced a confident finding about a paragraph that was never
absent. If you add a new reader-facing surface to the artifact, add it here.

v6 (2026-11-07): each part's Key takeaways block (aside.keys, after the part's last
unit) goes into ALL.txt where it sits and into keysN.txt; the generated #keys-all copy
is skipped (it repeats the part blocks verbatim).

v5 (2026-10-09): predicts, supplement blocks (.supp), part summaries (details.sum),
widget readouts (.read) and tooltip terms (.term[data-tip]) are rewritten in the rendered DOM
into tagged paragraphs, so the cold reader sees them as a reader does. Use the
playwright-enabled interpreter (e.g. a venv) -- without it these surfaces are not extracted.

Text-form devices (2026-09-16): p.lede, div.idea (topic sentence + ul/ol.pts or a
table.contrast, carrying the paragraph id), blockquote.pull, aside.takeaway. A
div.idea is flattened to "[id] topic sentence • item • item" so the reader sees
the list AS a list and can judge its form, not only its content.
"""
import re, sys, html, os, argparse

def strip(s):
    s = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", s, flags=re.I)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()

def flatten_ideas(body):
    """Replace every <div class="idea" id=X> ... </div> (balanced) with a single
    <p id=X> whose text keeps the list/table structure as ' • ' / ' | ' separators."""
    out, i = [], 0
    pat = re.compile(r'<div class="idea" id="([^"]+)">')
    while True:
        m = pat.search(body, i)
        if not m:
            out.append(body[i:]); break
        out.append(body[i:m.start()])
        j, depth = m.end(), 1
        while depth:
            n = re.compile(r'<div\b|</div>').search(body, j)
            if not n:
                sys.exit(f"unbalanced <div class=\"idea\" id=\"{m.group(1)}\">")
            j = n.end(); depth += 1 if n.group(0).startswith('<div') else -1
        inner = body[m.end():j - 6]
        inner = re.sub(r'<p class="svgtext">(.*?)</p>', r' [FIGURE LABELS: \1] ', inner, flags=re.S)
        inner = re.sub(r'<figcaption>', ' [FIGURE CAPTION: ', inner).replace('</figcaption>', '] ')
        inner = re.sub(r'</p>\s*<p\b', ' ¶ <p', inner)   # keep paragraph breaks inside an idea block visible
        inner = re.sub(r'</?p\b[^>]*>', ' ', inner)      # inner <p> would end the outer match early
        inner = re.sub(r'<li[^>]*>', ' • ', inner)
        inner = re.sub(r'<t[dh][^>]*>', ' | ', inner)
        inner = re.sub(r'</tr>', ' ;', inner)
        out.append(f'<p id="{m.group(1)}">{inner}</p>')
        i = j
    return "".join(out)

# every reader-facing surface, in document order
SURFACES = re.compile(
    r'<p id="([^"]+)"[^>]*>(.*?)</p>'          # anchored body paragraph (incl. flattened .idea)
    r'|<figcaption>(.*?)</figcaption>'          # figure caption (+ storyline, impl notes)
    r'|<div class="(?:[^"]*keyterms[^"]*|terms)">(.*?)</div>'
    r'|<div class="widget"[^>]*>(.*?)</div>\s*(?=<(?:p|div|figure|section|h\d|aside|blockquote))'
    r'|<div class="callout[^"]*">(.*?)</div>'
    r'|<table[^>]*>(.*?)</table>'
    r'|<p class="lede">(.*?)</p>'
    r'|<blockquote class="pull[^"]*">(.*?)</blockquote>'
    r'|<aside class="takeaway">(.*?)</aside>'
    r'|<details class="deep">\s*<summary>(.*?)</summary>(.*?)</details>'   # v3 collapsed deep block
    r'|<p class="svgtext">(.*?)</p>'            # labels of a script-drawn SVG figure (rendered first)
    r'|<div class="math[^"]*" data-fallback="([^"]*)"'  # display formula (its plain-text fallback)
    r'|<p class="formula-note">(.*?)</p>'       # symbol definitions under a formula
    r'|<p class="readout"[^>]*>(.*?)</p>'       # live readout of an interactive figure (initial state)
    r'|<p>(.*?)</p>'                             # un-anchored body paragraph (no id) -- still read
    r'|<div class="(?:ctrl|toggle|chk)"[^>]*>(.*?)</div>'      # controls of an interactive figure (button labels, readout)
    r'|<p class="svgstates">(.*?)</p>'          # what an interactive figure shows after each control
    r'|<p class="(predictq|suppopen|sumtext|why|back|ref|cap)">(.*?)</p>'   # v5 lesson surfaces
    r'|<(?:ul|ol)(?: (?:id|class)="[^"]*")*>(.*?)</(?:ul|ol)>'
    r'|<pre[^>]*>(.*?)</pre>',           # plain list (inside supplement blocks etc.)

    re.S)

def unit_text(uid, body):
    out = []
    for tag, pat in (("coord", r'<p class="coord">(.*?)</p>'),
                     ("title", r'<h2[^>]*>(.*?)</h2>'),
                     ("question", r'<p class="(?:unit-q|uq)">(.*?)</p>'),
                     ("lede", r'<p class="lede">(.*?)</p>')):
        m = re.search(pat, body, re.S)
        if m:
            out.append(f"UNIT {tag.upper()}: {strip(m.group(1))}")
    out.append("")
    body = flatten_ideas(body)
    for m in SURFACES.finditer(body):
        if m.group(1):   out.append(f"[{m.group(1)}] {strip(m.group(2))}")
        elif m.group(3): out.append(f"[FIGURE CAPTION] {strip(m.group(3))}")
        elif m.group(4): out.append(f"[KEY TERMS BOX] {strip(m.group(4))}")
        elif m.group(5): out.append(f"[WIDGET] {strip(m.group(5))}")
        elif m.group(6): out.append(f"[CALLOUT] {strip(m.group(6))}")
        elif m.group(7): out.append(f"[TABLE] {strip(m.group(7))}")
        elif m.group(8): out.append(f"[LEDE] {strip(m.group(8))}")
        elif m.group(9): out.append(f"[PULL QUOTE] {strip(m.group(9))}")
        elif m.group(10): out.append("[TAKEAWAY BOX] " + strip(re.sub(r'<li[^>]*>', ' • ', m.group(10))))
        elif m.group(11) is not None: out.append(f"[DEEP BLOCK, collapsed: {strip(m.group(11))}] {strip(m.group(12))}")
        elif m.group(13) is not None: out.append(f"[FIGURE LABELS] {strip(m.group(13))}")
        elif m.group(14) is not None: out.append(f"[FORMULA] {html.unescape(m.group(14))}")
        elif m.group(15) is not None: out.append(f"[FORMULA NOTE] {strip(m.group(15))}")
        elif m.group(16) is not None: out.append(f"[FIGURE READOUT] {strip(m.group(16))}")
        elif m.group(17) is not None: out.append(f"[UNANCHORED PARAGRAPH] {strip(m.group(17))}")
        elif m.group(18) is not None:
            if not strip(m.group(18)): continue
            out.append(f"[FIGURE CONTROLS] {strip(m.group(18))}")
        elif m.group(19) is not None: out.append(f"[FIGURE STATES] {strip(m.group(19))}")
        elif m.group(20) is not None:
            lab = {"predictq": "PREDICT (first block; answer is in the text below)", "suppopen": "SUPPLEMENT BLOCK",
                   "sumtext": "UNIT SUMMARY (Tóm lại, last block of the unit)", "why": "WHY THIS DEEP-DIVE", "back": "BACK TO THE PREDICT",
                   "ref": "REFERENCE", "cap": "FIGURE CAPTION"}[m.group(20)]
            out.append(f"[{lab}] {strip(m.group(21))}")
        elif m.group(22) is not None:
            out.append("[LIST] " + strip(re.sub(r'<li[^>]*>', ' • ', m.group(22))))
        elif m.group(23) is not None:
            out.append("[CODE] " + strip(m.group(23)))
        out.append("")
    return "\n".join(out)

def render(path):
    """Figures here are drawn by script into empty containers. Render the page (playwright),
    let the figures draw, and return the DOM with every <svg> replaced by a <p class="svgtext">
    holding its text labels in document order -- so the cold reader sees what each figure says.
    Falls back to the static file (with a loud warning) when playwright is unavailable."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("WARNING: playwright missing -- script-drawn figure labels NOT extracted")
        return open(path, encoding="utf-8").read()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 900})
        pg.goto("file://" + os.path.abspath(path)); pg.wait_for_timeout(2000)
        # interactive figures: press every control button once and record what the figure then
        # shows, so states behind a click reach the cold reader too (appended after the figure)
        pg.evaluate("""() => { document.querySelectorAll('figure, .widget').forEach(f => {
            const bs = [...f.querySelectorAll('.ctrl button:not(.chip)')]; if (!bs.length) return;
            const rec = [];
            bs.forEach(b => { b.click(); const s = f.querySelector('svg');
              const t = s ? [...s.querySelectorAll('text')].map(e => e.textContent.trim()).filter(Boolean).join(' · ') : '';
              const r = [...f.querySelectorAll('.readout, .read')].map(e => e.textContent.trim()).filter(Boolean).join(' ');
              rec.push('[after pressing "' + b.textContent.trim() + '"] ' + t + (r ? ' | readout: ' + r : '')); });
            if (bs[0]) bs[0].click();
            const q = document.createElement('p'); q.className = 'svgstates'; q.textContent = rec.join('  ');
            f.appendChild(q); }); }""")
        # v5 surfaces -> tagged paragraphs (after the control loop, which reads .read)
        pg.evaluate("""() => {
            const mk = (cls, txt) => { const p = document.createElement('p'); p.className = cls; p.textContent = txt; return p; };
            document.querySelectorAll('.term[data-tip]').forEach(t => t.insertAdjacentText('afterend', ' [tooltip: ' + t.dataset.tip + ']'));
            document.querySelectorAll('.predict').forEach(d => {
              const q = [...d.querySelectorAll('p')].map(p => p.textContent.trim()).join(' ');
              const o = [...d.querySelectorAll('button')].map(b => '• ' + b.textContent.trim()).join(' ');
              d.replaceWith(mk('predictq', q + ' OPTIONS: ' + o)); });
            document.querySelectorAll('.read').forEach(r => r.replaceWith(mk('readout',
              [...r.children].map(c => c.textContent.trim().replace(/\\s+/g, ' ')).join(' | '))));
            document.querySelectorAll('.supp').forEach(sp => { const h = sp.querySelector('.hd');
              const p = mk('suppopen', (h ? h.textContent.trim().replace(/\\s+/g, ' ') : 'SUPPLEMENT') + ' (id=' + sp.id + ')');
              if (h) h.replaceWith(p); else sp.prepend(p); });
            document.querySelectorAll('aside.usum').forEach(d => d.replaceWith(mk('sumtext',
              [...d.querySelectorAll('li')].map(l => '• ' + l.textContent.trim()).join(' '))));
            document.querySelectorAll('details.sum').forEach(d => d.replaceWith(mk('sumtext',
              '(collapsed by default) ' + [...d.querySelectorAll('li')].map(l => '• ' + l.textContent.trim()).join(' '))));
        }""")
        # inline KaTeX -> its TeX source (KaTeX draws roots with nested <svg>, which would
        # otherwise become <p> inside <p> and truncate the paragraph)
        pg.evaluate("""() => { document.querySelectorAll('.katex').forEach(k => {
            if (k.closest('.math')) return;
            const a = k.querySelector('annotation');
            k.replaceWith(document.createTextNode(' ' + (a ? a.textContent : k.textContent) + ' ')); }); }""")
        pg.evaluate("""() => { document.querySelectorAll('svg').forEach(s => {
            const t = [...s.querySelectorAll('text')].map(e => e.textContent.trim()).filter(Boolean).join(' · ');
            const q = document.createElement('p'); q.className = 'svgtext'; q.textContent = t; s.replaceWith(q); });
            document.querySelectorAll('.katex').forEach(k => { const m = k.closest('.math'); if (m) { if (m.tagName === 'SPAN') m.textContent = m.dataset.fallback || ''; else m.innerHTML = ''; } }); }""")
        h = pg.content(); b.close()
    return h

def side_text(tag, body):
    """Overview / part opener: every visible text block, in order."""
    out = []
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>|<h3[^>]*>(.*?)</h3>|<p(?: class="(?:kicker|cap|sumtext|q)")?(?: id="[^"]*")?>(.*?)</p>'
                         r'|<figcaption>(.*?)</figcaption>|<p class="svgtext">(.*?)</p>|<div class="qcard">(.*?)</div>', body, re.S):
        g = m.groups()
        if g[0]: out.append(f"{tag} TITLE: {strip(g[0])}")
        elif g[1] and not g[5]: out.append(f"[PART HEADING] {strip(g[1])}")
        elif g[2]: out.append(f"[TEXT] {strip(g[2])}")
        elif g[3]: out.append("[FIGURE CAPTION + STORYLINE] " + strip(re.sub(r'<li[^>]*>', ' • ', g[3])))
        elif g[4]: out.append(f"[FIGURE LABELS] {strip(g[4])}")
        elif g[5]: out.append("[UNIT CARD] " + strip(re.sub(r'<li[^>]*>', ' • ', g[5])))
        out.append("")
    return "\n".join(out)

def keys_text(body):
    """Key takeaways block: heading, 'term — line' per concept, '• bullet' per takeaway."""
    out = [f"[KEY TAKEAWAYS] {strip(h)}" for h in re.findall(r'<h3[^>]*>(.*?)</h3>', body, re.S)]
    out += [f"[KEY CONCEPT] {strip(t)} — {strip(d)}" for t, d in re.findall(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', body, re.S)]
    out += [f"[TAKEAWAY] • {strip(li)}" for li in re.findall(r'<li[^>]*>(.*?)</li>', body, re.S)]
    return "\n".join(out) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("artifact")
    ap.add_argument("--out", default="coldread")
    a = ap.parse_args()
    art = render(a.artifact)
    os.makedirs(a.out, exist_ok=True)

    units = re.findall(r'<section\b[^>]*\bid="(u\d+)"[^>]*>(.*?)</section>', art, re.S)
    units.sort(key=lambda t: int(t[0][1:]))
    if not units:
        sys.exit("no <section id=\"uN\"> units found -- is this the right file?")

    allparts = []
    hero = re.search(r'<div class="hero(?:-q)?">(.*?)</div>', art, re.S)
    if hero:
        allparts.append("HERO QUESTION OF THE WHOLE ARTIFACT: " + strip(hero.group(1)) + "\n")
    ov = re.search(r'<section\b[^>]*\bid="overview"[^>]*>(.*?)</section>', art, re.S)
    if ov:
        txt = side_text("OVERVIEW", ov.group(1))
        open(os.path.join(a.out, "overview.txt"), "w", encoding="utf-8").write(txt)
        allparts.append("=" * 70 + "\nOVERVIEW\n" + txt)
    parts = {m.start(): (m.group(1), m.group(2)) for m in
             re.finditer(r'<section\b[^>]*\bid="(part\d+)"[^>]*>(.*?)</section>', art, re.S)}
    upos = {m.group(1): m.start() for m in re.finditer(r'<section\b[^>]*\bid="(u\d+)"', art)}
    done = set()
    ka = re.search(r'<section\b[^>]*\bid="keys-all".*?</section>', art, re.S)
    keys = [(m.start(), m.group(1), m.group(2)) for m in
            re.finditer(r'<aside class="keys" id="(keys\d+)">(.*?)</aside>', art, re.S)
            if not (ka and ka.start() <= m.start() < ka.end())]
    def emit_keys(before):
        for pos, kid, kbody in keys:
            if pos < before and kid not in done:
                done.add(kid); txt = keys_text(kbody)
                open(os.path.join(a.out, kid + ".txt"), "w", encoding="utf-8").write(txt)
                allparts.append("=" * 70 + f"\n{kid} (end of part)\n" + txt)
    for uid, body in units:
        emit_keys(upos.get(uid, 0))
        for pos, (pid, pbody) in sorted(parts.items()):
            if pos < upos.get(uid, 0) and pid not in done:
                done.add(pid); txt = side_text("PART OPENER", pbody)
                open(os.path.join(a.out, pid + ".txt"), "w", encoding="utf-8").write(txt)
                allparts.append("=" * 70 + f"\n{pid}\n" + txt)
        txt = unit_text(uid, body)
        open(os.path.join(a.out, uid + ".txt"), "w", encoding="utf-8").write(txt)
        allparts.append("=" * 70 + f"\n{uid}\n" + txt)

    emit_keys(len(art))
    # v5.2: the recap map (answers filled in) closes the chapter; pass B reads it last
    rc = re.search(r'<section\b[^>]*\bid="recap"[^>]*>(.*?)</section>', art, re.S)
    if rc:
        txt = side_text("RECAP MAP", rc.group(1))
        open(os.path.join(a.out, "recap.txt"), "w", encoding="utf-8").write(txt)
        allparts.append("=" * 70 + "\nRECAP MAP (after the last unit)\n" + txt)
    # the self-test is reader-facing and can contradict the body, so pass B sees it
    st = re.search(r'<section\b[^>]*\bid="selftest"[^>]*>(.*?)</section>', art, re.S)
    if st:
        allparts.append("=" * 70 + "\nSELF-TEST\n" + unit_text("selftest", st.group(1)))
    open(os.path.join(a.out, "ALL.txt"), "w", encoding="utf-8").write("\n".join(allparts))

    # loud sanity check: reader-visible text that never made it into the input
    body_only = re.sub(r'<section\b[^>]*\bid="(?:coverage|recap|keys-all)".*?</section>', "", art, flags=re.S)
    seen = " ".join(allparts)
    probes = (re.findall(r'<p class="q">(.*?)</p>', body_only, re.S)
              + [li for blk in re.findall(r'<(?:ul|ol) class="pts">(.*?)</(?:ul|ol)>|<aside class="takeaway">(.*?)</aside>', body_only, re.S)
                 for li in re.findall(r'<li[^>]*>(.*?)</li>', "".join(blk), re.S)]
              + re.findall(r'<blockquote class="pull">(.*?)</blockquote>', body_only, re.S)
              + re.findall(r'<p class="lede">(.*?)</p>', body_only, re.S)
              + re.findall(r'<details class="deep">\s*<summary>(.*?)</summary>', body_only, re.S))
    probes += re.findall(r'<p class="svgtext">(.*?)</p>', body_only, re.S)
    probes += re.findall(r'<figcaption>(.*?)</figcaption>', body_only, re.S)
    probes += re.findall(r'<div class="qcard">(.*?)</div>', body_only, re.S)
    probes += re.findall(r'<p class="(?:q|ref|wlab)">(.*?)</p>', body_only, re.S)
    # every visible sentence of the reading surfaces (not coverage/notes)
    read = re.sub(r'<section\b[^>]*\bid="(?:coverage|notes|recap|keys-all)".*?</section>', " ", art, flags=re.S)
    read = re.sub(r'<(script|style|nav)\b.*?</\1>|<div class="topbar">.*?</div>', " ", read, flags=re.S)
    for blk in re.findall(r'<main>(.*?)</main>', read, re.S) or [read]:
        blk = re.sub(r'</(?:p|li|h\d|div|td|th|tr|figcaption|summary|button|blockquote|aside|span|dt|dd)>|<br\s*/?>', ' \x00 ', blk)
        blk = re.sub(r'<(?:p|li|h\d|div|td|th|tr|figcaption|summary|button|blockquote|aside|span|dt|dd)\b[^>]*>', ' \x00 ', blk)
        for chunk in strip(blk).split("\x00"):
            for s in re.split(r'(?<=[.!?])\s+', chunk.strip()):
                if len(s) > 40: probes.append(s)
    seen = re.sub(r"\s+", " ", seen)   # ch6 run: never re-strip -- a literal "<" in text would eat content (lessons 2026-10-10 ch3)
    missed = [t for t in probes if strip(t)[:40] and re.sub(r"\s+"," ",strip(t))[:40] not in seen]
    print(f"{len(units)} unit file(s) + ALL.txt written to {a.out}/")
    if missed:
        print(f"WARNING: {len(missed)} reader-facing text(s) missing from the extract -- "
              f"fix SURFACES before running the cold read:")
        for t in missed[:int(os.environ.get("SHOW_MISSED", 5))]:
            print("  -", strip(t)[:90])
        sys.exit(1)

if __name__ == "__main__":
    main()
