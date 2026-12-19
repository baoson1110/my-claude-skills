# Chapter N cards - <Chapter title> (book p.A-B, PDF p.A+offset - B+offset)
#
# Copy to flashcards/generators/chNN_cards.py, fill SLUG / CH, write cards, then run
# from the flashcards/ folder:  python3 generators/chNN_cards.py
# It appends to cards.csv and REFUSES to run if the chapter is already present.
# For extra cards on a finished chapter, copy this file to chNN_cards_extra.py and
# set START to (last existing number + 1) so card_ids keep increasing.
import csv, os, sys, datetime, math

SLUG, CH = "slug", 1
START = 1          # first card number; only change for *_extra.py scripts
CARDS = []

def _add(t, front, back, source, tags):
    assert source.strip(), "source required"
    CARDS.append((t, front, back, source, tags.strip()))
def qa(front, back, source, tags=""): _add("qa", front, back, source, tags)
def concept(term, definition, source, tags=""): _add("concept", f"<b>{term}</b>", definition, source, ("definition " + tags))
def contrast(front, back, source, tags=""): _add("contrast", front, back, source, ("easily-confused " + tags))
def cloze(text, source, tags=""): _add("cloze", text, "", source, tags)

# ---------------------------------------------------------------------------
# Writing rules (see SKILL.md):
#  * 1 card = 1 idea. Pure enumerations -> cloze. Bullets only for one argument.
#  * Front must stand alone (give the example/situation); back says WHY.
#  * Formulas: MathJax \( \) and \[ \]. Use raw strings r"..." so backslashes
#    survive: r"\(\hat y = \sigma(\mathbf w^\top \mathbf x)\)".
#    Inside cloze, never let "}}" appear except as the cloze closer: write "} }".
#  * Diagrams: inline SVG placed at the START of the back (see references/svg-examples.md).
#    viewBox 420-560 wide, width="100%", currentColor for text/lines,
#    palette #9e9e9e grey, #42a5f5/#1e88e5 blue, #e53935 red, #ffb300 amber, #43a047 green.
#    Never HTML tags or MathJax inside <text>; use entities/unicode.
# ---------------------------------------------------------------------------

def svg_open(w, h):
    """Standard responsive SVG opener used by every diagram."""
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" '
            f'style="max-width:{w}px;font-family:sans-serif;font-size:12px">')

# ============ N.1 <section> ============
# qa("...", r"...", "N.1 Section title, p.X-Y", "tags")

# ---------- write ----------
path = "cards.csv"
header = ["card_id", "chapter", "type", "front", "back", "source", "extra_tags", "date_added"]
rows = []
if os.path.exists(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
existing = [r for r in rows if int(r["chapter"]) == CH]
if existing and START == 1:
    sys.exit(f"Chapter {CH} already present in {path} ({len(existing)} cards); refusing to append. "
             f"Use an *_extra.py script with START={len(existing) + 1}.")
if existing and START <= max(int(r["card_id"].rsplit("-", 1)[1]) for r in existing):
    sys.exit(f"START={START} would reuse an existing card_id; set START > last number.")
today = datetime.date.today().isoformat()
new = not os.path.exists(path)
with open(path, "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new:
        w.writerow(header)
    for i, (t, front, back, source, tags) in enumerate(CARDS, START):
        w.writerow([f"{SLUG}-ch{CH:02d}-{i:03d}", f"{CH:02d}", t, front, back, source, tags, today])
print(f"appended {len(CARDS)} cards for chapter {CH} (ids {START:03d}-{START + len(CARDS) - 1:03d})")
