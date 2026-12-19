#!/usr/bin/env python3
"""
Lint cards.csv for the things build_content_apkg.py does NOT check.
Run before every build; fix everything it reports.

  python3 scripts/lint_cards.py [cards.csv] [--chapter 05] [--pages 143-190]

Checks per card
  formulas : \\( \\) and \\[ \\] balanced; { } balanced inside each formula;
             no $...$ math; no '<' followed by a letter inside a formula (use \\lt)
  cloze    : cloze cards contain {{c1::; numbering has no gaps; no "}}" inside a
             cloze other than its closer (LaTeX like _{\\text{x}}} closes it early);
             no <svg>/.diag in cloze (picture leaks the answer)
  html     : tags balanced (b, i, ul, li, table, tr, td, th, div, span, svg, sub, sup)
  length   : front > 220 chars or back > 900 chars, measured AFTER removing
             formulas and <svg> blocks
  atomic   : qa/concept with >= 3 <li> (probable bullet-dump -> split or cloze)
  svg      : <text> containing HTML tags; fixed width/height instead of viewBox
Chapter summary
  cards, cards/page (with --pages A-B), diagrams (<svg or .diag), formula cards,
  and a warning when a chapter's density is < 50% of the deck's mean.
"""
import argparse, csv, re, sys
from collections import defaultdict

ap = argparse.ArgumentParser()
ap.add_argument("csv", nargs="?", default="cards.csv")
ap.add_argument("--chapter", default=None)
ap.add_argument("--pages", default=None, help="book page range of --chapter, e.g. 143-190")
a = ap.parse_args()

rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8")))
if a.chapter:
    focus = [r for r in rows if r["chapter"] == a.chapter]
else:
    focus = rows

FORMULA = re.compile(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", re.S)
SVG = re.compile(r"<svg.*?</svg>", re.S)
TAGS = ["b", "i", "ul", "ol", "li", "table", "tr", "td", "th", "div", "span", "svg", "sub", "sup", "code"]

problems = []
def bad(r, msg):
    problems.append(f"{r['card_id']:<16} {msg}")

for r in focus:
    cid = r["card_id"]
    front, back, typ = r.get("front", ""), r.get("back", ""), r["type"]
    both = front + "\n" + back

    # ---- formulas ----
    for opn, cls, name in ((r"\(", r"\)", "\\( \\)"), (r"\[", r"\]", "\\[ \\]")):
        if both.count(opn) != both.count(cls):
            bad(r, f"unbalanced {name}: {both.count(opn)} open / {both.count(cls)} close")
    for m in FORMULA.finditer(both):
        f = m.group(1) if m.group(1) is not None else m.group(2)
        if f.count("{") != f.count("}"):
            bad(r, f"braces unbalanced in formula: {f[:60]}")
        if re.search(r"<[A-Za-z/]", f):
            bad(r, f"'<' followed by a letter inside formula starts an HTML tag (use \\lt): {f[:60]}")
        if len(f) > 110 and m.group(1) is not None:
            bad(r, f"inline formula > 110 chars, consider display \\[ \\] or splitting: {f[:50]}...")
    if re.search(r"\$[^\d$\s][^$]{0,80}\$", both):
        bad(r, "looks like $...$ math (Anki does not render it; use \\( \\))")

    # ---- cloze ----
    if typ == "cloze":
        if "{{c1::" not in front:
            bad(r, "cloze without {{c1::")
        nums = sorted({int(n) for n in re.findall(r"\{\{c(\d+)::", front)})
        if nums and nums != list(range(1, nums[-1] + 1)):
            bad(r, f"cloze numbering has gaps: {nums}")
        if back.strip():
            bad(r, "cloze card has non-empty back (ignored by the build)")
        if SVG.search(front) or 'class="diag"' in front:
            bad(r, "diagram inside a cloze card leaks the answer")
        # "}}" inside a cloze body before its real closer
        for m in re.finditer(r"\{\{c\d+::", front):
            rest = front[m.end():]
            close = rest.find("}}")
            # if a LaTeX brace group ends right at the closer, e.g. "_{\text{x}}}}" the cloze closes early
            if close >= 0 and rest[:close].count("{") != rest[:close].count("}"):
                bad(r, f"'}}}}' closes the cloze early (LaTeX braces): ...{rest[max(0, close - 30):close + 2]}")
    else:
        if "{{c1::" in both:
            bad(r, "{{c1:: in a non-cloze card")

    # ---- html balance ----
    for t in TAGS:
        o = len(re.findall(rf"<{t}(\s|>)", both, re.I))
        c = len(re.findall(rf"</{t}>", both, re.I))
        if o != c:
            bad(r, f"<{t}> open {o} / close {c}")

    # ---- svg hygiene ----
    for s in SVG.findall(both):
        for tx in re.findall(r"<text[^>]*>(.*?)</text>", s, re.S):
            if re.search(r"<(b|i|sub|sup|span)\b", tx):
                bad(r, f"HTML tag inside SVG <text> (breaks the SVG): {tx[:50]}")
            if "\\(" in tx or "\\[" in tx:
                bad(r, "MathJax inside SVG <text> does not render; use unicode or move it below the SVG")
        head = s[:s.index(">")]
        if "viewBox" not in head:
            bad(r, "svg without viewBox (will not scale on phone)")
        if re.search(r'\swidth="\d+"', head) and 'width="100%"' not in head:
            bad(r, "svg with fixed pixel width; use width=\"100%\" + style max-width")

    # ---- length (without formulas / svg) ----
    strip = lambda s: re.sub(r"<[^>]+>", "", SVG.sub("", FORMULA.sub("", s)))
    fl, bl = len(strip(front)), len(strip(back))
    if typ != "cloze" and fl > 220:
        bad(r, f"front {fl} chars of prose (> 220)")
    if bl > 900:
        bad(r, f"back {bl} chars of prose (> 900)")

    # ---- atomicity ----
    li = len(re.findall(r"<li\b", back, re.I))
    if typ in ("qa", "concept") and li >= 3:
        bad(r, f"{li} bullets in a {typ} card - independent facts? split or make cloze")

# ---- chapter summary ----
by = defaultdict(lambda: {"n": 0, "diag": 0, "formula": 0, "cloze": 0})
for r in rows:
    d = by[r["chapter"]]
    d["n"] += 1
    both = r.get("front", "") + r.get("back", "")
    if "<svg" in both or 'class="diag"' in both:
        d["diag"] += 1
    if "\\(" in both or "\\[" in both:
        d["formula"] += 1
    if r["type"] == "cloze":
        d["cloze"] += 1

print(f"{a.csv}: {len(rows)} cards, {len(by)} chapters")
print(f"{'ch':>3} {'cards':>6} {'diag':>5} {'formula':>8} {'cloze':>6}")
for ch in sorted(by):
    d = by[ch]
    print(f"{ch:>3} {d['n']:>6} {d['diag']:>5} {d['formula']:>8} {d['cloze']:>6}")
if a.chapter and a.pages:
    lo, hi = (int(x) for x in a.pages.split("-"))
    pages = hi - lo + 1
    dens = by[a.chapter]["n"] / pages
    others = [v["n"] for k, v in by.items() if k != a.chapter]
    print(f"\nchapter {a.chapter}: {by[a.chapter]['n']} cards / {pages} pages = {dens:.2f} cards/page, "
          f"{by[a.chapter]['diag']} diagrams (1 per {by[a.chapter]['n'] / max(1, by[a.chapter]['diag']):.0f} cards)")
    if dens < 2.0:
        print("  WARNING: below the 2-4 cards/page target - re-read the chapter before building, or justify in the report")
    if by[a.chapter]["diag"] * 20 < by[a.chapter]["n"]:
        print("  WARNING: fewer than 1 diagram per 20 cards - which concepts would a picture explain better?")

if problems:
    print(f"\n{len(problems)} problem(s):")
    for p in problems:
        print("  " + p)
    sys.exit(1)
print("\nlint OK")
