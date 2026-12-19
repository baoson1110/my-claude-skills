#!/usr/bin/env python3
"""Build the chapter-wide review page from the unit summaries and part key concepts.

    python3 collect_keys.py artifact.html

v6: every unit ends with <aside class="usum" id="sumN"> ("Tóm lại") and every part's
last unit is followed by <aside class="keys" id="keysN"> (Key concepts). This script
writes <section id="keys-all"> right after the recap map (or before #notes): per part,
its title, its key concepts, then each unit's question (linked) with a copy of its
summary. Copies are generated, never hand-written, so the review page cannot drift.
Idempotent: an existing #keys-all is replaced. Rerun after any fix to a summary/keys.
"""
import re
import sys

TITLE = "Ôn nhanh: key takeaways cả chương"


def plain(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


def copy(block):
    """Drop the block's id (ids stay unique) and point back to the original."""
    m = re.search(r'\bid="([^"]+)"', block)
    block = re.sub(r'\s\bid="[^"]+"', "", block, count=1)
    return block.replace(">", f' data-src="{m.group(1)}">', 1) if m else block


def build(art: str) -> str:
    art = re.sub(r'\s*<section id="keys-all">.*?</section>\n?', "\n", art, flags=re.S)
    parts = [(m.group(1), m.start()) for m in re.finditer(r'<section\b[^>]*\bid="part(\d+)"', art)]
    if not parts:
        sys.exit('no <section id="partN"> found')
    out = []
    for i, (n, start) in enumerate(parts):
        end = parts[i + 1][1] if i + 1 < len(parts) else len(art)
        chunk = art[start:end]
        ph = re.search(r"<h2[^>]*>(.*?)</h2>", chunk, flags=re.S)
        ptitle = re.sub(r'<span class="sec">(.*?)</span>\s*(?:<br\s*/?>)?', r"\1 · ", ph.group(1), flags=re.S) if ph else f"Phần {n}"
        rows = [f'<div class="kpart">\n<h3>{plain(ptitle)}</h3>']
        k = re.search(r'<aside class="keys"[^>]*>.*?</aside>', chunk, flags=re.S)
        if k:
            rows.append(copy(k.group(0)))
        for um in re.finditer(r'<section\b[^>]*\bid="(u\d+)"[^>]*>(.*?)</section>', chunk, flags=re.S):
            uid, body = um.group(1), um.group(2)
            h = re.search(r"<h2[^>]*>(.*?)</h2>", body, flags=re.S)
            sec = re.search(r'<span class="sec">(.*?)</span>', h.group(1), flags=re.S) if h else None
            q = plain(re.sub(r'<span class="sec">.*?</span>', "", h.group(1), flags=re.S)) if h else uid
            s = re.search(r'<aside class="usum"[^>]*>.*?</aside>', body, flags=re.S)
            label = plain(sec.group(1)) if sec else uid
            rows.append(f'<div class="kunit"><h4><a href="#{uid}">{label}</a> {q}</h4>'
                        + (copy(s.group(0)) if s else "") + "</div>")
        rows.append("</div>")
        out.append("\n".join(rows))
    sec = f'<section id="keys-all">\n<h2>{TITLE}</h2>\n' + "\n".join(out) + "\n</section>\n"
    rc = re.search(r'<section id="recap">.*?</section>', art, flags=re.S)
    if rc:
        return art[:rc.end()] + "\n" + sec + art[rc.end():]
    nt = art.find('<section id="notes">')
    if nt < 0:
        sys.exit("neither #recap nor #notes found -- cannot place #keys-all")
    return art[:nt] + sec + art[nt:]


if __name__ == "__main__":
    path = sys.argv[1]
    out = build(open(path, encoding="utf-8").read())
    open(path, "w", encoding="utf-8").write(out)
    ka = re.search(r'<section id="keys-all">.*?</section>', out, flags=re.S).group(0)
    n_parts, n_sum, n_keys = (ka.count(f'class="{c}"') for c in ("kpart", "usum", "keys"))
    print(f"#keys-all: {n_parts} part(s), {n_sum} unit summary copies, {n_keys} key-concepts copies -> {path}")
