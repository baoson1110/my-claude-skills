/* svgkit.js — tiny SVG helpers + the artifact's semantic palette.
   Paste into the artifact's <script> (or copy the parts you use).
   Conventions the visual audit depends on: plain x/y attributes, no CSS
   transforms; text/axes in currentColor so both themes work; no HTML tags
   inside <text> (use font-weight / font-style attributes and Unicode).

   Palette — one meaning per color, identical in every diagram, callout, chart:
     GREY   neutral / context
     BLUE   the main object, the thing being taught, links, active state
     RED    breaking condition, failure regime, the part being asked about
     AMBER  caveat, side branch, [implementation choice]
     GREEN  output, conclusion, takeaway
     PURPLE aside, [not in source]
   At most three accents per diagram. A color appears only where it marks a
   distinction; if every box has it, none should.                              */

const PAL = { GREY: "#9e9e9e", BLUE: "#1e88e5", BLUE_L: "#42a5f5", RED: "#e53935",
              AMBER: "#ffb300", GREEN: "#43a047", PURPLE: "#8e24aa" };

/* CSS variables to declare once (light on :root, dark under [data-theme="dark"]
   and prefers-color-scheme). Fills use the same hue at low opacity in both. */
const PAL_CSS = `
:root{--c-grey:${PAL.GREY};--c-blue:${PAL.BLUE};--c-red:${PAL.RED};--c-amber:${PAL.AMBER};
      --c-green:${PAL.GREEN};--c-purple:${PAL.PURPLE};--ink:#0f172a;--bg:#ffffff;--line:#e2e8f0;}
[data-theme="dark"]{--ink:#e5e7eb;--bg:#0b0f17;--line:#243042;--c-blue:#64b5f6;--c-red:#ef5350;
      --c-amber:#ffca28;--c-green:#66bb6a;--c-purple:#ba68c8;}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--ink:#e5e7eb;--bg:#0b0f17;
      --line:#243042;--c-blue:#64b5f6;--c-red:#ef5350;--c-amber:#ffca28;--c-green:#66bb6a;--c-purple:#ba68c8;}}`;

const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

/* Open an svg. w/h are viewBox units; fs = base font size. Includes an arrow marker. */
function svgOpen(w, h, { fs = 12, id = "" } = {}) {
  return `<svg${id ? ` id="${id}"` : ""} viewBox="0 0 ${w} ${h}" width="100%" style="max-width:${w}px;font-family:inherit;font-size:${fs}px;color:var(--ink)" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="currentColor"/></marker></defs>`;
}
const svgClose = () => `</svg>`;

/* Rounded box with 1–3 centred text lines. color = border/label hue; plain by default. */
function box(x, y, w, h, lines, { color = null, dash = false, fill = false, bold = false, fs = null } = {}) {
  lines = Array.isArray(lines) ? lines : [lines];
  const stroke = color || "currentColor";
  const bg = fill && color ? `fill="${color}" fill-opacity="0.12"` : `fill="var(--bg)"`;
  let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" ${bg} stroke="${stroke}" stroke-width="1"${dash ? ' stroke-dasharray="5,3"' : ""}/>`;
  const lh = (fs || 12) * 1.3, y0 = y + h / 2 - (lines.length - 1) * lh / 2 + (fs || 12) * 0.35;
  lines.forEach((t, i) => {
    s += `<text x="${x + w / 2}" y="${(y0 + i * lh).toFixed(1)}" text-anchor="middle" fill="${i === 0 && color ? color : "currentColor"}"${bold && i === 0 ? ' font-weight="bold"' : ""}${fs ? ` font-size="${fs}"` : ""}>${esc(t)}</text>`;
  });
  return s;
}

/* Straight arrow. Keep stroke ≤ 1.2 on short arrows (marker scales with stroke). */
function arrow(x1, y1, x2, y2, { color = "currentColor", dash = false, sw = 1.2 } = {}) {
  return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${color}" stroke-width="${sw}"${dash ? ' stroke-dasharray="4,3"' : ""} marker-end="url(#ar)"/>`;
}

/* Text label. anchor: start|middle|end. Never put HTML inside t. */
function label(x, y, t, { anchor = "middle", bold = false, italic = false, fs = null, color = "currentColor" } = {}) {
  return `<text x="${x}" y="${y}" text-anchor="${anchor}" fill="${color}"${bold ? ' font-weight="bold"' : ""}${italic ? ' font-style="italic"' : ""}${fs ? ` font-size="${fs}"` : ""}>${esc(t)}</text>`;
}

/* Axes for a chart area {x, y, w, h}. Returns svg string + scale functions. */
function axes(area, xdom, ydom, { xlab = "", ylab = "", xticks = [], yticks = [] } = {}) {
  const sx = v => area.x + (v - xdom[0]) / (xdom[1] - xdom[0]) * area.w;
  const sy = v => area.y + area.h - (v - ydom[0]) / (ydom[1] - ydom[0]) * area.h;
  let s = `<line x1="${area.x}" y1="${area.y + area.h}" x2="${area.x + area.w}" y2="${area.y + area.h}" stroke="currentColor" stroke-width="1"/>`
        + `<line x1="${area.x}" y1="${area.y}" x2="${area.x}" y2="${area.y + area.h}" stroke="currentColor" stroke-width="1"/>`;
  xticks.forEach(v => s += label(sx(v), area.y + area.h + 14, v, { fs: 10 }));
  yticks.forEach(v => s += label(area.x - 6, sy(v) + 3, v, { anchor: "end", fs: 10 }));
  if (xlab) s += label(area.x + area.w / 2, area.y + area.h + 30, xlab, { fs: 11 });
  if (ylab) s += label(area.x, area.y - 8, ylab, { anchor: "start", fs: 11 });
  return { svg: s, sx, sy };
}

/* Polyline through [x,y] data points using scales from axes(). */
function curve(pts, sx, sy, { color = PAL.BLUE, sw = 1.6, dash = false } = {}) {
  const d = pts.map(([x, y], i) => `${i ? "L" : "M"}${sx(x).toFixed(1)},${sy(y).toFixed(1)}`).join(" ");
  return `<path d="${d}" fill="none" stroke="${color}" stroke-width="${sw}"${dash ? ' stroke-dasharray="4,3"' : ""}/>`;
}

/* Legend stacked in a fixed corner — never at each curve's last y (curves converge). */
function legend(x, y, items /* [{color, text}] */) {
  return items.map((it, i) => `<line x1="${x}" y1="${y + i * 16}" x2="${x + 18}" y2="${y + i * 16}" stroke="${it.color}" stroke-width="2"/>`
                              + label(x + 24, y + i * 16 + 4, it.text, { anchor: "start", fs: 11 })).join("");
}
