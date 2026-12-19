"""Draw this chapter's figures as standalone SVG files.

Copy this file into the chapter folder as make_figures.py and replace the two example figures.
build_html.py calls main(out_dir) before it builds the page, so the SVGs are always redrawn from
this code. Never edit an .svg by hand.

Synthetic series use a fixed seed, so every run gives the same picture.

figkit lives in the skill's scripts folder; build_html.py puts it on the import path. To redraw
the figures without building the page:
    PYTHONPATH=~/.claude/skills/chapter-summary/scripts python3 -B -c \
      "import make_figures, pathlib; make_figures.main(pathlib.Path('figures'))"
"""
import random

from figkit import Fig, Panel, legend, nice


def fig_book_numbers(out):
    """Bar chart from numbers the book states. Caption class: computed from the book's numbers."""
    rows = [("Strategy A", 43), ("Strategy B", 8), ("Strategy C", 15)]  # label, value as printed in the book
    f = Fig(640, 60 + 34 * len(rows), "Days short per strategy, as given in the book's example")
    top = max(v for _, v in rows)
    for i, (name, v) in enumerate(rows):
        y = 40 + 34 * i
        f.text(190, y + 15, name, size=12, anchor="end")
        w = 400 * v / top
        f.rect(200, y, w, 22, "f1", rx=4, title=f"{name}: {v}")
        f.text(200 + w + 8, y + 15, str(v), cls="t", size=12)  # direct label: the value is readable without a hover
    f.save(out / "fig-book-numbers.svg")


def fig_schematic(out):
    """Line chart on synthetic data. Caption class: schematic outside the book."""
    rng = random.Random(7)
    ys = [100.0]
    for _ in range(239):
        ys.append(ys[-1] * (1 + rng.gauss(0.0004, 0.01)))
    xs = list(range(len(ys)))
    f = Fig(720, 320, "Synthetic price series illustrating the idea")
    ticks, dom = nice(min(ys), max(ys), 5)
    p = Panel(f, 64, 60, 620, 210, (0, len(ys) - 1), dom)
    p.grid_y(ticks)
    p.series(xs, ys, "l1", 2)
    p.ticks_x(range(0, 241, 60))
    legend(f, 64, 28, [("line", "l1", "price")])
    f.text(374, 308, "trading days (synthetic prices)", size=11, anchor="middle")  # say "synthetic" on the axis too
    f.save(out / "fig-schematic.svg")


def main(out):
    for fn in (fig_book_numbers, fig_schematic):
        fn(out)
    print(f"figures: {len(list(out.glob('*.svg')))} SVG files in {out.name}/")
