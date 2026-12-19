"""Small SVG drawing kit for chapter-summary figures.

A chapter's make_figures.py imports from here (build_html.py puts this folder on sys.path).
Every element carries two things:
  - light-theme colours as attributes, so the .svg file reads on its own in a Markdown viewer;
  - a role class (l1, f2, t, gr, ...), so the HTML page can re-theme it for dark mode.
Keep both when adding raw elements with Fig.add().

Role classes:  l1 l2 l3 = series lines      f1 f2 f3 = series fills     lc / fc = negative or loss (reserved)
               li / fi = ink line / fill    ln / fn = secondary ink      fw = wash (shaded region)
               gr = grid    ax = axis       t / t2 = primary / secondary text
"""
import math
from html import escape
from pathlib import Path

C = dict(bg="#ffffff", ink="#191919", ink2="#666666", grid="#e7e7e7", axis="#c2c2c2",
         s1="#257de0", s2="#f47230", s3="#00b894", neg="#ec4647", wash="#f1f3f6")
COLOR = {"l1": C["s1"], "l2": C["s2"], "l3": C["s3"], "lc": C["neg"], "li": C["ink"], "ln": C["ink2"],
         "f1": C["s1"], "f2": C["s2"], "f3": C["s3"], "fc": C["neg"], "fi": C["ink"], "fn": C["ink2"],
         "fw": C["wash"], "gr": C["grid"], "ax": C["axis"]}
FONT = "system-ui,-apple-system,Segoe UI,sans-serif"


class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.el, self.defs = w, h, label, [], []

    def add(self, s):
        self.el.append(s)

    def text(self, x, y, s, cls="t2", size=12, anchor="start", weight=None, fill=None, halo=False, rotate=None):
        """cls "t" is primary ink, "t2" secondary. halo=True outlines the text in the surface colour,
        for a label that has to sit on top of a line or a filled area. rotate=-90 turns the text about
        (x, y), for a y-axis title."""
        color = fill or (C["ink"] if cls == "t" else C["ink2"])
        cl = f' class="{cls}{" halo" if halo else ""}"' if cls or halo else ""
        wt = f' font-weight="{weight}"' if weight else ""
        hl = f' stroke="{C["bg"]}" stroke-width="4" paint-order="stroke"' if halo else ""
        hl += f' transform="rotate({rotate} {x:.1f} {y:.1f})"' if rotate else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}"{cl} fill="{color}" font-size="{size}" '
                 f'text-anchor="{anchor}"{wt}{hl}>{escape(s)}</text>')

    def line(self, x1, y1, x2, y2, cls="gr", width=1, extra="", dash=None):
        """dash="6 5" draws a dashed line."""
        extra += f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}" '
                 f'stroke="{COLOR[cls]}" stroke-width="{width}"{extra}/>')

    def poly(self, pts, cls, width=2, dash=None):
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<polyline points="{d}" class="{cls}" fill="none" stroke="{COLOR[cls]}" '
                 f'stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{ds}/>')

    def arrow(self, x1, y1, x2, y2, cls="li", width=1.3):
        """A straight line with an arrowhead at (x2, y2)."""
        if not any('id="ah"' in d for d in self.defs):
            self.arrow_def()
        self.line(x1, y1, x2, y2, cls, width, extra=' marker-end="url(#ah)"')

    def rect(self, x, y, w, h, cls, rx=0, title=None, opacity=None):
        op = f' fill-opacity="{opacity}"' if opacity is not None else ""
        t = f"<title>{escape(title)}</title>" if title else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{rx}" '
                 f'class="{cls}" fill="{COLOR[cls]}"{op}>{t}</rect>')

    def dot(self, x, y, cls, r=4.5, title=None):
        t = f"<title>{escape(title)}</title>" if title else ""
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="{cls} ring" fill="{COLOR[cls]}" '
                 f'stroke="{C["bg"]}" stroke-width="2">{t}</circle>')

    def arrow_def(self):
        self.defs.append('<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
                         f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="fi" fill="{C["ink"]}"/></marker>')

    def save(self, path):
        """Write the SVG to `path` (a full path, normally <chapter folder>/figures/fig-name.svg)."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
               f'height="{self.h}" role="img" aria-label="{escape(self.label)}" font-family="{FONT}">'
               f'<title>{escape(self.label)}</title>{defs}'
               f'<rect class="bg" width="{self.w}" height="{self.h}" fill="{C["bg"]}"/>'
               + "".join(self.el) + "</svg>\n")
        path.write_text(svg, encoding="utf-8")


class Panel:
    def __init__(self, fig, x, y, w, h, xd, yd):
        self.f, self.x, self.y, self.w, self.h, self.xd, self.yd = fig, x, y, w, h, xd, yd

    def sx(self, v):
        return self.x + (v - self.xd[0]) / (self.xd[1] - self.xd[0]) * self.w

    def sy(self, v):
        return self.y + self.h - (v - self.yd[0]) / (self.yd[1] - self.yd[0]) * self.h

    def grid_y(self, ticks, fmt=lambda t: f"{t:g}"):
        for t in ticks:
            y = self.sy(t)
            self.f.line(self.x, y, self.x + self.w, y, "ax" if abs(t) < 1e-12 else "gr")
            self.f.text(self.x - 8, y + 4, fmt(t), size=11, anchor="end")
        if not any(abs(t) < 1e-12 for t in ticks):
            self.f.line(self.x, self.y + self.h, self.x + self.w, self.y + self.h, "ax")

    def ticks_x(self, ticks, fmt=lambda t: f"{t:g}"):
        for t in ticks:
            self.f.text(self.sx(t), self.y + self.h + 16, fmt(t), size=11, anchor="middle")

    def series(self, xs, ys, cls, width=2, dash=None):
        self.f.poly([(self.sx(a), self.sy(b)) for a, b in zip(xs, ys) if b is not None], cls, width, dash)


def nice(lo, hi, n=5):
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min(s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw)
    a, b = math.floor(lo / step) * step, math.ceil(hi / step) * step
    ticks = [round(a + i * step, 10) for i in range(int(round((b - a) / step)) + 1)]
    return ticks, (ticks[0], ticks[-1])


def legend(fig, x, y, items):
    """items: (kind, cls, label) with kind "line", "dash", "dot" or "box"."""
    for kind, cls, label in items:
        if kind in ("line", "dash"):
            fig.line(x, y, x + 18, y, cls, width=2, extra=' stroke-linecap="round"',
                     dash="6 5" if kind == "dash" else None)
            dx = 24
        elif kind == "dot":
            fig.dot(x + 5, y, cls)
            dx = 14
        else:
            fig.rect(x, y - 5, 10, 10, cls, rx=2)
            dx = 16
        fig.text(x + dx, y + 4, label, size=12)
        x += dx + 6.6 * len(label) + 18
