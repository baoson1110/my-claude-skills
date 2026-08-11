#!/usr/bin/env node
/*
Visual audit for interactive-learning-artifact (Stage 4b).

    npm install jsdom      (once)
    node visual_audit.js artifact.html

Exit 0 = clean. Non-zero = layout must be fixed and audit re-run.
Never present the artifact with a failing or unrun visual audit.

Executes the artifact's scripts headlessly (so JS-generated SVG is seen),
then checks every inline <svg> for three defect classes:

  V1 text-text collision : two labels' estimated bounding boxes overlap
  V2 edge-label collision: a <line> segment crosses a label's box
  V3 overflow            : a label's box falls outside the svg viewBox

Approximations (documented, deliberate):
  - glyph width estimated as 0.60 x font-size per character (monospace-ish
    upper bound for typical UI faces); ascent 0.80 / descent 0.25 of font-size
  - elements with a `transform` attribute (own or inherited) are SKIPPED and
    counted, i.e. unverified -- prefer plain x/y attributes in generated SVG
  - <path> edges ARE checked: d attributes with M/L/H/V/C/Q/Z commands
    (absolute or relative) are sampled pointwise; arcs (A) and paths inside
    <defs>/<marker> are skipped and counted as unverified
  - small tolerances applied so tangent boxes and tick-label grazes don't
    false-positive

A clean run is necessary, not sufficient: still glance at the rendered page.
*/

"use strict";
const fs = require("fs");

let JSDOM;
try { ({ JSDOM } = require("jsdom")); }
catch {
  try { ({ JSDOM } = require(require("path").join(process.cwd(), "node_modules", "jsdom"))); }
  catch { console.error("jsdom not installed. Run: npm install jsdom (in the working directory)"); process.exit(2); }
}

const file = process.argv[2] || "artifact.html";
const html = fs.readFileSync(file, "utf8");
const dom = new JSDOM(html, { runScripts: "dangerously", pretendToBeVisual: true });

// Let the artifact's synchronous scripts + immediate timers finish.
setTimeout(() => { try { process.exit(run(dom)); } catch (e) { console.error("visual_audit crashed:", e.message); process.exit(2); } }, 800);

const CHAR_W = 0.60, ASC = 0.80, DESC = 0.25;
const PAD = 1.5;              // shrink boxes by this many units before testing
const MIN_OVERLAP_FRAC = 0.35; // vertical overlap must exceed this fraction of the shorter box

function num(el, attr) { const v = parseFloat(el.getAttribute(attr)); return Number.isFinite(v) ? v : NaN; }

function fontSize(el) {
  for (let e = el; e && e.getAttribute; e = e.parentElement) {
    const a = parseFloat(e.getAttribute("font-size"));
    if (Number.isFinite(a)) return a;
    const s = e.style && parseFloat(e.style.fontSize);
    if (Number.isFinite(s)) return s;
  }
  return 12;
}

function hasTransform(el, stopAt) {
  for (let e = el; e && e !== stopAt.parentElement && e.getAttribute; e = e.parentElement) {
    if (e.getAttribute("transform")) return true;
    if (e === stopAt) break;
  }
  return false;
}

function textBox(t) {
  const x = num(t, "x"), y = num(t, "y");
  if (!Number.isFinite(x) || !Number.isFinite(y)) return null;
  const txt = (t.textContent || "").trim();
  if (!txt) return null;
  const fs_ = fontSize(t);
  const w = txt.length * fs_ * CHAR_W, h = fs_ * (ASC + DESC);
  let x0 = x;
  const anchor = t.getAttribute("text-anchor") || "start";
  if (anchor === "middle") x0 = x - w / 2;
  else if (anchor === "end") x0 = x - w;
  return { x0, x1: x0 + w, y0: y - fs_ * ASC, y1: y + fs_ * DESC, txt: txt.slice(0, 48) };
}

function shrink(b, p) { return { ...b, x0: b.x0 + p, x1: b.x1 - p, y0: b.y0 + p, y1: b.y1 - p }; }

function boxesCollide(a, b) {
  const A = shrink(a, PAD), B = shrink(b, PAD);
  const ox = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0);
  const oy = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0);
  if (ox <= 0 || oy <= 0) return false;
  const minH = Math.min(A.y1 - A.y0, B.y1 - B.y0);
  return oy > minH * MIN_OVERLAP_FRAC && ox > 2;
}

function segCrossesBox(x1, y1, x2, y2, b) {
  const B = shrink(b, PAD);
  const inside = (x, y) => x >= B.x0 && x <= B.x1 && y >= B.y0 && y <= B.y1;
  if (inside(x1, y1) || inside(x2, y2)) return true;
  // Liang-Barsky clip test
  let t0 = 0, t1 = 1; const dx = x2 - x1, dy = y2 - y1;
  const clip = (p, q) => {
    if (p === 0) return q >= 0;
    const r = q / p;
    if (p < 0) { if (r > t1) return false; if (r > t0) t0 = r; }
    else { if (r < t0) return false; if (r < t1) t1 = r; }
    return true;
  };
  return clip(-dx, x1 - B.x0) && clip(dx, B.x1 - x1) && clip(-dy, y1 - B.y0) && clip(dy, B.y1 - y1);
}

// Sample a path's d attribute into points. Returns null if it contains a
// command this parser doesn't handle (then the path is counted as skipped).
function samplePath(d, per = 24) {
  const toks = d.match(/[MmLlHhVvCcQqZz]|-?\d*\.?\d+(?:e-?\d+)?/g);
  if (!toks) return null;
  const pts = []; let i = 0, cx = 0, cy = 0, sx = 0, sy = 0, cmd = null;
  const n = () => parseFloat(toks[i++]);
  const bez3 = (p0, p1, p2, p3) => { for (let k = 1; k <= per; k++) { const t = k / per, u = 1 - t;
    pts.push([u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0],
              u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1]]); } };
  const bez2 = (p0, p1, p2) => { for (let k = 1; k <= per; k++) { const t = k / per, u = 1 - t;
    pts.push([u*u*p0[0] + 2*u*t*p1[0] + t*t*p2[0], u*u*p0[1] + 2*u*t*p1[1] + t*t*p2[1]]); } };
  const line = (x, y) => { for (let k = 1; k <= per; k++) { const t = k / per;
    pts.push([cx + (x - cx) * t, cy + (y - cy) * t]); } };
  while (i < toks.length) {
    const t = toks[i];
    if (/[A-Za-z]/.test(t)) { cmd = t; i++; if (/[Zz]/.test(cmd)) { line(sx, sy); cx = sx; cy = sy; continue; } }
    if (cmd == null) return null;
    const rel = cmd === cmd.toLowerCase();
    switch (cmd.toUpperCase()) {
      case "M": { let x = n(), y = n(); if (rel) { x += cx; y += cy; } cx = sx = x; cy = sy = y; pts.push([x, y]); cmd = rel ? "l" : "L"; break; }
      case "L": { let x = n(), y = n(); if (rel) { x += cx; y += cy; } line(x, y); cx = x; cy = y; break; }
      case "H": { let x = n(); if (rel) x += cx; line(x, cy); cx = x; break; }
      case "V": { let y = n(); if (rel) y += cy; line(cx, y); cy = y; break; }
      case "C": { let x1 = n(), y1 = n(), x2 = n(), y2 = n(), x = n(), y = n();
        if (rel) { x1 += cx; y1 += cy; x2 += cx; y2 += cy; x += cx; y += cy; }
        bez3([cx, cy], [x1, y1], [x2, y2], [x, y]); cx = x; cy = y; break; }
      case "Q": { let x1 = n(), y1 = n(), x = n(), y = n();
        if (rel) { x1 += cx; y1 += cy; x += cx; y += cy; }
        bez2([cx, cy], [x1, y1], [x, y]); cx = x; cy = y; break; }
      default: return null; // A, S, T not handled -> caller counts as skipped
    }
    if (Number.isNaN(cx) || Number.isNaN(cy)) return null;
  }
  return pts;
}

function pointInBox(p, b) { const B = shrink(b, PAD); return p[0] >= B.x0 && p[0] <= B.x1 && p[1] >= B.y0 && p[1] <= B.y1; }

function run(dom) {
  const d = dom.window.document;
  const svgs = [...d.querySelectorAll("svg")];
  if (!svgs.length) { console.log("No inline SVGs found -- nothing to audit visually."); return 0; }

  let fails = 0, checked = 0, skipped = 0;

  svgs.forEach((svg, si) => {
    const id = svg.id ? `#${svg.id}` : `svg[${si}]`;
    const vbRaw = (svg.getAttribute("viewBox") || "").trim().split(/[\s,]+/).map(Number);
    const vb = vbRaw.length === 4 && vbRaw.every(Number.isFinite) ? vbRaw : null;

    const boxes = [];
    svg.querySelectorAll("text").forEach(t => {
      if (hasTransform(t, svg)) { skipped++; return; }
      const b = textBox(t);
      if (b) boxes.push(b);
    });
    checked += boxes.length;

    // V3 overflow
    if (vb) {
      const [vx, vy, vw, vh] = vb;
      boxes.forEach(b => {
        if (b.x0 < vx - 1 || b.x1 > vx + vw + 1 || b.y0 < vy - 1 || b.y1 > vy + vh + 1) {
          fails++; console.log(`FAIL V3 ${id} overflow: "${b.txt}"`);
        }
      });
    }

    // V1 text-text
    for (let i = 0; i < boxes.length; i++)
      for (let j = i + 1; j < boxes.length; j++)
        if (boxesCollide(boxes[i], boxes[j])) {
          fails++; console.log(`FAIL V1 ${id} label collision: "${boxes[i].txt}" <-> "${boxes[j].txt}"`);
        }

    // V2 edge-label: <line> segments
    svg.querySelectorAll("line").forEach(L => {
      if (hasTransform(L, svg)) { skipped++; return; }
      const x1 = num(L, "x1"), y1 = num(L, "y1"), x2 = num(L, "x2"), y2 = num(L, "y2");
      if (![x1, y1, x2, y2].every(Number.isFinite)) return;
      boxes.forEach(b => {
        if (segCrossesBox(x1, y1, x2, y2, b)) {
          fails++; console.log(`FAIL V2 ${id} edge crosses label: "${b.txt}"`);
        }
      });
    });

    // V2 edge-label: <path> geometry, sampled
    svg.querySelectorAll("path").forEach(P => {
      if (P.closest("defs, marker")) return;               // arrowheads etc.
      if (hasTransform(P, svg)) { skipped++; return; }
      const pts = samplePath(P.getAttribute("d") || "");
      if (!pts) { skipped++; return; }
      const hit = new Set();
      pts.forEach(p => boxes.forEach((b, bi) => { if (pointInBox(p, b)) hit.add(bi); }));
      hit.forEach(bi => {
        fails++; console.log(`FAIL V2 ${id} path crosses label: "${boxes[bi].txt}"`);
      });
    });
  });

  console.log(`\n${svgs.length} svg(s), ${checked} label(s) checked, ${skipped} transformed element(s) skipped (unverified).`);
  if (fails) { console.log(`VISUAL AUDIT: ${fails} failure(s)`); return 1; }
  console.log("VISUAL AUDIT CLEAN");
  return 0;
}
