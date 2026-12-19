#!/usr/bin/env python3
"""
Build an Anki .apkg of BOOK CONTENT flashcards from cards.csv.

Stable identity: GUID is derived from (book_slug, card_id) only.
Edit front/back/source freely - Anki updates the note in place and
PRESERVES review progress. NEVER change how the GUID is generated,
and never renumber or reuse a card_id.

Shared across ALL book decks (itbb, dmls, dlrs, ...): MODEL_ID_BASIC /
MODEL_ID_CLOZE, the field lists, templates and CSS below. Changing any of
them creates a second note type in Anki and breaks in-place updates.
Per book, edit ONLY the block marked below.

Usage: python3 build_content_apkg.py [cards.csv] [out.apkg]
Needs: pip3 install genanki
"""
import csv
import re
import sys
import zlib

import genanki

SRC = sys.argv[1] if len(sys.argv) > 1 else "cards.csv"

# ======= ONLY THESE FOUR THINGS CHANGE PER BOOK =======
BOOK_NAME = "Book Title As Shown In Anki"        # deck parent name
BOOK_SLUG = "slug"                                # card_id prefix: <slug>-chNN-NNN, also GUID namespace
OUT = sys.argv[2] if len(sys.argv) > 2 else "Book-Title.apkg"
CHAPTER_TITLES = {
    "01": "Chapter one title",
    "02": "Chapter two title",
}
# =======================================================

# Fixed across every book so note types stay stable forever.
MODEL_ID_BASIC = 1_800_000_101
MODEL_ID_CLOZE = 1_800_000_102

CSS = """
.card {
  font-family: -apple-system, "Helvetica Neue", sans-serif;
  font-size: 18px;
  text-align: left;
  color: #23281f;
  background: #fbfaf5;
  padding: 20px 18px;
  line-height: 1.6;
}
.nightMode.card, .night_mode .card { color: #e9e7dd; background: #1c2023; }

.q { font-size: 21px; font-weight: 600; line-height: 1.45; }
.term { font-size: 26px; font-weight: 600; text-align: center; }

hr#answer { border: none; border-top: 1px solid #d6d5c4; margin: 18px 0 16px; }
.nightMode hr#answer, .night_mode hr#answer { border-top-color: #2d3236; }

.a { font-size: 17px; }
.a ul { margin: 6px 0 0 0; padding-left: 20px; }
.a li { margin-bottom: 5px; }

.label {
  font-family: ui-monospace, "SF Mono", Menlo, monospace;
  font-size: 10.5px; letter-spacing: 0.1em; text-transform: uppercase;
  color: #8b9086; margin-bottom: 4px;
}
.nightMode .label, .night_mode .label { color: #6f746a; }

.src {
  margin-top: 18px; padding-top: 9px;
  border-top: 1px dashed rgba(139, 144, 134, 0.45);
  font-family: ui-monospace, "SF Mono", Menlo, monospace;
  font-size: 12px; color: #8b9086;
}
.nightMode .src, .night_mode .src { color: #6f746a; }

.cloze { font-weight: 600; color: #1f5f6b; }
.nightMode .cloze, .night_mode .cloze { color: #5bb6c4; }

/* ---- diagram primitives: pure HTML/CSS, no media files ---- */
.diag { margin: 14px 0; overflow-x: auto; }
.diag-cap {
  font-family: ui-monospace, "SF Mono", Menlo, monospace;
  font-size: 11px; letter-spacing: 0.06em; text-transform: uppercase;
  color: #8b9086; text-align: center; margin-top: 8px;
}
.nightMode .diag-cap, .night_mode .diag-cap { color: #6f746a; }

.row { display: flex; gap: 8px; justify-content: center; flex-wrap: wrap; }
.row + .row { margin-top: 8px; }

.node {
  border: 1px solid currentColor; border-radius: 7px;
  padding: 7px 11px; font-size: 14px; text-align: center;
  background: rgba(127, 140, 120, 0.10); min-width: 74px;
}
.node.hd {
  font-family: ui-monospace, "SF Mono", Menlo, monospace;
  font-size: 10.5px; letter-spacing: 0.08em; text-transform: uppercase;
  border-style: dashed; background: none; opacity: 0.75;
}
.node.hot { background: rgba(31, 95, 107, 0.22); border-width: 2px; font-weight: 600; }
.node.dim { opacity: 0.55; }
.arrow { text-align: center; font-size: 15px; opacity: 0.6; margin: 5px 0; }

.tbl { border-collapse: collapse; margin: 0 auto; font-size: 14px; }
.tbl th, .tbl td { border: 1px solid currentColor; padding: 6px 11px; text-align: center; }
.tbl th {
  font-family: ui-monospace, "SF Mono", Menlo, monospace;
  font-size: 10.5px; letter-spacing: 0.08em; text-transform: uppercase;
  background: rgba(127, 140, 120, 0.14);
}
.tbl td.on { background: rgba(31, 95, 107, 0.20); font-weight: 600; }

.venn { position: relative; height: 132px; max-width: 330px; margin: 0 auto; }
.venn i {
  position: absolute; top: 6px; width: 118px; height: 118px;
  border: 1px solid currentColor; border-radius: 50%;
  font-style: normal; font-size: 12px; text-align: center;
  display: flex; align-items: center; justify-content: center;
}
.venn i.a { left: 0; background: rgba(31, 95, 107, 0.16); }
.venn i.o { left: 104px; background: rgba(168, 99, 43, 0.16); }
.venn i.b { left: 208px; background: rgba(31, 95, 107, 0.16); }
.venn i span { transform: translateY(-2px); }

.spec { display: flex; max-width: 460px; margin: 0 auto; font-size: 12.5px; text-align: center; }
.spec div { flex: 1; border: 1px solid currentColor; padding: 7px 4px; }
.spec div:first-child { border-radius: 7px 0 0 7px; }
.spec div:last-child { border-radius: 0 7px 7px 0; }
.spec div + div { border-left: none; }
.spec b { display: block; font-size: 13.5px; margin-bottom: 2px; }
.spec-ax {
  display: flex; justify-content: space-between; max-width: 460px; margin: 5px auto 0;
  font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: 11px; opacity: 0.7;
}

.chart { display: block; margin: 0 auto; max-width: 100%; height: auto; }
.chart .ln { fill: none; stroke: currentColor; stroke-width: 1.6; }
.chart .ln.px { opacity: 0.4; }
.chart .ln.slow { stroke-dasharray: 5 3; }
.chart text { font-size: 10px; fill: currentColor; opacity: 0.75; }

/* black-box schematic: Data / Research on the left, model stack on the right */
.bb { display: flex; gap: 10px; align-items: center; justify-content: center; }
.bb-side { display: flex; flex-direction: column; gap: 30px; }
.bb-main { flex: 1; max-width: 420px; }

/* 2x2 decision matrix */
.mtx { border-collapse: collapse; margin: 0 auto; font-size: 13px; }
.mtx td, .mtx th { border: 1px solid currentColor; padding: 8px 10px; text-align: center; }
.mtx th {
  font-family: ui-monospace, "SF Mono", Menlo, monospace;
  font-size: 10px; letter-spacing: 0.07em; text-transform: uppercase;
  border: none; opacity: 0.75;
}
.mtx td.yes { background: rgba(31, 95, 107, 0.22); font-weight: 600; }
.mtx td.no { background: rgba(127, 140, 120, 0.10); opacity: 0.8; }

/* left-to-right process strip */
.flow { display: flex; align-items: stretch; justify-content: center; flex-wrap: wrap; gap: 4px; }
.flow .step {
  border: 1px solid currentColor; border-radius: 7px; padding: 8px 12px;
  font-size: 13.5px; text-align: center; max-width: 150px;
  background: rgba(127, 140, 120, 0.10);
}
.flow .step b { display: block; margin-bottom: 3px; }
.flow .sep { align-self: center; opacity: 0.55; font-size: 15px; }

/* side-by-side branch columns under a tree */
.cols { display: flex; gap: 16px; justify-content: center; align-items: flex-start; }
.col { display: flex; flex-direction: column; gap: 6px; }
.col .node { min-width: 128px; }
"""

BASIC_FRONT = '<div class="q">{{Front}}</div>'
BASIC_BACK = """<div class="q">{{Front}}</div>

<hr id="answer">

<div class="a">{{Back}}</div>

{{#Source}}<div class="src">{{Source}}</div>{{/Source}}"""

CLOZE_FRONT = '<div class="a">{{cloze:Text}}</div>'
CLOZE_BACK = """<div class="a">{{cloze:Text}}</div>

{{#Source}}<div class="src">{{Source}}</div>{{/Source}}"""

basic_model = genanki.Model(
    MODEL_ID_BASIC,
    "Book Content (Basic)",
    fields=[
        {"name": "CardID"},   # first field = duplicate key, PLAIN TEXT ONLY
        {"name": "Front"},
        {"name": "Back"},
        {"name": "Source"},
        {"name": "Chapter"},
    ],
    templates=[{"name": "Recall", "qfmt": BASIC_FRONT, "afmt": BASIC_BACK}],
    css=CSS,
)

cloze_model = genanki.Model(
    MODEL_ID_CLOZE,
    "Book Content (Cloze)",
    model_type=genanki.Model.CLOZE,
    fields=[
        {"name": "CardID"},
        {"name": "Text"},
        {"name": "Source"},
        {"name": "Chapter"},
    ],
    templates=[{"name": "Cloze", "qfmt": CLOZE_FRONT, "afmt": CLOZE_BACK}],
    css=CSS,
)


class StableNote(genanki.Note):
    """GUID depends ONLY on book slug + card_id. Never change this."""

    @property
    def guid(self):
        return genanki.guid_for(BOOK_SLUG, self.fields[0].strip().lower())


def deck_id_for(name):
    return 1_900_000_000 + zlib.crc32(name.encode("utf-8")) % 100_000_000


def html(s):
    """Content may carry light markup; only fix bare ampersands."""
    return re.sub(r"&(?!#?\w+;)", "&amp;", (s or "").strip())


rows = list(csv.DictReader(open(SRC, newline="", encoding="utf-8")))

problems = []
seen = {}
decks = {}
by_chapter = {}
by_type = {}

for i, r in enumerate(rows, start=2):
    cid = (r.get("card_id") or "").strip()
    ch = (r.get("chapter") or "").strip()
    typ = (r.get("type") or "").strip().lower()

    if not cid:
        problems.append(f"line {i}: missing card_id")
        continue
    if cid in seen:
        problems.append(f"line {i}: DUPLICATE card_id {cid} (first at line {seen[cid]})")
        continue
    seen[cid] = i
    if not re.fullmatch(rf"{BOOK_SLUG}-ch\d\d-\d\d\d", cid):
        problems.append(f"line {i}: card_id {cid} does not match {BOOK_SLUG}-chNN-NNN")
    if typ not in {"qa", "concept", "contrast", "cloze"}:
        problems.append(f"line {i}: unknown type '{typ}'")
    if not (r.get("source") or "").strip():
        problems.append(f"line {i}: {cid} has empty source")

    deck_name = f"{BOOK_NAME}::Ch{ch} {CHAPTER_TITLES.get(ch, '')}".rstrip()
    if deck_name not in decks:
        decks[deck_name] = genanki.Deck(deck_id_for(deck_name), deck_name)

    tags = [f"book::{BOOK_SLUG}", f"ch::{ch}", f"type::{typ}"]
    for t in (r.get("extra_tags") or "").split():
        tags.append(re.sub(r"[^A-Za-z0-9:_-]+", "-", t.strip()))

    if typ == "cloze":
        text = html(r.get("front"))
        if "{{c1::" not in text:
            problems.append(f"line {i}: {cid} is cloze but has no {{{{c1::}}}}")
        note = StableNote(
            model=cloze_model,
            fields=[cid, text, html(r.get("source")), ch],
            tags=tags,
        )
    else:
        note = StableNote(
            model=basic_model,
            fields=[cid, html(r.get("front")), html(r.get("back")),
                    html(r.get("source")), ch],
            tags=tags,
        )

    decks[deck_name].add_note(note)
    by_chapter[ch] = by_chapter.get(ch, 0) + 1
    by_type[typ] = by_type.get(typ, 0) + 1

genanki.Package(list(decks.values())).write_to_file(OUT)

total = sum(len(d.notes) for d in decks.values())
print(f"WROTE {OUT}")
print(f"csv rows: {len(rows)}   notes written: {total}")
for name, d in sorted(decks.items()):
    print(f"  deck {name}  (id {d.deck_id})  -> {len(d.notes)} notes")
print("by type: " + ", ".join(f"{k}={v}" for k, v in sorted(by_type.items())))
print("sample guids:")
for d in decks.values():
    for n in d.notes[:3]:
        print(f"  {n.fields[0]} -> {n.guid}")
    break
if problems:
    print(f"\nWARNING - {len(problems)} problem(s):")
    for p in problems:
        print("  " + p)
else:
    print("\nOK - no problems found.")
