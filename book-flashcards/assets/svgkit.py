# Shared tiny SVG helpers for AFML generators (imported by chNN_cards.py).
GREY, BLUE, BLUE_L, RED, AMBER, GREEN = "#9e9e9e", "#42a5f5", "#1e88e5", "#e53935", "#ffb300", "#43a047"

def svg_open(w, h, fs=12):
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" '
            f'style="max-width:{w}px;font-family:sans-serif;font-size:{fs}px">'
            '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">'
            '<path d="M0,0 L8,4 L0,8 z" fill="currentColor"/></marker></defs>')

def box(x, y, w, h, lines, color=GREY, op=0.3, fs=None, bold_first=False, dash=False):
    """Rounded rect with 1-3 centred text lines."""
    if isinstance(lines, str):
        lines = [lines]
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{color}" '
         f'fill-opacity="{op}" stroke="currentColor"' + (' stroke-dasharray="5,3"' if dash else '') + '/>')
    n = len(lines)
    lh = 15
    y0 = y + h / 2 - (n - 1) * lh / 2 + 4
    for i, t in enumerate(lines):
        extra = ' font-weight="bold"' if (bold_first and i == 0) else ''
        fsz = f' font-size="{fs}px"' if fs else ''
        s += f'<text x="{x + w / 2}" y="{y0 + i * lh:.0f}" text-anchor="middle" fill="currentColor"{extra}{fsz}>{t}</text>'
    return s

def arrow(x1, y1, x2, y2, color="currentColor", dash=False):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.5"'
            + (' stroke-dasharray="4,3"' if dash else '') + ' marker-end="url(#ar)"/>')

def text(x, y, t, anchor="middle", bold=False, italic=False, fs=None, color="currentColor"):
    a = f' font-weight="bold"' if bold else ''
    a += f' font-style="italic"' if italic else ''
    a += f' font-size="{fs}px"' if fs else ''
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}"{a}>{t}</text>'
