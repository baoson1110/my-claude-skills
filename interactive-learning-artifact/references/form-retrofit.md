# Form retrofit — give an existing artifact the reading structure

Use this when an artifact was built before the Form rules (SKILL.md → Writing) or when a
review says a finished artifact "reads like a novel". It is a **formatting pass**: no prose is
rewritten, no fact is added, every number and id survives, and a script proves it.

## Procedure

1. `mkdir units plans` and write one file per unit: the section's HTML with every `<svg>…</svg>`
   replaced by `<svg>[SVG omitted — a diagram sits here]</svg>` and scripts removed.
2. **One subagent per unit**, in parallel, each given only the brief below and its unit file, told
   to write `plans/uN.json` and validate it parses. The brief is deliberately handed to a reader
   who has not seen the source or the other units — the judgment "would I scan this faster as a
   list?" is a reader's, not the writer's.
3. `python3 scripts/apply_form_plan.py artifact.html --plans plans/ --out artifact_structured.html`
   applies the plans, inlines `assets/structure.css` if absent, and prints the integrity report:
   numeric tokens lost / new (both must be empty), ids lost (must be empty), `<strong>` / ref /
   href counts, and the device tally. It also **de-duplicates**: a callout or pull quote whose
   sentence still sits in the paragraph above has that sentence removed from the paragraph; a pull
   quote of the paragraph's own topic sentence is dropped instead. Subagents do this inconsistently
   (in the reference run 10 of 13 callouts duplicated their paragraph), so the script does it.
4. Stage 4b (visual audit + screenshots, light and dark), then `check_form` in the audit, then the
   Stage 4c cold read if the artifact never had one. Deliver beside the original, not over it.

Reference run: ITBB ch 3, 13 units, 250 paragraphs → 13 ledes, 13 takeaways, 8 lists, 5 tables,
13 callouts, 12 pull quotes, 14 run-in heads in 3 runs; ~85 % of paragraphs untouched. The user
judged it clearly better than the paragraphs-only build.

---

## The brief handed to each per-unit subagent


You are editing ONE unit (a `<section class="unit">`) of an HTML study artifact built from a book chapter. Today the body of every unit is paragraphs only, so a reader experiences it like a novel: every fact is correct, but nothing can be scanned, parallel items are hidden inside long sentences, and warnings and conclusions look exactly like everything else.

Your job is a **formatting retrofit**: keep every idea, every sentence's meaning, every number and name — and change the *form* wherever a reader would take it in faster or more correctly than as a paragraph.

## What you may not change

- **No new facts.** Do not add a number, a name, an example, an analogy, or a claim that is not already in this unit's text. A lede or takeaway may *restate* what the unit says; it may not extend it.
- **Every number stays verbatim** (12 percent, 2008, 20 years, ≥1.5, "several months to a year"). Do not round, convert, or drop any. A check will compare the multiset of numeric tokens before and after.
- **Keep all inline markup exactly**: `<strong>`, `<em>`, `<a href>`, `<span class="ref">…</span>`, `<span class="nis">`, KaTeX `\( … \)` / `\[ … \]`, `<code>`. When you move a sentence into a bullet, its inline tags move with it.
- **Keep every `id`.** If you replace `<p id="u3-1">…</p>` with a topic sentence + list, wrap the result so the same id is on the outer element: `<div class="idea" id="u3-1"><p>topic sentence</p><ul class="pts">…</ul></div>`. Map nodes and the coverage section link to these ids.
- Do not touch `<figure>`, `<svg>`, `.widget`, `.terms`, `.callout.impl`, `.callout.contra`, `.unitnote`, `.coord`, `h2`, `.unit-q`. (SVGs are shown to you as `[SVG omitted]` — a diagram sits there; do not duplicate its content in a table.)
- Do not "improve" the prose of paragraphs you leave as paragraphs. This is a structure pass, not a rewrite.
- **Body stays coherent.** Bullets are full sentences, never fragments. A list never stands alone — the paragraph's topic sentence comes first, as a `<p>`, and the list supports it. No nested lists. If the idea after a list depends on it, the next paragraph's first half-sentence still connects ("Of those eight, …").

## The one test

For each paragraph ask: *would the reader scan this faster, or understand it more correctly, in a form other than running prose?* Only if clearly yes, change the form. Most paragraphs should stay paragraphs. Typical yes-cases:

- **Parallel items** — three or more things of the same kind (a taxonomy's members, the inputs a strategy reads, steps of a procedure, a set of trade-offs) currently strung together with commas and semicolons → topic sentence + `<ul class="pts">` (or `<ol class="pts">` when order matters). Each `<li>` is one complete sentence; the item's name may be bolded at the start of the `<li>` if it is a term (`<strong>` only if it was already `<strong>` in the text; otherwise use `<b>`).
- **A contrast** — two things compared on two or more criteria (trend vs. mean reversion; value vs. growth; theory-driven vs. data-driven) → keep the topic sentence as `<p>`, then a small table:
  `<div class="scrollx"><table class="contrast"><thead><tr><th></th><th>A</th><th>B</th></tr></thead><tbody><tr><th>criterion</th><td>…</td><td>…</td></tr></tbody></table></div>`. Cells are short phrases or one sentence, lifted from the paragraph's wording. Use a table only when a diagram of the same contrast is not already right next to it.
- **A breaking condition / failure regime / caveat the reader must not miss** — currently a sentence mid-paragraph → leave the paragraph, and pull the warning out *after* it as `<div class="callout warn"><span class="lab">Breaks when</span><p>…</p></div>` (red; label may be "Breaks when", "Caveat", "Watch out"). Use the sentence as written. Do this only for a caveat attached to a core idea; at most one or two per unit, otherwise they stop marking anything.
- **A claim the author phrased memorably, or a coinage, or the one sentence the whole unit turns on** → `<blockquote class="pull">sentence</blockquote>` placed after the paragraph it comes from. The sentence must already exist in the unit, quoted verbatim (you may keep it in the paragraph too or remove it from there — prefer removing to avoid saying it twice, unless the paragraph then loses its point). At most one or two per unit.
- **A sequence of paragraphs that each treat one member of a set** (e.g. one paragraph per strategy class, one per step) → give each of those paragraphs a run-in head: `<p id="…"><b class="ri">Two to four words.</b> First sentence…</p>`. Use run-in heads only for such runs (3+ sibling paragraphs), never on isolated paragraphs, and never as a substitute for a topic sentence — the sentence after the head must still state the point.

Two things every unit gets:

- **A lede**: one or two sentences, placed right after `<p class="unit-q">`, as `<p class="lede">…</p>`. It is the unit's answer to its question in plain words, so the reader knows where the unit lands before reading it. Restate only what the unit says; prefer no numbers.
- **A takeaway box** at the end of the body, just before the `.terms` box (or before the `.unitnote` if that comes first, or at the end of the section if neither exists): `<aside class="takeaway"><h4>What to keep</h4><ul>` with 2–4 `<li>`, each a full sentence a reader could carry away, composed from the unit's own claims; numbers only if verbatim from the body.

Do not decorate. If you find yourself turning most paragraphs into lists, stop — that is the flashcard failure this artifact was built to avoid. A good unit ends up roughly: most paragraphs untouched, 1–4 lists or tables where items were genuinely parallel, 0–2 callouts, 0–2 pull quotes, a lede, a takeaway.

## Output

Write **one JSON file** to the path given in your task, with this shape:

```json
{
  "unit": "u3",
  "lede": "<p class=\"lede\">…</p>",
  "replace": { "u3-1": "<div class=\"idea\" id=\"u3-1\"><p>…</p><ul class=\"pts\"><li>…</li></ul></div>" },
  "insert_after": { "u3-7": "<div class=\"callout warn\"><span class=\"lab\">Breaks when</span><p>…</p></div>" },
  "takeaway": "<aside class=\"takeaway\"><h4>What to keep</h4><ul><li>…</li></ul></aside>",
  "notes": ["u3-1 → list: eight named classes were one comma-run sentence", "…"]
}
```

`replace` keys are existing paragraph ids; the value fully replaces that `<p id=…>…</p>` element. `insert_after` values are inserted immediately after the element with that id (after any replacement). Both may be empty objects. Write the JSON with a script or heredoc — do not paste it into chat; your final message is a 3–6 line summary of what you changed and why.
