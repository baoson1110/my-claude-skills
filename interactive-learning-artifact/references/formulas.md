# Formulas — KaTeX in the artifact

Read at Stage 3 when the scope contains any notation. Same delimiters and same
habits as the user's Anki decks (`\( \)` inline, `\[ \]` display), so lessons
transfer both ways.

## Include (once, in `<head>`)

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{delimiters:[
    {left:'\\[',right:'\\]',display:true},
    {left:'\\(',right:'\\)',display:false}],
    throwOnError:false, ignoredTags:['script','style','textarea','pre','code','svg']});"></script>
```

- `throwOnError:false` renders bad LaTeX in red instead of aborting the page — a
  red formula in the screenshot pass means a syntax error.
- `svg` is in `ignoredTags`: MathJax/KaTeX never renders inside `<svg>`; a formula
  belongs *next to* the diagram, the diagram carries the intuition.
- **The CDN may be unreachable** — an offline file, a blocked egress, a proxy that
  refuses jsdelivr. When that happens the page shows raw `\( … \)`, backslashes and
  all, which is what a reader opening the file on a train actually sees. Do not
  accept that: every formula carries a plain-text fallback (below). The KaTeX
  files are ~350 KB and are inlined only if the user asks for a fully offline file.
- Do not use `$…$`: dollar signs occur in finance text.

## The offline fallback (required)

Wrap every formula in an element carrying `data-fallback`, holding the same
expression written so a person can read it in plain text:

```html
<div class="math" data-fallback="earnings yield = E ÷ P">\[ \text{earnings yield} = \frac{E}{P} \]</div>
<p>Here <span data-fallback="P">\(P\)</span> is the price of one share.</p>
```

```js
window.addEventListener('load', function () {
  setTimeout(function () {
    if (window.katex) return;                 // renderer arrived; leave it alone
    document.querySelectorAll('[data-fallback]').forEach(function (el) {
      el.textContent = el.getAttribute('data-fallback');
    });
  }, 1500);
});
```

Use `÷`, `×`, `−`, superscript digits and spelled-out subscripts (`y_long`) in the
fallback — it is read as text, so it must survive without any markup. A page with
KaTeX reachable is unaffected; a page without it degrades to something legible
instead of to source code.

## Writing rules

- **Transcribe from a `pdftotext -layout` read, in the author's notation.**
  Plain `pdftotext` scatters sub/superscripts; when a symbol's position is
  ambiguous, re-derive it from the author's sentence about the formula. If a
  chart drawn from the formula contradicts that sentence, the formula is wrong.
- Every formula the source states → its own `\[ … \]` block, followed by one
  plain-English sentence per symbol ("\(\sigma\) is the daily volatility;
  \(N\) the number of instruments…"), then one sentence on what the formula
  *says* in words. Symbols mentioned in prose are inline `\(k\)`, never
  `k` in plain text or ASCII `w_i`.
- **One formula per display block.** Chained equalities `A = B = C = …` are
  split or the intermediate steps go into a stepper. Side conditions
  (`K_0 = 1`, `\forall t \in B`, `R'\mathbf 1 = 1`) live in prose.
- Long expressions: define shorthands in prose first (`p`, `\bar v^+`), then
  write the compact form.
- Inline formulas ≤ ~110 characters; longer → display.
- Standard commands only: `\frac \sum \prod \sqrt \hat \bar \tilde \mathbf
  \mathbb \mathrm \text{} \lVert \rVert \cdot \mid \in \le \ge \lt`.
  `\begin{cases}` and `\begin{aligned}` render, but prefer separate blocks.
  Inside `cases`, row break is `\\` (never `\\[2pt]` — it breaks delimiter
  balance).
- `<` directly before a letter opens an HTML tag → `\lt`, `\le`. A bare `<`
  or `&` in ordinary text → `&lt;`, `&amp;`.
- In JS template strings, backslashes need escaping (`\\(`); keep formulas in
  the HTML body or in the `SRC` data layer as raw strings, not built by
  concatenation.

## Annotated formula (static visual)

When several symbols interact, draw the expression large as HTML/KaTeX with a
row of short callouts beneath, one per symbol, in the semantic palette (blue for
the quantity being taught, red for the term that fails, amber for a tunable
parameter). Not inside SVG.

## Formula + picture

Pair a formula with the picture that gives its intuition where the author's
argument depends on shape: the formula for precision, the curve of an
exponential decay, the objective's geometry. Picture first, formula next, the
plain-English reading of the formula last.

## Audit
- `visual_audit.js` V5 fails if the artifact contains `\(` or `\[` and no KaTeX
  script tag; and if `\(` / `\)` or `\[` / `\]` counts are unbalanced.
- `visual_audit.js` V6 fails if any display formula is not inside an element with
  a `data-fallback` attribute, or if the page has formulas and no code that reads
  `data-fallback`. Whether the fallback text is *good* is the screenshot pass's
  job — run it once with the network off, or just read the fallback strings.
- Every formula's symbols are inventory-B items when they carry values; the
  text audit checks those values as usual.
