# Visuals: figures, tables and formulas

The "when to add" rules and the LaTeX rule come from `Reading Lab/CLAUDE.md` ("Figures and
formulas in documents") as of 2026-12-09. Everything else here was learned from real runs.
Where a project `CLAUDE.md` in context says something different on the same point, follow the
project file. Rules that only this file has still apply.

Two things are fixed: the test for adding a visual, and saying where its content comes from.
The form is not fixed. Any picture that explains the idea is allowed, drawn any way that ends up
readable on the page.

## When to add a visual

- Add a figure where a picture explains an idea better than prose: a structure, a process, a
  relation between quantities, a worked example, a sequence in time, a set of people or positions
  and how they relate.
- Do not add a figure that only repeats the text or decorates the page. One figure per idea,
  placed next to the text it illustrates.
- Prefer the book's own data and examples. When the book gives none, a schematic is fine, and
  the caption says so.
- A figure follows the same rules as the text: same terms, the author's hedges kept, and
  anything not from the book marked "ngoài sách".

Never copy a figure out of the book. Redraw the idea. When the book's picture is itself the
content and cannot be redrawn as an idea (a photograph, an artwork, a historical map), describe
it in the text and give its number and page.

## Planning the visuals

Plan while reading the chapter, before writing the text. Planning after the text only finds the
places where numbers pile up, and misses the pictures that carry a whole section.

For each candidate, settle five things:

1. **The idea**, in one sentence, and the section it belongs to.
2. **Why a picture beats prose here.** If there is no answer, drop the candidate.
3. **The form** that shows it. Choose it from the idea, not from the list below.
4. **Where the content comes from**: the book's numbers, a figure the book prints, the book's
   text, or outside the book. This becomes the caption class.
5. **How it will be made**: one of the carriers in the next section.

There is no target number and no upper limit. Across eleven chapters the count ran from 0 to 18
figures. The test under "When to add a visual" decides each one, not a quota. For a long chapter,
consider an orientation figure near the top: one 64-page chapter opens with a roadmap of its
parts.

After the text is written, go through it once more, bullet by bullet. Add a visual where the
reader has to hold several numbers, a shape or a set of relations in their head. Drop a planned
one that the text made unnecessary. The plan is working material, not a file in the chapter
folder.

### Forms that have worked (examples, not a menu)

From three technical books:

| What the text describes | Form | Caption class |
|---|---|---|
| A worked example with the book's numbers (43 trading days, 8 of them short) | bar or line chart computed from exactly those numbers | computed from the book's numbers |
| A table the book prints | Markdown table, "Bảng N" | the book's table, content kept |
| A comparison the text makes across several items, with no table in the book | Markdown table, "Bảng N" | compiled from the text of Section N (the layout is yours; every cell is the book's) |
| A taxonomy or block diagram the book draws | small mermaid flowchart | redrawn after the book's figure |
| A relation between two quantities (P/E against E/P) | function plot with a few labelled points | schematic outside the book, or computed if the book gives the points |
| A mechanism shown in the book on real data you do not have | the same mechanism on synthetic data, fixed seed | schematic outside the book, synthetic data |
| A process the book describes only in words | small mermaid flowchart | drawn from the text of Section N |
| Overlap between sets (two forecasts, each partly right) | Venn diagram | redrawn after the book's figure, or schematic |
| A data structure the method works on (a ratings matrix with missing cells) | annotated grid with the rows, columns or cells in question outlined | the book's table redrawn, or illustrative values outside the book |
| Things connected through other things (users linked through shared items) | node-link graph with one path highlighted | redrawn after the book's figure |
| A geometric intuition (points near a latent vector, clusters) | scatter with the construction drawn on it | schematic outside the book |
| One step of an algorithm (which cells one update touches) | the structure with the touched parts marked | drawn from the text |
| A calculation the book does in a sentence | the calculation laid out step by step | computed from the book's numbers |
| How the chapter is organised | roadmap near the top | drawn for orientation, outside the book |

Forms that other kinds of books call for. Only "two views set side by side" has been used in a
real run (as a table, in one argument chapter), so treat them as starting points:

- **Narrative, history, biography**: a timeline, a map of places, a network of people and how
  they are tied, a before-and-after pair.
- **Argument**: an argument map (claim, reasons, objections, replies), a 2×2 of positions, two
  views set side by side.
- **How-to, programming**: a state diagram, a call or data flow, annotated code, the output of
  a run.
- **Fiction**: a character network, the plot as a line with its turns, a map of the setting.
- **Any**: an illustration of a scene or object, when seeing it is what the reader lacks. An
  interactive figure (a slider, a step-through), when the idea is how something changes.

If the idea needs a form that is on neither list, use it.

## Carriers: how a visual gets into the .md and the page

| Carrier | Written in the .md as | Use it for |
|---|---|---|
| Markdown table | a table, then an italic caption | anything that is rows and columns |
| Small mermaid diagram | a `mermaid` fence, a blank line, an italic caption | boxes and arrows: taxonomies, processes, block diagrams |
| SVG file | `![alt](figures/fig-name.svg)`, a blank line, an italic caption | anything drawn by code or written by hand as SVG |
| Raster image | `![alt](figures/fig-name.png)` (also jpg, jpeg, gif, webp), a blank line, an italic caption | a generated illustration, a screenshot of a run, a picture made in another tool |
| HTML figure | an `html figure` fence, a blank line, an italic caption | inline SVG, an HTML and CSS layout, an interactive widget with its own script |

````markdown
```html figure
<svg viewBox="0 0 320 90" role="img" aria-label="Three dates on a timeline">…</svg>
<p>Cost is <span class="math inline">c = a q^2</span>.</p>
```

*Hình 4. Ba mốc thời gian của chapter. Sơ đồ do tôi vẽ từ phần chữ của Section 2.*
````

What the build does with each (`scripts/build_html.py`):

- An image line must stand alone in its paragraph. An SVG is inlined into the page. A raster
  image is embedded in the page as data, so keep each file small: the page limit is 16 MiB.
- An `html figure` block goes into the page exactly as written, inside the figure's frame. It is
  the only place where HTML in the `.md` reaches the page. A `<span class="math inline">` or
  `<div class="math block">` inside it is rendered by KaTeX. A script inside it runs; keep it
  self-contained, give its elements unique ids, and load nothing from outside the page.
- The caption is the italic paragraph right after the visual. An image without one takes its
  alt text as the caption. An image or `html figure` with neither stops the build.

Limits to know before choosing a carrier:

- An `html figure` exists only in the built page. A Markdown viewer shows its source, and the
  website import does not know the fence, so it would appear there as a code block. Use it when
  the page is the target, and prefer an SVG file when the same picture can be a file.
- The website import copies image files from the figures folder, and has only been run with SVG.
  Raster images there are untested.
- The chapter's `make_figures.py` writes to `figures/`. Keep hand-made files in the same folder.

## Captions

- Number figures "Hình 1, 2, …" in order of appearance, tables "Bảng 1, …".
- The caption says what is shown, then where the content comes from. Use one of these classes
  and make it recognisable:
  1. computed from the book's numbers (say which numbers, and mark any arithmetic of yours);
  2. redrawn after a figure or table the book prints (give its number in the book's own word:
     Exhibit, Figure, Table, Listing; say what you kept and what you added);
  3. drawn or compiled from the text of Section N, when the book prints nothing for it;
  4. outside the book: a schematic, an illustration, synthetic or assumed data (say which).
- A generated illustration is always class 4. Say in the caption that it is an illustration and
  not a record of the thing shown.
- Text inside a figure is in English and uses the same terms as the summary. The caption is in
  the summary's language.
- Write a short description as the alt text (`![Days short for four crossovers](…)`), and the
  full caption as the italic paragraph.

```markdown
- **Ví dụ: bốn phiên bản crossover.** … Bốn kết quả này được vẽ ở Hình 10.

![Days short in 43 trading days for four moving-average crossovers](figures/fig-days-short.svg)

*Hình 10. Số ngày short trong 43 ngày giao dịch của tháng 4 và tháng 5/2008, với bốn phiên bản moving average crossover trên S&P 500. Số ngày short lấy từ sách. Số ngày long bằng 43 trừ số ngày short, với giả định strategy luôn có vị thế (phép tính ngoài sách).*
```

- Keep tables to four columns with short cells. A wider table is squeezed to one word per line
  at phone width; split it, merge two columns, or turn a column into bullets. The first column
  is squeezed hardest: keep row labels to a word or two, and move a qualifier that covers whole
  rows ("theo lời tác giả") into the caption.

## Light and dark

The page has a light and a dark theme, and every visual has to read in both. Three ways to get
there, in order of preference:

1. **Follow the page.** In an SVG or an `html figure`, use `currentColor` for ink and the page's
   variables with a fallback, for example `fill="var(--s1,#257de0)"`. The variables are
   `--c-ink`, `--c-ink2` (secondary text), `--c-grid`, `--c-axis`, `--c-surface`, `--wash`
   (shaded region), `--s1` blue, `--s2` orange, `--s3` green, `--neg` red and `--accent`.
2. **Use figkit**, whose role classes the page re-themes (next section).
3. **Be a light card.** Give the picture its own opaque light background and fixed colours. It
   stays light on the dark page. This is the only choice for a raster image, and it is fine for
   a complex drawing.

What fails is the mix: fixed dark ink with no background of its own disappears on the dark page.

## Drawing charts with figkit

figkit is a helper for charts: axes, series, legends. It is one way to make an SVG file, not the
required way. For a grid, a graph, a timeline or anything else that is not a chart, write the
SVG with your own code in `make_figures.py`, or by hand, following "Light and dark".

Copy `assets/make_figures_template.py` into the chapter folder as `make_figures.py`, one
function per figure, each saving to `out / "fig-name.svg"`. `build_html.py` runs it before every
build. Read `scripts/figkit.py` for the full API (about 150 lines); the pieces are:

- `Fig(w, h, aria_label)` then `.text() .line() .poly() .rect() .dot() .add(raw_svg) .save(path)`.
  `text(..., halo=True)` outlines a label so it stays readable on top of a line, and
  `text(..., rotate=-90)` turns it for a y-axis title. `line()` and `poly()` take `dash="6 5"`.
  `arrow(x1, y1, x2, y2)` draws a line with an arrowhead.
- `Panel(fig, x, y, w, h, x_domain, y_domain)` then `.sx() .sy() .grid_y(ticks) .ticks_x(ticks)
  .series(xs, ys, cls, dash=None)`.
- `nice(lo, hi, n)` returns round ticks and the domain. `legend(fig, x, y, [(kind, cls, label)])`
  with kind `"line"`, `"dash"`, `"dot"` or `"box"`.

If a figure needs something the kit lacks, add raw SVG with `Fig.add()`. Do not rewrite strings
already in `fig.el` by index: that broke silently in a test run when one element was added.
To redraw the figures without building the page, see the command in the template's docstring.

Every figkit element needs both a colour attribute and a role class (`l1`, `f2`, `t`, `gr`, …).
The attribute makes the `.svg` readable on its own in a Markdown viewer; the class lets the HTML
page re-theme it in dark mode. The helpers do both. When you add raw SVG with `Fig.add()`, do
both yourself, or the element stays light-coloured on the dark page.

Conventions for charts (they keep the charts in a document looking like one set):

- Series colours in fixed order: `l1`/`f1` blue, `l2`/`f2` orange, `l3`/`f3` green. `lc`/`fc`
  red is reserved for a negative value: a loss, a short, a decline, an error. A line that is
  context and not one of the compared series is ink (`li`).
- Two or more series get a legend. A single series does not: the title or caption names it.
- Label values directly on bars and at the few points the text talks about. The `.svg` is a
  static file, so there is no hover to fall back on.
- One y-axis per panel. Two measures of different scale get two panels.
- Text is ink (`t`, `t2`), never a series colour.
- Synthetic data: fixed seed, the word "synthetic" or "assumed" on the axis label as well as in
  the caption. If a random series has to show a particular event (one clean crossover), search
  seeds for one that does and fail loudly if none is found.

In a figure that is not a chart, colour is emphasis: pick one meaning for the accent (the path
in question, the cells an update touches), use it for nothing else in that figure, and say what
it means in the figure or the caption.

## Collisions seen so far

Look at every figure after drawing it. These all happened:

- An annotation placed next to the point it names sat on top of the price line. Move the label
  to an empty area of the plot and join it to the point with a thin leader line; add `halo=True`.
- A label centred in a circle of a Venn diagram crossed the neighbouring circle's outline. Work
  out where the free space is (near the top of the middle circle the gap is widest).
- A left-to-right mermaid chain of six steps was unreadable at phone width. Use `flowchart TD`
  for a chain of steps, and `flowchart LR` for a shallow tree with many leaves.
- Two panels side by side were unreadable at phone width. Stack panels vertically in one figure
  about 480–720 wide.
- A top-down mermaid figure three columns wide was unreadable at phone width; two columns fit.
  It got there by stacking two alternative outcomes and joining them with an edge labelled
  "or". The caption then has to say that this edge joins alternatives, not successive steps.
- A small mermaid figure wrapped its three-line nodes into six, because Mermaid's default wrap
  is about 200px. Set `wrappingWidth` on the block's first line, as `diagram-rules.md` shows
  for the chapter map ("Keeping the layout readable"). 360 worked for two figures in one run.
- "~0.3¢" rendered like "-0.3¢" in the page font. Write "about 0.3¢". Never use a tilde in front
  of a number, in a figure or in the chapter map.

## Formulas

- When the book has formulas or calculations, write them in LaTeX: `$...$` inline, `$$...$$`
  for display. A worked example reads better as `$0.7 \times 20\% = 14\%$` than as prose
  arithmetic.
- Do not add formulas to a chapter that has none in order to look rigorous. A general form the
  book does not print (for example $\alpha = R_p - \beta R_b$ next to the book's "12% against
  10%") goes in only when it helps the reader, is marked "ngoài sách" in the same bullet, and
  has every symbol defined.
- Numbers: Vietnamese prose uses a decimal comma and a dot for thousands ("4,25%", "5.000 USD").
  Inside LaTeX keep the decimal point, as the book prints it. If a chapter is full of prices
  where this would confuse (99.90 against 100.10), use the book's format throughout and say so
  in the scope notes. One convention per file.
- Do not use `$` as a currency sign in prose, tables or captions. Write "5.000 USD". The build
  script stops if a `$` is left unparsed, and a stray one swallows the text up to the next
  formula. A `$` inside a code block, inline code or a mermaid block is left alone, so a listing
  can keep its `$HOME`.
- Recompute each calculation before writing it down.
