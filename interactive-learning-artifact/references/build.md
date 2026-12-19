# Build mechanics — read at Stage 3

Theme, palette, formulas, diagrams, data layer and provenance placement. These are the conventions the audit scripts, extractor and visual audit rely on, so follow them as written.

## Stage 3 — Build (data-first)

- Read the frontend-design skill before writing UI. Follow the user's visual direction if given; otherwise the house theme below.
- **House theme.** Light theme is the default and the one that must be right: page ground white or near-white (`#ffffff` / `#f4f6f9`), ink dark slate (`#0f172a`), thin borders (`#e2e8f0`), body 65–70 characters per line, a characterful heading face over a workhorse text face. Ship a dark theme too (`prefers-color-scheme: dark` guarded against an explicit light choice, and `[data-theme="dark"]`) on a near-black ground with accents brightened — spot-check it, but light is what gets reviewed closely.
- **Semantic palette — fixed, one meaning per color, used identically in every diagram, callout, and chart of the artifact** (CSS variables in `assets/svgkit.js`):
  - grey `#9e9e9e` — neutral / context
  - blue `#1e88e5` — the main object, the thing being taught, links and active states
  - red `#e53935` — breaking condition, failure regime, the part being asked about
  - green outline `#43a047` on white — Áp dụng block (beyond the book). Implementation choices go to Notes.
  - green `#43a047` — output, conclusion, a good outcome
  - slate `#475569` tinted panel — Đào sâu block and supplement readouts (beyond the book). Fonts: Fraunces / Source Serif 4 / Inter, loaded from Google Fonts by `scripts/assemble.py`.
  Text and axes use `currentColor` so SVG survives both themes. At most three accent colors per diagram.
- **One color rule**: a color or border device appears only where it marks a real distinction in the content. If every box in a diagram or every callout on a page carries the same device, it distinguishes nothing — make those plain. (Marks that encode data — bars, lines, dots — are exempt.) That is the whole rule; there is no ladder.
- **Text-form devices** (`assets/structure.css`, inline it): `div.idea > p + ul.pts / ol.pts`, `table.contrast`, `div.callout.warn`, `b.ri` run-in heads, plus the v5 lesson devices below. **No `p.lede`, no `aside.takeaway`, no key-terms box** — `check_form` fails on them.
- **Supplement colours.** Purple = Đào sâu (deep dive, beyond the book); amber = Áp dụng (apply lens, beyond the book); blue = predict. Purple and amber therefore always mean "not from the book" — do not use them for anything else in the artifact.
- **Formulas in KaTeX.** Include the KaTeX CDN stylesheet, script, and `auto-render` with delimiters `\( \)` inline and `\[ \]` display — same delimiters as the user's Anki decks. One formula per display block; side conditions in prose; define every symbol in plain words right after the block. **A declared renderer is not a rendered formula**: the CDN may be unreachable (an offline file, a blocked egress), so give every formula a `data-fallback` attribute holding plain readable text and swap it in when `window.katex` is still undefined after load. Details, pitfalls, and the include snippet: `references/formulas.md`. The file is otherwise self-contained (hand-rolled SVG, no chart libraries).
- **Diagrams with `assets/svgkit.js`** (`box / arrow / label / axes / curve`, palette constants, `currentColor` defaults, plain `x`/`y` attributes so the visual audit can read them). Free-hand SVG is fine when the helpers do not fit — same conventions. Never HTML tags inside SVG `<text>` (`<b>`, `<sub>`, `<i>`): use `font-weight` / `font-style` attributes and Unicode (`σ`, `²`, `→`). Legends in a fixed empty corner, never at each curve's last y (curves converge). Draw schematics from the book's idea and caption "schematic of Figure X.Y" when adapted; never trace the original.
- **Data layer.** Everything that carries a number lives in one `SRC` object at the top of the script or in prose the audit can grep, with source line refs in the data layer. Content fixes are one-place edits.
- **Provenance placement.** Section numbers and headings are reader-facing: stamp them on unit nodes and unit headers. Line refs are machine-facing: data layer, Notes and coverage — **nowhere in reading prose, captions or predicts**.
- Implementation choices (decisions the source does not specify, e.g. a penalty's functional form) are listed in Notes. Anything from general knowledge belongs in a supplement block, never as an inline `[not in source]` tag in the book voice.
- Body language: the source's language by default; honor the user's preference (this user: Vietnamese, English terms kept and explained at first use).


## v5 markup contract (the audit and the extractor rely on these names)

```html
<div class="hero"><p class="sec">Book · chapter</p><h1>Chapter question</h1><p class="sub">…</p><div class="legend">…voice legend…</div><p class="jump"><a href="#keys-all">Ôn nhanh: key takeaways cả chương ↓</a></p></div>
<section id="overview"><h2>…</h2><svg>…</svg><p class="cap">…</p></section>   <!-- questions + taxonomies, no answers -->

<section class="part" id="partN">                       <!-- part opener, closed before its units -->
  <h2>Part question</h2>
  <div class="widget" id="mapN"><svg>…</svg><p class="cap">≤2 sentences</p></div>
</section>

<section class="unit" id="uN">
  <h2><span class="sec">§x.y Verbatim heading</span><br>Unit question</h2>
  <div class="predict" id="pN">                          <!-- FIRST block after the h2 -->
    <div class="lbl">Đoán trước khi đọc</div><p>Question with its premises</p>
    <button data-v="a">…</button>…<div class="fb"></div>
  </div>
  <p id="uN-1">Book-voice paragraph …</p>
  <div class="widget" id="wN"><svg>…</svg><div class="ctrl">…</div><div class="read">…<div class="rd-supp">supplement readout · ngoài sách<b>…</b></div></div><p class="cap">…</p></div>
  <p class="back">Quay lại câu hỏi đầu bài: …</p>
  <div class="supp deep" id="sN-a">
    <div class="hd"><span class="tag">Đào sâu · ngoài sách</span><span class="kind">toán</span></div>
    <p class="why">Vì sao đào sâu: <decision or failure mode></p>
    …  <p class="ref">Nguồn: …</p>
  </div>
  <div class="supp apply" id="sN-b"> … same header with "Áp dụng khi build system · ngoài sách" … </div>

  <aside class="usum" id="sumN">                     <!-- v6: LAST block of every unit, after its supplements -->
    <h4>Tóm lại</h4>
    <ul><li>1–2 self-contained sentences that answer the unit's question.</li>…</ul>   <!-- 2–4 li; from a supplement: <span class="ns">ngoài sách</span> -->
  </aside>
</section>

<aside class="keys" id="keysN">                    <!-- v6: after the part's LAST unit, before the next part opener -->
  <h3>Key concepts · Phần N</h3>
  <dl><dt>volatility</dt><dd>1–2 complete sentences, ≤ 40 words, same meaning as the body's gloss, readable without the part</dd>…</dl>
</aside>

<section id="recap"><h2>Cả chương, sau khi đã học</h2><div class="mapwrap"><svg>…same layout as the overview, answers filled in…</svg></div><p class="cap">…</p></section>
<section id="keys-all">…generated by scripts/collect_keys.py: per part, its aside.keys, then each unit's question (linked) with a copy of its aside.usum — never hand-written…</section>
<section id="notes">…</section> <section id="coverage">…</section>
```

- **Code block** (kind `code`, one per source snippet): same `div.supp.deep` shell; text says which snippet it rewrites and what was fixed; the code sits in `<details class="deep"><summary>Xem code (Snippet N viết lại)</summary><pre class="code">…</pre></details>`, HTML-escaped from `verify/snippets/<file>.py`; `p.ref` names the test script. SUPP_VERIFY entry starts with `code:`.
- **Tooltip glossary**: `<span class="term" tabindex="0" data-tip="plain-word definition">volatility</span>` at first use of a term in a unit. CSS shows `data-tip` on hover and focus (works on tap).
- **Predict script**: clicking an option only marks it and writes a neutral line into `.fb` ("Đã ghi nhận. Đọc tiếp để kiểm tra."). The answer is in the body.
- **Readouts from supplement maths** inside a book-voice widget: `div.rd-supp`, tinted purple, label ending "· ngoài sách".
- **Captions**: `p.cap`, ≤ 2 sentences, how to read the figure. "Schematic", data provenance and seeds go in Notes.

## Stories, deep blocks, notes appendix



- **Chapter overview** — right after the hero: an SVG structure diagram of the parts (each titled by its question), the main taxonomies member by member, the flow between parts, and labelled cross-part threads (a recurring idea, a tension). No per-unit answer cards: answers live in the body and in each part's key-takeaways block.
- **Story evidence** — under the sentence that states the lesson: a timeline (SVG) or `<table class="contrast cases">` with one row per case (who · when · the number · what it shows). Numbers verbatim, as everywhere.
- **Deep block** — `<details class="deep"><summary>What is inside</summary>…</details>` for long narratives and extra examples only. Never a key insight, core definition, breaking condition or taxonomy member.
- **Notes on this artifact** — `<section id="notes">` at the end, before or after coverage: line references, implementation choices, source ambiguities and contradictions with locations. In the body, at most a small marker linking there.
