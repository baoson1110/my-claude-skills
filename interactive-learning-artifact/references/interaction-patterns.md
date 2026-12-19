# Visuals and Interaction Reference

Consulted at Stage 2. Three parts: (1) how to decide what gets a picture and what gets interaction; (2) specs for the mandatory components; (3) design notes.

## 1. Deciding what to draw — one test, three prompts

For every inventory item and every outline idea, ask **one question**:

> *Would a reader understand this faster or more correctly from a picture than from a paragraph?*

If yes, draw it — regardless of what kind of content it is. Then ask a second, narrower question: *does manipulating something teach what a static picture cannot?* Only then make it interactive. Everything else is prose or a static table.

This replaces the old lookup table (structural type → tier). The table trained builds to draw only pipelines and taxonomies and to leave geometric intuition, contrasts, and worked arithmetic as text. Use judgment; the audit does not check *which* rendering you chose, only that the content is complete and the rendering is clean.

### Three families that usually pass the test (prompts, not a closed list)

1. **Structure and flow — what connects to what.** Pipelines, architectures, loops, timelines, side-by-side structural contrasts (Shared-bottom vs MoE vs MMoE), taxonomies with each member's definition attached, DAGs. Boxes and arrows; each arrow carries what passes along it.
2. **Geometric or quantitative intuition — why.** The L1 diamond meets the axis at a corner where the L2 circle cannot; a sigmoid saturating; a distribution shifting under a regime change; two curves crossing at the threshold the author names; vectors in an embedding space. Axes labeled, the author's discussed points marked. This family answers *why* and is the one most often skipped — look for it deliberately in every mechanism unit.
3. **Worked arithmetic with concrete numbers — how.** The source's own example replayed as a picture: a confusion matrix with real counts, three GBDT trees with the active leaf highlighted producing the one-hot vector, a single update step with the numbers on it. The picture lets the reader recompute.

Do not draw pure definitions, isolated numbers, or decoration. Floor: a mechanism unit with no diagram must be justified in the delivery summary.

**This test gets asked twice.** Here, against inventory items, before any prose exists — and again at Stage 4c, by a cold reader who has only the written paragraphs in front of it (`wants_a_picture`). The second answer is the one that counts, because by then you can see what the sentences actually had to carry. An ordering, a scale, or a set of named positions that reads as three sentences of prose is the case this catches most often.

### When interaction earns its cost

- **A relation X-varies-with-Y** the author discusses at several points → slider driving a live curve with those points marked.
- **A distribution or uncertainty** → re-runnable simulation showing the envelope and sample paths, never only the summary statistic.
- **A procedure that unfolds** (derivation, algorithm with decision gates, iterative method) → stepper with the decision rule shown at the moment of branching, **plus** a persistent synoptic overview (all steps drawn at once; the stepper highlights).
- **A counterintuitive magnitude** → predict-before-reveal (spec below).
- **A corrective heuristic** the author applies to a nominal number → tiny widget applying it to a user value, default = the author's example.
- **A theorem with hypotheses** → toggles that switch a hypothesis off and show what breaks (from the source in the book voice; a hypothesis the source does not state goes in a Đào sâu block).

Interaction is the most expensive component; spend it on deep items first. As scope grows, downgrade interactive → static → prose for mention items, never for deep ones.

### Contrasts and disambiguations (inventory F)

Taught in prose, then a contrast table (dimension | A | B, ≥ 3 dimensions where the source gives that much). If the confusion is the counterintuitive core of the unit, it is the unit's predict. A side-by-side diagram when the difference is structural or geometric.

### What is never a picture and never a card

Stories, biographies, worked scenes, historical episodes: narrated in the body (see SKILL.md → Writing), numbers verbatim. A timeline diagram may *accompany* a story that spans many dated events; it does not replace the narration.

### Fidelity in diagrams

- **Book-voice figures** show the book's content. Mechanisms, shapes and stylized series that make a book idea visible are encouraged (a dispersion widget with twelve simulated stocks, a penalty curve); they must not carry numbers that look like source data, and their seed/assumptions are listed in Notes, not in the caption.
- **Supplement figures** (inside a `.supp` block, or readouts tinted `.rd-supp`) may simulate whatever the supplement claims — and what they show must have been checked by running them (a "streaky returns" toggle that keeps the mean win rate shows the same median slope with a wider fan; it does not show lower growth).
- Schematics adapted from a book figure: say so in Notes ("adapted from Figure X.Y").

## 2. Mandatory component specs

### Concept dependency map
- SVG, every node an `<a href="#anchor">` to the **anchored paragraph where the idea is taught** (or the component that carries it: a lab, a table, a taxonomy diagram).
- **Coordinate stamps.** Every unit node on the overview map — and every unit's section header in the body — shows the source's own coordinates: section number + full heading **verbatim**, from the Stage-1 outline capture. Never display line ranges here.
- Edges = "output feeds into"; a **breaking-condition branch** is a visually distinct edge (color + dash) with a label naming the failed condition.
- **Edge labels — only where the relation deviates.** The map's default edge meaning is stated once, in the caption. A 1–3-word verb label goes on an edge only when its relation *differs* from the stated default or would otherwise be misread. Breaking-condition edges keep their condition labels. Edge labels must pass the Stage-4b collision audit; if the labels a map genuinely needs cannot fit collision-free, the map is too dense — split it.
- Derived quantities sit one level deeper than their inputs — position encodes derivation.
- **Scalability rule: above ~25 nodes, a single map stops being a reading aid.** Build instead: (a) a units-level overview map, and (b) one sub-map per unit, each linked from the overview. Every A-item appears in exactly one sub-map; cross-unit edges are drawn as labeled stubs on both sides.
- Labels must be collision-free and inside the viewBox — enforced mechanically by Stage 4b.
- **No storyline under maps (v5).** A numbered walkthrough re-tells the diagram and the body; the caption (≤ 2 sentences) says how to read the map, the units do the teaching.

### Narrative units — the reading layer

Each argument unit is a short essay in the narrative register (see SKILL.md → Writing). Structural rules the essay must satisfy:

- **Anchor coverage.** Every inventory item assigned to the unit is taught in an anchored paragraph or span (`id` on the element). The anchor's paragraph opens topic-sentence-first with the item's term in bold, so map clicks and coverage links land on an entry point, not mid-thought.
- **Concept-vs-fact rendering.** Concepts (Stage-1 tag) are introduced with bold-at-first-use, a plain-word gloss, and their mechanism/caveat woven into the surrounding argument. Facts — people, anecdotes, events, worked cases — are narrated in place. Neither is ever rendered as a schema of labeled fields.
- **Caveats ride the argument.** A breaking condition, trade-off, or limitation appears where the narrative reaches it — as prose, or as an attention-role callout (alert/warning) when it must not be skimmed past. A load-bearing concept whose breaking condition the source never states gets it in a Đào sâu block, if the item is deep.
- **Components in the flow.** Labs, tables, diagrams, predict widgets, and contradiction callouts are placed at the point in the argument where they are needed, introduced by the prose before them. A component the narrative never mentions is orphaned — either introduce it or cut it.

### Text-form devices — structure inside the reading layer

The narrative register is prose, but not *only* paragraphs. These are the forms the body may take, decided per idea by the Form test in SKILL.md → Voice, styled by `assets/structure.css` (inline it). Class names are fixed: `extract_units.py` and `check_form` look for them.

| device | when | markup |
|---|---|---|
| **Topic sentence + list** | ⊃ with 3+ parallel members; steps of a procedure (`ol`) | `<div class="idea" id="uN-k"><p>Topic sentence.</p><ul class="pts"><li><b>Name</b> — one complete sentence.</li>…</ul></div>` — the `id` moves to the wrapper; the `<p>` inside has none |
| **Contrast table** | ↔ on 2+ criteria, no diagram of the same contrast beside it | `<div class="idea" id="uN-k"><p>Topic sentence.</p><div class="scrollx"><table class="contrast"><thead><tr><th></th><th>A</th><th>B</th></tr></thead><tbody><tr><th>criterion</th><td>…</td><td>…</td></tr></tbody></table></div></div>` — cells are short phrases lifted from the prose |
| **Breaking-condition callout** | `!` on a core idea; a caveat the reader must not skim past | after the paragraph: `<div class="callout warn"><span class="lab">Breaks when</span><p>The sentence, moved out of the paragraph.</p></div>` — labels: *Breaks when*, *Caveat*, *Watch out* |
| **Pull quote** | the author's coinage; the one sentence the unit turns on | after the paragraph: `<blockquote class="pull">Sentence, verbatim, removed from the paragraph.</blockquote>` — never the paragraph's own topic sentence |
| **Predict** | first block of a unit with a counterintuitive core | `<div class="predict" id="pN">` — spec below |
| **Back-reference** | closes the predict, in the body after the answer | `<p class="back">Quay lại câu hỏi đầu bài: …</p>` — one or two sentences |
| **Supplement block** | deep dive or apply lens, beyond the book | `<div class="supp deep" id="sN-a">` / `<div class="supp apply" …>` with `.hd > .tag + .kind`, `p.why`, optional `p.ref` |
| **Unit summary** (v6) | last block of every unit, visible | `<aside class="usum" id="sumN"><h4>Tóm lại</h4><ul><li>…</li></ul></aside>` — 2–4 self-contained bullets answering the unit's question |
| **Key concepts** (v6) | one per part, visible, after the part's last unit | `<aside class="keys" id="keysN"><h3>Key concepts · Phần N</h3><dl><dt>term</dt><dd>1–2 sentences</dd>…</dl></aside>` — copied into `#keys-all` by `scripts/collect_keys.py` |
| **Tooltip term** | first use of a technical term in a unit | `<span class="term" tabindex="0" data-tip="…">term</span>` |
| **Run-in head** | a run of 3+ sibling paragraphs each treating one member of a set | `<p id="uN-k"><b class="ri">Linear models.</b> Topic sentence…</p>` |

Colors follow the palette: run-in heads and predict blue, callout red, Đào sâu purple, Áp dụng amber. Purple and amber always mean "beyond the book".

What these are *not*: a list is not a place to park fragments (every `<li>` is a sentence); a table is not a substitute for a paragraph that explains *why*; a callout is not emphasis (one per idea, moved out of the paragraph, never duplicated in it); a supplement block is not where a book idea gets its first explanation.

### Opening map and recap map (v5.2)

- **Opening map** (`#overview`): the standard is v4.3's overview (`assets/examples/overview_structure.png`): a wide canvas (viewBox ~1240 × 700–800, `min-width:900px` inside a scrolling `.mapwrap`), one column per part titled by its question, every taxonomy member by member, the flow between parts, and labelled cross-part threads (recurring idea, tension). It shows **questions and members, never answers**: no "↑SD → ↓risk", no verdicts.
- **Recap map** (`#recap`, after the last unit): the same layout and coordinates, with the answers written in — directions, verdicts, the chosen option, the tension resolved or stated. A reader who studied the chapter should be able to read it as the chapter's conclusions. It is exempt from PREDICT_GUARDS.

### Terms — tooltips, not boxes

No key-terms box (v5). A technical term is explained in plain words at its first use in a unit: in the sentence itself when it is the thing being taught, otherwise as a tooltip (`span.term[data-tip]`, ≤ 25 words). A reader re-checking a term hovers it; nothing re-teaches it at the end of the unit.

### Steppers — the overview + step invariant
Every stepper over an iterating or moving structure ships with a **persistent synoptic diagram**: all iterations drawn at once in their true arrangement, with the stepper driving a *highlight* on that diagram. The step detail panel supplements the overview; it never replaces it. Interaction may zoom; it must never delete the gestalt.

### Predict (first block of the unit)

A question with 2–4 tappable options, asked **before** the body. It hooks the reader on the unit's counterintuitive core. Three conditions, all required:

1. **Everyday intuition** — answerable without the unit's jargon. "12 cổ phiếu hôm qua cùng giảm 2%, hôm nay mỗi con một hướng: ngày nào nguy hiểm hơn cho danh mục?", not "dispersion cao thì rủi ro thế nào?". The question carries its premises; it withholds only the outcome.
2. **A tempting wrong option** — at least one option a sensible reader picks for an identifiable reason (carrying a rule over from a neighbouring idea, anchoring on the wrong quantity, the misconception the author warns about).
3. **The answer lives in the book voice, below.** Direction and reason in unlabelled body text; a supplement may add the exact number. A click only marks the option and writes a neutral line ("Đã ghi nhận. Đọc tiếp để kiểm tra."). The body answers it; a `p.back` line closes the loop. Nothing above the predict — overview, part map, unit heading, an earlier paragraph — may state the answer (`PREDICT_GUARDS`). If the answer is a supplement result (a number computed beyond the book), the feedback line points to the labelled block that holds it, as close to the predict as possible.

One predict per unit with a counterintuitive core; units without one have none (`NO_PREDICT` in the audit).

### No self-test (v5)

The end-of-lesson quiz is gone: it re-asked what the predicts and the body already did. Retrieval practice belongs to a separate flashcard deck if the user wants one.

### Flat coverage section
- `<details>` groups A–F (+ H), each item: tier badge (deep / explain / mention / skip) · name · anchor link(s) for core and supporting · source line ref · for skipped items the one-line reason instead of an anchor. Enumeration sub-items listed under their parent, each with its own anchor.
- Items with stand-ins or gaps point to their entry in Notes.
- This section is the anti-tab-blindness device: in an interactive artifact, hidden-and-missing look identical — the flat list is where a human can diff the artifact against the scope in one pass.

### Labels and provenance placement
- Book voice carries no labels. Anything beyond the book is in a `.supp` block (or a `.rd-supp` readout) whose label says so.
- Implementation choices (a functional form the book does not give, a simulated series, a seed) are listed in Notes.
- **Provenance placement:** section numbers and verbatim headings are reader-facing — on unit headers and map nodes. Source line refs live only in the data layer, Notes and coverage.

## 3. Design notes

- Data-first: content that carries numbers lives in one `SRC` object or in auditable prose; the audit greps rendered text, so pinned numbers, thresholds, and hedging phrases must appear verbatim somewhere in the artifact. A content fix should be a one-place edit.
- Simulations: implement exactly the source's described procedure (sample sizes, replacement, horizons, units); seed with the source's printed data. Where a figure's underlying data is not printed, do NOT invent a series — represent the figure by its printed facts (window, legend, annotations, coefficients) and flag the decision in an `[implementation choice]` block, or use the nearest printed dataset as a labeled stand-in.
- Performance: keep simulation loops in plain JS arrays; a few hundred thousand draws is fine. Store a capped number of paths (~400) for envelope rendering.
- No external network dependencies unless necessary; hand-rolled SVG charts are enough and keep the file self-contained.
- Layout for the visual audit: compute SVG element positions in JS and set them as plain `x`/`y`/`x1`… attributes (not CSS transforms) — the Stage-4b checker reads attributes, and transformed elements are skipped, i.e. unverified. The checker's glyph-width estimate runs narrow for wide faces: after a clean run, render a real screenshot and glance for clipping it cannot see.
