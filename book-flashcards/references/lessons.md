# Lessons log — what went wrong before, so it does not go wrong again

Append one entry per session that discovers something new (date, deck, what
happened, the rule that follows). Keep entries short; move stable rules into
SKILL.md once they are confirmed twice.

## ITBB (Inside The Black Box) — first deck
- Origin of `build_content_apkg.py`, the shared note types (`Book Content (Basic/Cloze)`, model IDs 1_800_000_101/102) and the `guid_for(slug, card_id)` rule. Every later deck copied this file unchanged except the four per-book constants.

## 2026-08 · DMLS (Designing Machine Learning Systems)
- Batch of 13 chapters in one call produced 0.3–1.2 cards/page (single-chapter sessions: 2.0–4.6). Cause: silently rationing effort per chapter and writing bullet summaries. → one chapter per pass; density sanity check before build (`scripts/lint_cards.py --chapter NN --pages A-B`).
- Deck shipped with zero diagrams although the CSS primitives existed; Sơn asked why. → diagrams are the default, drawn while writing the chapter.
- First diagrams pass: 6 of 37 diagrams broken or overflowing while the build printed `OK` (`.cols` collapsing to a column on a 420 px card, bold on a single letter via `.flow .step b`, text overflowing boxes). → always render `preview_diagrams.py --png` and look, light and dark.
- `<sub>` inside SVG `<text>` broke the SVG. → entities/unicode only inside `<text>`.

## 2026-09 · DLRS (Deep Learning Recommender Systems)
- First build was made with placeholder note-type IDs and had to be thrown away (`_to_delete/`); importing it would have created a second note type. → never build until `MODEL_ID_*` in the copied script are the shared values.
- 33 free-hand SVG diagrams (not the CSS primitives) — judged the best so far; conventions extracted into `references/svg-examples.md`. Tooling that counted only `class="diag"` reported 0 diagrams → count `<svg` too.
- `dlrs-ch04-047`: `<i>` inside SVG `<text>` broke out of the SVG; text leaked into the answer. Build `OK`, lint catches it.
- Formulas: ~350 inline + ~90 display MathJax cards written with `\\(` in normal Python strings — worked, but error-prone. → raw strings `r"…"`.
- A qa card contains `\mathbf w_{\text{ESPN}}}` — harmless there, but the same LaTeX inside `{{c1::…}}` would close the cloze early. → lint checks for it; write `} }` inside cloze.
- `dlrs-ch05-090`: 120-char inline formula unreadable on phone. → inline ≤ ~110 chars, else `\[ \]` or split.
- The preview needs its own MathJax; CDNs are blocked in the Cowork container but the npm registry is not → `preview_diagrams.py` installs `mathjax@3` under `~/.cache/book-flashcards` on demand.
- Skill referenced folders of other books (`Inside The Black Box/v5/...`) for the build script and example cards; those folders are not connected in a new book's session. → everything needed now ships inside the skill (`assets/`, `references/`).

## 2026-09-05 · AFML (Advances in Financial Machine Learning), ch 1–3
- Workflow that worked with a connected folder but no Playwright on the Mac: generators + `cards.csv` built in the container (lint + `preview_diagrams.py --png` there), then `SendUserFile` → `device_commit_files` to the deck folder, then `python3 build_content_apkg.py` on Sơn's machine via `device_bash` (genanki installed there with `pip3 install genanki`). Do not paste the build script through a heredoc — 16 KB of base64 through the context for nothing; `SendUserFile` + commit is the cheap path.
- Review PNGs as **contact sheets**: crop the light half of each PNG, tile two per image at 75 % — 41 cards reviewed in ~20 images instead of 41. Dark mode spot-checked on 2–3 cards is enough once the palette is the standard one.
- **Display formulas wider than ~420 px overflow the card** (Anki does not wrap MathJax). Seen 8 times in ch 2: `\[A,\qquad B\]`, `\[\ldots,\qquad K_0=1\]`, chained `=` (`\sigma^2=\omega'V\omega=\ldots=\sum\ldots`). Rule: one formula per `\[ \]`; side conditions (`K_0=1`, `\forall t\in B`, `R'\mathbf 1_N=1`) go in prose; long `\max\{P[b_t=1]E_0[v_t\mid b_t=1],\dots\}` → define shorthands (`p`, `\bar v^+`) in prose first.
- `\\[2pt]` row spacing inside `\begin{cases}` contains a literal `\[` → lint reports unbalanced `\[ \]`. Use plain `\\`. `\begin{cases}` itself renders fine in Anki's MathJax.
- HTML tables: more than ~5 columns overflow a phone-width card even inside `<div class="diag">` (scrolls, but ugly). **Transpose** (rows = observations) — the tick-rule example went from 8 columns to 5. Wrap every table in `<div class="diag">` anyway so the worst case scrolls instead of clipping.
- Unlabeled-front diagram cards (`diagram` tag, A/B/C boxes): strip *every* text that hints the answer — flow labels between boxes and chapter footnotes leaked the station names in the first draft. Generate with a `labels=False` branch that omits them, not by renaming boxes only.
- SVG text placed on a curve or near a dashed marker: check the label's horizontal extent (≈ 5.5 px per char at 10 px) against the curve's y at both ends of the label, not just at its centre.
- `assets/svgkit.py` added: `svg_open / box / arrow / text` helpers with the palette constants; generators `from svgkit import *` (with `sys.path.insert(0, os.path.dirname(__file__))`). Copy it next to the generators.
- Density this session: 4.5 / 4.4 / 3.8 cards per page for a narrative / mechanism / mechanism chapter, 4–12 diagrams per chapter, 34 formula cards for ch 2. Exercises with a definite answer (numbers, a barrier configuration to decode) make good `use-case` cards.

## 2026-09-05 · AFML ch 4–6 (same session, second batch)
- **Read the formula from the book, not from my head.** Ch 4's `(1−K⁻¹)^I ≈ e^{−K/I}`: pdftotext scattered the exponent and I first wrote `e^{−I/K}` — the plotted curve then pointed the wrong way. A chart drawn from a formula is a free sanity check: if the picture contradicts the book's sentence ("≤ 1 − e⁻¹"), the formula is wrong, not the sentence. Re-derive before drawing.
- Legend labels placed at each curve's last y-value collide when curves converge (Fig 5.2 weights, Fig 6.2 accuracy). Stack the legend at fixed offsets in an empty corner instead; if there is no empty corner, widen the viewBox to 560 and put the legend in the right margin (time-decay Fig 4.3).
- Two-axis schematic (ADF stat + correlation vs d): the interesting values sit in a narrow band, so clip the secondary axis to that band (0 … −10, "−46.9 off scale") instead of a full-range axis that flattens the crossing.
- `f'…{" class=\"on\"" if v else ""}…'` is a SyntaxError before Python 3.12 (backslash inside f-string expression). Hoist the attribute string into a variable.
- `.tbl` cells with `style="text-align:left"` for a "meaning" column make 3-column decision tables (8 barrier configs, 8 sequential-bootstrap rows) readable at phone width; keep numeric columns centred.
- Exercises whose answers follow mechanically from the chapter's formulas (seq-bootstrap draw probabilities 4.6/4.7, `fracDiff_FFD(…, d)` then `−d`, why bootstrap samples with replacement) are good `use-case` cards — label the source as `Exercises N.M` plus the section that justifies the answer.
- Batch of three chapters in one call kept 3.1–3.9 cards/page and 6–7 diagrams per chapter because each chapter was still a full pass (read → write → lint → preview → commit → build) before the next was read.

## 2026-09-05 · ITBB ELI5 variant deck (ch 3–4)
- **Variant deck of an existing book** (plain-English / ELI5 rewrite, old deck kept for comparison): make a sibling folder `flashcards-eli5/` with its own `cards.csv`, and change *both* `BOOK_NAME` (`"Inside the Black Box (ELI5)"`) and `BOOK_SLUG` (`itbb-eli5`). A different slug gives different card_ids and a different GUID namespace, so both decks import into one Anki collection without touching each other; same `MODEL_ID_*` so no second note type. A slug with a hyphen (`itbb-eli5`) passes the `{slug}-chNN-NNN` regex fine.
- Sơn's actual preference for a "plain English / ELI5" deck (after seeing a first draft): **no kid analogies, no filler** — the back answers the front directly in 1–3 short sentences, industry terms kept in bold. The first draft (lemonade stands, rubber bands, playground stories) was rejected as "lan man, lòng vòng"; the rewrite cut median back length from ~330 to ~160 chars. Sơn then asked for this to be the **default** of the skill (goal = learn the book's insights, not an English reading test) → now the "Giọng viết" section of SKILL.md; analogies only if they are the book's own (fridge/fried chicken, forest/hurricane).
- Rewriting every back of a finished chapter: split the generator into head (diagrams) / body (cards) / foot (writer), rewrite only the body, re-concatenate. Card order and fronts unchanged => card_ids and GUIDs stable, Anki updates in place.
- genanki warns "invalid HTML tags: < 1 day</text>" when a bare `<` followed by a digit sits inside SVG text; the build still says OK, but escape it as `&lt;`.
- `diagram`-tagged "unlabeled picture" cards: put the SVG in the **front** (`front = question + svg(labels=False)`), not the back — first draft had it on the back, so the front was just a sentence.
- Ordered 3-step ideas (a ladder, a procedure) written as `<ol>` trip the lint atomicity check even though they are one argument; write them as one sentence with `&rarr;` between steps instead of fighting the lint.
- Recurring SVG fixes found only in the PNG review: legend text at the right edge of a 480-wide viewBox gets clipped (widen to 520 or anchor="end" from x≈478); a label placed *on* a curve is unreadable — check the curve's y at the label's x range; arrowheads with `marker-end` scale with `stroke-width`, so short "leaf" arrows need stroke ≤1.2; a `\[ \]` with a chained `= 14\% - 3\% = +11\%` overflowed the card — keep one `=` per display formula.
- `preview_diagrams.py` PNGs are ~840×2500; a contact sheet of the top 50 % at 70 % scale, two cards per image, is enough to judge diagrams (text below is checked by lint, not by eye).
- Review pass with the "Giọng viết" rules showed the **fronts** were the weak spot once backs were fixed: 76 of 213 fronts had lead-ins ("The book says…", "Two popular beliefs…", "Pairs trading sounds clean:"), storytelling setups, or reading-comprehension phrasing ("What is the author 'consistently amazed by'?"). Rule of thumb: a front is a direct question about the *insight* (mechanism, why, tradeoff), 5–15 words, optionally "(example / Exhibit N)" in brackets; never "what does the book say about…". Backs also drop "The book says" — state the claim.
- Quick scan that catches most voice problems: grep fronts+backs for `the book says|says the book|Imagine|Think of|Like a` and print fronts > 100 chars.
- Over-correction after that: cutting fronts for brevity removed the **context** ("What is the key takeaway of the chapter summary?", "Why is it ironic that quant investing owes so much to Fama?"). Sơn's rule: the learner has not read the book and has no context beyond the card, so the front must carry one sentence of situation/facts before the question. Cut editorial lead-ins, never the setup. Now in SKILL.md ("Mặt trước = bối cảnh cụ thể + câu hỏi thẳng"); 18 fronts fixed.
