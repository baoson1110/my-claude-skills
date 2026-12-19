# Lessons log — what went wrong before, so it does not go wrong again

Read this at the start of every build. Append one short entry per session that
discovers something genuinely new: date · source · what happened · the rule
that follows ("→"). Not lessons: chapter counts, audit pass counts, a defect
already listed here. When an entry has been confirmed twice, promote the rule
into SKILL.md and shorten the entry to one line.

## 2026-09 · ITBB ch 3 "Alpha Models" (Opus 5 build) — the wall-of-text build
- 392 body paragraphs, median 56 words, 83 over 80 words, 17 over 120 (max 195);
  115 sentences over 35 words. Every fact correct, unreadable. The 195-word
  paragraph narrated seven Axcom/Renaissance events in the author's order; the
  second-longest mixed a question, two opposing claims, an example and a
  conclusion. → Stage 2: read a whole section, write the outline as topic
  sentences, write one paragraph per line. `check_prose` WARNs on >90-word
  paragraphs and >35-word sentences.
- The old Voice section *caused* this: "no hard budgets", "connective tissue
  is content", "recaps and forward references are required". The model
  maximized exactly that. → Budgets are soft but real; transitions are
  half-sentences; recaps only where the thread would otherwise break.
- The build shipped zero static SVG diagrams for a chapter about trend vs.
  mean reversion, alpha decay curves, and lookback trade-offs; the only SVGs
  were the JS-drawn concept maps. Cause: the rendering table listed pipelines
  and taxonomies, not curves and geometry. → One test ("picture faster than
  paragraph?") and the geometric-intuition family named explicitly.
- Formulas appeared as prose/ASCII because the artifact loaded no math
  renderer (fully offline file). → KaTeX auto-render with `\( \)` / `\[ \]`
  by default; `references/formulas.md`.
- Loudness ladder (5 devices × 5 fill roles × self-checks) was more rule than
  the diagrams needed. → Fixed semantic palette + one rule (a device only where
  it marks a distinction).

## 2026-09-15 · rule change after review
- "Every inventory item appears in the artifact" fought the one-idea-per-paragraph voice
  and was itself a cause of the wall of text. Sơn's rule: peripheral items may be left
  out of the reading layer. → three tiers at Stage 2 (core / supporting / deferred);
  deferred items get one coverage-section line with a reason (`check_deferred`);
  E/F items and numbers of a core idea can never be deferred. Blocker is now
  "no *silent* omission", not "no omission".

## Carried over from the Anki book-flashcards decks (same PDFs, same failure surfaces)
- HTML tags inside SVG `<text>` (`<b>`, `<i>`, `<sub>`) are invalid; in Anki they
  broke out of the SVG and leaked text into the answer. → attributes
  (`font-weight`, `font-style`) and Unicode only; `visual_audit.js` V4 flags them.
- Legend labels placed at each curve's last y collide when curves converge. →
  stack the legend at fixed offsets in an empty corner; if none, widen the
  viewBox and use the right margin.
- A label placed *on* a curve is unreadable — check the curve's y across the
  label's whole x-extent (≈ 5.5 px per char at 10 px), not only at its centre.
- `marker-end` arrowheads scale with `stroke-width`; short arrows need stroke
  ≤ 1.2 or they become all head.
- Text at the right edge of the viewBox clips: keep 20 px margin or anchor="end".
- Two-axis charts where the interesting values sit in a narrow band: clip the
  secondary axis to that band and annotate "off scale" values, instead of a
  full-range axis that flattens the crossing.
- **Read the formula from the book, not from memory.** pdftotext scattered an
  exponent and `e^{−K/I}` became `e^{−I/K}`; the plotted curve then contradicted
  the author's sentence ("≤ 1 − e⁻¹"). A chart drawn from a formula is a free
  sanity check — if picture and sentence disagree, the transcription is wrong.
- Display formulas holding several equalities or side conditions overflow and
  are hard to read. → one formula per `\[ \]`; `K_0 = 1`, `∀t ∈ B` go in prose;
  long expressions get named shorthands defined in prose first.
- `\\[2pt]` row spacing inside `\begin{cases}` contains a literal `\[` and
  breaks delimiter balancing. → plain `\\`.
- `<` before a letter inside a formula opens an HTML tag. → `\lt`, `\le`.
- Tables wider than ~5–6 columns are unreadable on a narrow screen. → transpose
  (rows = observations) and wrap in a horizontally scrolling container.
- Unlabeled-picture quiz items: strip *every* text that hints the answer
  (flow labels, footnotes), by generating a `labels=false` variant, not by
  renaming boxes.
- Reviewing screenshots as **contact sheets** (several panels per image at
  ~70 %) is enough to judge layout; text correctness is the text audit's job.
- Plain-English rewrites that cut fronts/topic sentences "for brevity" removed
  the *context* the learner needs. The reader has not read the book. → cut
  editorial lead-ins ("The book says…", "Interestingly,") never the setup.
- Over-correction the other way: a first "ELI5" draft invented lemonade-stand
  and rubber-band analogies and was rejected as rambling. → no analogies unless
  the author's own; plain words, direct statement.

## 2026-09-15 · ITBB ch 3 review — the split that hollowed a paragraph
- A 111-word paragraph that was correct and readable held both the claim and the
  one concrete case that made it real. `check_prose` WARNed at >90 words; it was
  split at the nearest sentence boundary; the opener became three sentences of
  generality and the concrete case landed in the paragraph below. Every script
  reported clean, because `check_outline` only asks whether the idea line opens
  an anchored paragraph and `check_prose` only counts words. → Never split to
  move a number. Decide which idea the paragraph is about and keep it with its
  concrete case; move the rest out. The paragraph-length WARN band is gone —
  lengths are telemetry now, with a FAIL only at the outer bound.
- The same review found an ordered scale (no timing → a little timing skill →
  hard-won skill, i.e. beta → risk premia/smart beta → alpha) taught as three
  prose sentences with no figure. Stage 2's "would a picture beat a paragraph?"
  had been asked against inventory items before the prose existed and never
  re-asked against the written prose. → Stage 4c re-asks it against what was
  actually written.
- **The meta-lesson, and the one worth keeping: encode the question, not the
  symptom.** The first two fixes drafted for both defects were a keyword list
  (continuum / spectrum / "at one end… at the far end") and a hard rule ("a
  number or a named example must appear in the opening paragraph"). Both catch
  the instance just seen, miss every rephrasing, and have to be maintained
  forever. Sơn rejected both on maintenance grounds and he was right. If
  recognising the defect requires reading, it belongs in the cold read, not in a
  script. `BANNED_PHRASES` was deleted for the same reason — the cold read's
  `voice` question subsumes it and catches phrasings no list anticipated.
- First trial of the cold read, on two units of an artifact whose text and visual
  audits were both clean: it found a source-internal contradiction the Stage-1
  inventory had missed (inside the scope, one sentence sends portfolio
  construction techniques to "Chapter 7" and another covers the same material in
  "Chapter 6") and a terminology drift inherited from the source ("yield factor"
  and "value factor" for the same factor, four paragraphs apart, unbridged).
  → A reader with no source to defer to catches contradictions the inventory
  missed, precisely because it cannot look the right answer up.
- **A cold-read finding is an invitation to break Stage 0, and the invitation was
  accepted.** Handed the Chapter 6/7 clash, the reflex was to open the book's
  table of contents — outside the scope slice — to decide which number was the
  error, and that adjudication then got written into two skill files as the
  showcase example, where it would have taught the next session to do the same.
  → The finding is the disagreement between two in-scope sentences; that is
  entirely visible from inside the scope and is the whole of what gets recorded.
  Which side is right lives outside the scope and is not the artifact's to say.
  Run the same check on every contradiction already logged: f1 and f2 were
  resolved by nobody, which is why they were fine.
- The same trial over-fired at ~35 findings per unit before it was constrained:
  "portfolio" and "cheap" listed as undefined terms, every sentence pair listed
  as a contrast, provenance line refs listed as voice defects. → Calibrate the
  reader ("smart and numerate but new to this field"), cap it (8 findings per
  unit, ranked), and tell it which marks are deliberate apparatus. An uncapped
  cold read is worse than none: nobody reads a list that long, and a list nobody
  reads gets rubber-stamped.

## 2026-09-15 · the cold read needed a second reader
- Per-unit isolation makes the reader **worse informed than the real reader**, who
  goes top to bottom through the whole artifact. Unit 12's reader listed as
  undefined: "alpha model", "quant", "trend", "reversion", "E/P ratio",
  "conditioning variables" — every one of them defined in an earlier unit. → Pass
  A is told other units come before this one and must not flag a term merely
  because this unit does not define it; its term check narrows to "used and
  explained in this unit, but explained after the use". Cross-unit first-use
  order moves to pass B.
- Worse, the finding types that earn the most — contradictions and drift — are
  the ones most likely to **span units**. The two that pass A found were caught
  only because both halves happened to sit in the same unit. → Pass B: one reader
  over the whole body in order, told pass A already did the paragraph work, asked
  only for `first_use`, `sense_shift`, `contradictions`, `drift`, `arc`,
  `redundancy`. Ten findings, zero overlap with pass A, six invisible to a
  per-unit reader, at the cost of roughly two pass-A units for a whole chapter.
- The sharpest new finding type is **`sense_shift`: one name, two meanings** —
  "factor" as a synonym for *alpha model* in one unit and as an atomic component
  of one in two others. Nothing looks wrong locally, which is exactly why no
  per-unit reader and no script will ever raise it. It is the inverse of drift
  and more dangerous.
- **The extractor is part of the gate.** The first version pulled only `<p id>`,
  figure captions and the key-terms box, and silently dropped every widget. Pass B
  then reported, with high confidence, that a concept referenced in a key-terms
  box "appears nowhere in the artifact" — it appeared three times, in a widget the
  reader never saw. → `scripts/extract_units.py` carries every reader-facing
  surface and exits non-zero if it detects text it failed to capture. Treat any
  "X is never explained anywhere" finding as a question about the extract first.
- Do not answer "the reader lacks context" by giving the reader more context. Two
  passes asking two different questions beat one pass at an intermediate zoom: a
  3–5-unit read has enough context to silently repair local gaps and not enough
  breadth to see a clash seven units wide, and it invites the skimming that
  per-unit isolation exists to prevent.

## 2026-09-16 · ITBB ch 3 review — "reads like a novel"
- Every paragraph short, correct and topic-sentence-first, and Sơn still could not
  read it: 250 body paragraphs, 0 lists, 0 pull quotes, 0 callouts in the reading
  layer, 3 `<blockquote>` across four chapters. Parallel items ("They are commissions
  and fees; slippage, …; and market impact, …") were semicolon-runs the reader had to
  parse into a list in their head; a breaking condition looked exactly like the
  sentence before it; no unit said where it landed. Cause: the Voice section named
  two registers only (narrative paragraphs, reference boxes) and auto-failed
  "reference register in body", so the model produced paragraphs and nothing else.
  → **Form** rules in Voice: one test per idea ("would the reader take this in
  faster in another form?"), answered from the outline's own relation marks
  (⊃ 3+ members → list, ↔ → contrast table, ! → red callout, coinage → pull quote),
  plus a lede and a takeaway box per unit. `assets/structure.css`,
  `check_form`, the `form` question in cold-read pass A.
- Fixed by a per-unit subagent retrofit with a brief and JSON plans, applied by
  script (`references/form-retrofit.md`, `scripts/apply_form_plan.py`). Sơn judged
  the result clearly better. Numbers: 13 units → 13 ledes, 13 takeaways, 8 lists,
  5 tables, 13 callouts, 12 pull quotes, 14 run-in heads in 3 runs; ~85 % of
  paragraphs untouched. That ratio is the calibration — more structure than this
  is the flashcard failure coming back.
- Subagents duplicated: 10 of 13 callouts repeated verbatim the sentence still
  sitting in the paragraph directly above, and 2 pull quotes repeated the
  paragraph's own topic sentence. On screen this reads as a stutter. → the apply
  script de-duplicates (remove from paragraph; for a topic sentence, drop the
  quote instead); `check_form` fails on any survivor. Decidable, so it is code.
- One retrofit sentence differed from its paragraph only by an inline `<strong>`;
  the exact-match dedupe missed it and it was fixed by hand. The script now prints
  a NOTE for same-words-different-markup. Not worth fuzzy matching.
- The two green surfaces (takeaway box, key-terms box) sit adjacent at every unit
  end. Kept distinct by device — tinted panel vs. outlined box — per the one-color
  rule; watch for the pair reading as one long green block on short units.

## 2026-09-28 · ITBB — an enumeration split by "one paragraph, one idea"

- "'Trend' can be specified in at least three incompatible ways" held two ways; the
  third opened the next paragraph under its own topic sentence ("A third definition
  does not claim a trend exists at all"). The reader counts two where three were
  promised. Cause: the rules made each member a candidate idea line, and
  `check_outline` rewards every idea line opening a paragraph; the split was not
  for length, so the "splitting for the budget" auto-fail did not fire either.
  Rule interaction, not a missing rule about lists. → an enumeration is one idea:
  umbrella + all members in one `div.idea` (list, or a run of run-in heads);
  members are sub-lines in the outline; `check_enumerations` blocks it. Decidable
  from the inventory, so it is code.

## 2026-09-29 · A/B round 2 — shorter is not the goal; transcription is the defect

- v3 cut the body below the source's length and won on speed, but readers who read it all
  kept fewer key insights (73 % vs 85 %) and judges preferred the longer version's
  diagrams, tables and labs every time. The user's goals: nothing key omitted, a coherent
  structure, the chapter's big picture — and the visual components kept. What made the
  earlier builds long was prose that re-told the book sentence by sentence (about half
  the body sentences shadow a source sentence, in book order), stories inline, and audit
  apparatus in the reading path. → v4: draft the prose closed-book from the outline;
  pictures carry, prose guides; story lesson in the body, evidence as a timeline/case
  table; audit notes in an appendix; a chapter overview with a structure diagram;
  `check_transcription` as telemetry. The rules are guidelines, not templates — the user
  explicitly does not want fixed paragraph recipes.

- 2026-09-29 (ITBB ch 3, v4 finisher). The cold-read extractor silently dropped two
  reader-facing surfaces on a closed-book draft: unanchored body `<p>` (a unit's numbers
  sat in one) and every widget reveal (predict answers, self-test explanations), because
  the widget pattern stops at the first nested `</div>`; its own probe list checks neither.
  → Anchor every body paragraph with an id (or add a bare-`<p>` surface), flatten widget
  internals before matching, and put the overview and part openers (sub-map storylines)
  into ALL.txt. Also: `check_overview` looks for a literal `<svg`, so a diagram drawn by
  script into `div.cv` fails it; and L1 verbatim matching on a pdftotext slice breaks on
  running page headers (with form-feed/backspace bytes), soft hyphens and line breaks —
  match against a de-noised flat copy as a fallback rather than hunting fragments. A
  cheap decidable check worth keeping: every curly-quoted phrase in the reading layer
  must be a verbatim scope fragment (it caught a tense-shifted quote and rhetorical
  questions typeset as quotations).
- 2026-09-29 (ITBB ch 3, v4 vs B, whole chapter). Closed-book drafting halved paraphrase
  shadowing (56 % → 28 % of body sentences) but the writer replaced paraphrase with
  quotation: 244 curly-quoted phrases vs 18, because the planner's data.md handed it
  hundreds of verbatim fragments. Judges and readers called the result "quote chains" and
  said it re-tells the book as much as before. → the data layer carries facts (numbers,
  names, hedges, coinages), not the author's phrasing; transcription telemetry must count
  quotation too. Also: in-body markers like "see Notes, x1" still interrupt the flow —
  contradictions get one plain sentence, no codes; the coverage appendix is collapsed.
- 2026-09-29 (user feedback on v4 ch 3). Paragraphs stitched from the author's quoted phrases
  are hard to read — the user's words. Cause chain: the inventory rule "hedging verbatim" spread
  into the outline ("callout with the verbatim hedge …") and the writer's brief, so the
  closed-book writer had the author's sentences in hand. → quotable items are marked in the
  brief (coinages, wording that is the point); hedges are carried by strength; the prose says
  everything else in its own words; quotation share is telemetry in check_transcription.
- 2026-09-29 (ITBB ch 3, three v4/v4.1 builds). Figure quality varied more between two runs of the
  same skill than between skill versions: one planner specified "30-point scatter with both
  trendlines", a five-column overview with every taxonomy member and labelled cross-part threads;
  another wrote "small schematic", 83 "picture: none", and one 3-node sub-map per unit (median
  6 labels per figure vs 12). A closed-book writer can only draw what the brief describes.
  → figure specs must be drawable; overview guidance + `assets/examples/`; sub-maps per part;
  `figure_stats.py` telemetry; cold read asks what each figure shows that prose does not.

## 2026-10-09 — v5: from faithful translator to teacher (ITBB ch 4, v4.3 review)

- A reader found v4.3 ch 4 hard to read although every gate passed: one idea ("dispersion reads opposite to volatility") sat on ~10 surfaces (overview card, chapter lede, unit lede, body, predict, reveal, caption, takeaway, key terms), and cold-read fixes had bolted clauses onto sentences until they needed two readings. The surfaces were mandated by the spec (lede that answers, takeaway, key-terms box, overview answer cards) and the fixes by a cold read that only asks "what is missing". → One place to teach (body + widget), one place to recall (collapsed part summary). Fixes rewrite, never append.
- "Nothing may be lost" put every inventory item in the reading path. → Completeness lives in the reference layer (coverage, Notes, tooltips); the book voice is audited for being *not wrong*; depth is triaged (deep / explain / mention / skip) against the reader's use, with a critic arguing every deep item down.
- v4.3's §4.1.2 body stated the predict's answer above the predict. → `PREDICT_GUARDS` makes it decidable; the predict is the unit's first block.
- The reader wanted depth the book does not have (which method to choose, why, when it fails). → Supplement blocks labelled "ngoài sách", verified by kind (maths by code, named sources, labelled opinion). The pilot's own maths check caught a trap before shipping: a "streaky returns" toggle with the same mean win rate does not lower Kelly's median growth, it widens the fan.
- Hedge drift survived the writer twice in the pilot ("many" → "phần lớn", "many other" → "vài"). → `HEDGES` (inventory H) is a gate.

## 2026-10-09 — v5.1: what the first full-chapter v5 run (ITBB ch 4) taught

- Every writer's first draft talked about the source ("Sách gọi…", "Tác giả mời ta nhìn…", "Lấy lại ví dụ ở đầu chương") instead of stating the claim; the cold read caught it in all four parts. The v5 rewrite had dropped v4's "no 'the author notes…'" line. → "State the claim, not where it comes from" is back in Language and register, with the exceptions (author's opinion, coinage, disagreement).
- Writers read "the answer is in the body below" as "somewhere below, a supplement counts" (u1, u4, u7). → The predict's answer must be in the book voice; a supplement may add the number.
- Writers guarded predicts with 1–2-word fragments ("quá ít", "nhiễu", "1%"), which can neither catch a spoiler nor avoid false alarms. → PREDICT_GUARDS fragments need 3+ words, and the guard now covers everything above the predict, not only its own unit.
- The planner attached a block to every deep item (24 blocks for 11 units); the critic cut to 20, and the result still ran at supplement/book = 0.75. → A deep item may have no block; one home per idea; weight telemetry, warning above 1.0 (the user-approved pilot runs at ~0.8, so depth itself is not the problem).
- The orchestrator had to invent the writer report schema, assembler, shared helpers, heading and epigraph conventions. → `references/orchestration.md`, `scripts/assemble.py`, `assets/run-shell/`, and a Conventions section in SKILL.md.
- Rewrite-not-append worked: the fix round shrank the text by ~720 syllables (v4.3's fix round grew it).

## 2026-10-09 — v5.2: presentation regressions came from the exemplar, not the rules

- v5's look (system font, purple/amber panels) replaced the v4.3 house theme because the pilot exemplar was written with ad-hoc CSS and the shell was cut from it. build.md still described the house theme; writers copied the exemplar. → The exemplar and `assets/run-shell/shell.css` ARE the spec for look and feel; change them, not only the text.
- The opening map shrank from v4.3's 1240×765 / 128 labels to 760 wide / 66 labels, because "no answers in the overview" was satisfied by drawing less. → Two maps: a v4.3-density question map at the top, the same layout with answers as a recap map at the end.
- The reader wants field terms in English (risk, leverage, volatility, portfolio, position, theory-driven, empirical…). The first retrofit found 138 Vietnamese renderings in one part alone ("rủi ro" ×145 chapter-wide). → `TERMS` in the outline and the audit; telemetry excludes scripts. The cold read then caught drift between synonyms (constant risk / vol targeting, risk budget / ngân sách risk / phân bổ risk) — a binding name needs one English form across maps, body and supplements.

## 2026-10-10 — v5.2 fresh run (ITBB ch 4): what the gates let through

- `PREDICT_GUARDS` passed while two visible surfaces stated p7's answer: the u7 heading (copied from the outline's unit question, "Đúng nhận định mà vẫn lỗ…") and a map3 node label. Writers guarded only the phrasing of their own body text; the spoiler was phrased as a question. Pass B caught one, the orchestrator the other. → At Stage 2, check every unit question and every overview/part-map label against every predict's answer; guard fragments include the answer phrased as a question or a label.
- λ meant three things (penalty weights in s3-a, EWMA decay in s4-b, eigenvalues in s9-a) because three blocks were written by different writers; Pass B flagged it as a sense_shift. → The outline carries a chapter-wide symbol table (one symbol, one meaning) next to TERMS, and the writer brief binds it.
- The audit's weight telemetry printed 0,48 while a DOM count gave 0,73: its denominator includes overview/recap maps, part summaries and SVG labels, and its regex numerator misses ~650 supplement words. → Report supplement/book from a DOM count (`.supp` + `.rd-supp` vs unit/part prose without SVG, predicts, summaries, maps, notes); treat the audit's number as a lower bound.
- `extract_units.py` drops display math (`div.math`), so the supplement reader reported a formula as missing that was in the HTML. → Before fixing a "missing formula" or "colon with nothing after it" finding, check the HTML; add `div.math` (its `data-fallback`) to the extractor's SURFACES.

## 2026-10-10 — v5.2 run (ITBB ch 5 Transaction Cost Models): spoilers the guard cannot see, and the extractor again

- p6 ("double the size → cost?") was answered two units earlier by a walk-the-book widget whose readout (average fill price rising with size) is the answer; PREDICT_GUARDS greps text and never sees widget readouts or what a widget shows. Caught at Stage 2 by reading the plan, the predict was replaced. → At Stage 2, check every predict's answer against every earlier WIDGET's behaviour and readouts, not only against text and labels.
- p8 was spoiled by a forward pointer in the previous unit ("nó vẫn không hoàn hảo … câu hỏi của bài sau") that the writer added to bridge units; the guard list held other phrasings. Pass B caught it. → Writers do not add forward pointers that state the next unit's conclusion; a bridge names the question, not the answer.
- `extract_units.py` empties `span.math` (inline formulas with data-fallback) as well as `div.math`; three Pass A findings were "formula missing" for formulas that render. And run under a python without playwright it silently drops 65 texts (it warns, exits 1). → Run it with the ila-tools python; patch the KaTeX-cleanup step so `span.math` keeps its data-fallback (done locally in this run: `m.textContent = m.dataset.fallback` for SPAN).
- A cost-dial simulation (assumed cost = m × true cost) peaked at m ≈ 2,6, not 1, because a myopic threshold rule ignores the cost of unwinding. The supplement check then found the block's "high-m side falls steeply" held only for that rule (it flips under a band rule) and that its stated range was understated. → For a simulation that seems to contradict the book, the block must (a) say which decision rule produced the result, (b) reconcile it with the book in plain words, (c) report sensitivity over every parameter jointly, before the supplement check has to.

## 2026-10-10 — v5.2 ITBB ch 3 (28 units, 7 writers): what this run taught
- Writers' book voice described the book's Exhibits 3.3–3.5 ("hình cho thấy…", real dates) next to widgets built on simulated data; three Pass-A readers flagged it as the top defect. → Writer brief: describe what the BOOK says in prose ("với dữ liệu S&P 500 thật…") and say in one plain sentence that the widget is simulated; never present a book exhibit as if it were on the page.
- The planner's own supplement claims in the outline were wrong twice (years to reach t = 2 differ 125×, not √125; group demeaning does not remove sector exposure when betas differ). Verification-by-code caught both because writers ran the code before writing. → Outline supplement claims are hypotheses; the writer reports and follows what the code shows.
- `extract_units.py` reported 345 "missing" texts: a literal "<" in an SVG label ("E < 0") made the probe's `strip()` delete text up to the next ">". → Probe compares whitespace-normalised text without re-stripping tags (patched in the run copy; fix the script).
- A writer's `\beta` reached the HTML as a backspace control char (`\b`); visual audit and screenshots were clean, only the browser console showed the KaTeX error. → Stage 4b also loads the page headless and fails on console errors / `.katex-error` / control characters.
- Planner documents (critic answers, revised predicts) used forbidden TERMS ("tín hiệu", "rủi ro"); every writer had to rewrite them. → Planner text that writers may copy obeys TERMS too.

## 2026-10-10 — v5.2 ITBB ch 6 (19 units, 5 writers): the author's errors in the book voice
- Writers put the author's wrong statements in the book voice (1,998,000 pairs; "variance computed as the SD"; negative AR = trending; convex = "smooth" and "frown") and corrected them in a supplement; Pass A flagged it in four parts as "learn it, then unlearn it". → The book voice carries only what is in the book AND true (a disputed definition may be attributed: "tác giả định nghĩa…"); the wrong wording is quoted inside the supplement that corrects it; source tensions the reader does not need go to Notes; the body never talks about the book ("chú thích cuối chương lại ghi…", "sách không giải thích chỗ vênh").
- A source whose exhibit contradicts its own rule (Exhibit 6.1 is 1/σ², the text says 1/σ) produced a sense_shift: the planner drew one widget with the exhibit's rule and another writer used the stated rule. → At Stage 2 pick one meaning for every term whose source definition and source example disagree, and bind it in the outline next to TERMS.
- `extract_units.py`'s probe still re-stripped the joined text (the ch 3 fix was logged here but never made in the script) and reported 107 false "missing" texts. → Fix the shipped script, not only the run copy: `seen = re.sub(r"\s+", " ", seen)`; also capture `div.toggle`, `pre`, `blockquote.pull*`, and `span.math` fallbacks.
- The audit compared fragments against raw HTML, so any fragment crossing a tooltip `<span>` or containing "&" failed L1 (13 false FAILs). → Match against tag-stripped, entity-decoded, whitespace-collapsed text.
- A predict back-reference contradicted its own body: p4's back-reference claimed "not 10× Y" while the body's own mapping kept 10×. Pass A caught it. → Writers check that the back-reference follows from the body's mechanism, not from the predict's intended moral.

## 2026-10-14 · AFML ch 3 (Labeling)
- A seeded simulation (s2-b) held τ and the stop fixed in daily σ while the block before it (s2-a) taught "scale thresholds by σ√h"; the effect it attributed to horizon length was mostly the stop tightening relative to σ√h. The supplement check caught it by re-running with scaled units. → Every simulation states its units and is re-run in the units the artifact itself recommends before its conclusion is written.
- PREDICT_GUARDS greps static HTML, so overview/part maps drawn by JS (the norm for v5.2 maps) are invisible to it; Pass B caught a part-map label ("vào hay bỏ?") hinting a predict. → When maps are JS-drawn, guard them by reading the rendered map text (extract_units output or a headless dump) against every predict's answer before the cold read.
- A verify script kept stale exploratory sections whose printed numbers differed from the tables that cited it; the supplement reader flagged it as "the cited code contradicts the block". → Delete superseded exploration from verify scripts and cite only the script that prints the shipped numbers.

## 2026-10 · AFML ch 1 "Financial ML as a Distinct Subject" (single writer)
- Static SVG labels written with presentation attributes (`font-size="13"`, `fill="var(--ink)"`) rendered at 11px muted: shell.css's `svg text{fill;font-size}` beats attributes, and `fill="var(..)"` never resolves. → Write SVG styling as `style="…"` (the map generator converts attributes to style); visual_audit reads style font-size too.
- The recap map overflowed its cards because the overview reserved no room for answers. → Generate both maps from one spec whose card height already includes the wrapped answer lines (auto-stacked columns).
- Supplement check caught "SR 0.5 needs 16 years" as the 50%-power break-even, not a detection horizon (80% power needs ~25), and a "2 SE below backtest" embargo gate that cannot fail over a few months. → For any "how much data / which threshold" supplement, state the power (or the false-pass rate) the number implies.
- L1/HEDGE source fragments failed where pdftotext hyphenates across lines ("concave func-/tion"). → The audit now collapses whitespace in scope; pick source fragments that do not cross a hyphenated line break.

## 2026-10-14 — AFML ch 2 (Financial Data Structures), v5.2, 4 writers
- `extract_units.py` drops `div.math` that sits inside an `li`; three Pass-A readers reported "formula missing after a colon" in u6/u7/u8/u9 although the HTML had it. → Treat such findings as extractor artifacts after checking the HTML; fix SURFACES to capture `li div.math[data-fallback]`.
- shell.css `svg text{fill:…;font-size:11px}` overrides SVG `fill`/`font-size` attributes: the overview map rendered every label muted at 11px, and the visual audit (which reads attributes) cannot see the real size. → Set SVG text colour/size with inline `style`, or change the shell rule to `:where(svg text)`.
- `audit_template.py` L1/L2 still compared fragments against raw HTML and the scope with newlines (lessons said fixed); patched locally. `assemble.py` hardcodes the ch 4 `<title>`. `screenshot.py` crashes in PIL on a zero-size element and leaves no dark sheets. → Fix the shipped scripts.
- Planner supplement hypotheses were wrong twice more: the outline said backward-rolled futures go negative in contango (it is the forward roll; backward stays ≥ raw), and "runs threshold has a ½ floor so runs bars never collapse" (the EWMA rule still collapses TRB at p≈0,5 and p=0,55). Writers caught both by running code. → Keep "the outline's supplement claims are hypotheses; the writer follows the code" in every writer brief.
- Writers mixed English and Vietnamese number formats ("1,000 tick" next to "0,4"); Pass B flagged it as a contradiction risk. → Decide the number convention (vi: decimal comma, thousands dot; book numbers converted) in the writer brief before writing.
- A 6-column contrast table (exercises) was unreadable at 375 px even inside `.scrollx`. → Stack wide tables as labelled cards under 640 px (CSS `td::before{content:…}`), or ≤ 4 columns.

## 2026-10-14 — AFML ch 4 (Sample Weights), three writers
- KaTeX's hidden MathML (`.katex-mathml`) is absolutely positioned; inside a `.scrollx` table it escaped the scroll box and made the 375 px page 541 px wide while every visible element fitted. → `.scrollx,.mathblock{position:relative}` in the shell; the headless check asserts `document.documentElement.scrollWidth == viewport width` and bisects by hiding classes when it fails.
- Three writers shipped three number conventions (0.6 / 0,60, 1,000 / 2.000 / 200.000); `helpers.js fmt()` writes a decimal comma against the book's point. Pass B ranked it as a contradiction. → The writer brief fixes the number convention BEFORE writing (book's decimal point; thousands with a space; `1E6` as printed), and `fmt()` follows it.
- The audit's tag-stripping turned `in-bag</span>,` into "in-bag ," and `w<sub>i</sub>` into "w i"; `_idea_blocks` did not decode `&lt;`/`&amp;`. Eight false FAILs (L1, L2, enumerations, outline). → Match whitespace-insensitively everywhere and entity-decode inside `_idea_blocks` (patched in the ch04 run copy; port to `audit_template.py`).
- Pass B listed two `voice_boundary` candidates it "left out" under its 10-finding cap (a sklearn-version remark and an implementation-cost cause in book voice); the fix rules did not assign them and a writer then added a third beyond-book sentence marked only in Notes. → Every candidate a reader mentions, ranked or not, is assigned in the fix rules; a Notes marker never legalises a beyond-book sentence in the book voice.
- The planner's u10 "why" (per-observation decay penalises the dense period twice) was overturned by the writer's code: the dense stretch keeps its weight, older observations lose it. Same family as the ch 3 entry: outline supplement claims and "why" lines are hypotheses until code runs.
- One running metaphor still drifted across writers (tube = label in one unit, tube = time interval in another). → The outline binds the metaphor's mapping (what each object stands for), not only its name.

## 2026-10-15 — v5.2 AFML ch 6 Ensemble Methods (10 units, 4 writers)
- The 375-px horizontal scroll (451 px) was blamed by three writers on KaTeX in each other's parts; the real cause was long URLs/code in Notes. Element-rect probes found nothing because a long unbroken word overflows its `<p>` without widening the rect. → Bisect by hiding top-level sections and reading `scrollWidth`; shell now has `.notes p,.notes td{overflow-wrap:anywhere}`.
- Writers sharing one scratchpad overwrote each other's helper scripts (a report builder named `mkrep.py` ran writer A's generator on the run folder). → Each writer keeps scratch scripts under `scratchpad/writerK/`; say so in the brief.
- The orchestrator's `cd` drifted into the previous chapter's folder and re-ran its `assemble.py` (byte-identical output, mtime changed). → Every assemble/audit call uses an absolute `cd "$RUN" &&` prefix.
- A supplement's simulation (s10-a) reported ρ̄ as the correlation of one fit's trees across test points — the very measure another block (s3-b) had shown overstates ρ̄ ~4×; only the supplement check caught the self-contradiction. → The outline names ONE estimator for every quantity a supplement measures (here: ρ̄ = 1 − E[Var(φ|D)]/Var(φ) over independent training sets) and the writer brief binds it like a symbol.
- A "matches the formula to four digits" claim (s6-a) was an algebraic identity of how ρ̄ was computed. → Before citing agreement between a simulation and a formula, check the estimator is not defined from the formula.
- Supplement significance claims used the binomial SE of one test set with 2 seeds (s8-a). → Paired differences across ≥ 10 independent train/test draws; report the SD of the paired difference.
- `scripts/map_guard.py` (copied from this run; edit its artifact name and forbidden list) dumps rendered text of JS-drawn maps and unit headings and greps every PREDICT_GUARDS fragment — run it at Stage 4.
- Shipped-script fixes made this run: shell.css `:where(svg text)`, `.katex{position:relative}`, notes wrap, mobile `.ctrl` stack; helpers `fmt()` decimal point; audit_template `check_outline` entity-decodes; assemble.py title from `ILA_TITLE`.

## 2026-10-15 — AFML ch 5 (Fractionally Differentiated Features), three writers
- The chapter's headline result (E-mini stationary at d ≈ 0.35) rests on ADF with maxlag = 1; the critic flagged "FFD keeps S·X_t", writer code then showed maxlag = 1 passes ~80–100 % of FFD'd random walks at every length (AIC lags: d* median 0.95; KPSS rejects 20/20), and theory needs d > 0.5 for an I(1) series. Found only because the planner probed τ before the outline and the critic was asked for missing failure modes. → When a chapter's method ends in a statistical test, plan a supplement that re-runs the result under the test's other reasonable specifications (lags, trend term, a complementary test) on data with a known answer.
- One story split across three blocks put ADF evidence (s8-a) two units before ADF was explained (Pass B first_use). → A supplement may only use a test or term that the body has explained above it; evidence that needs a later concept moves to that later block, and the earlier block points forward in one sentence.
- headless_check's "wide" list printed only KaTeX MathML nodes (which do not overflow), so two writers each blamed the other for a 2 px overflow; the real cause was a `<select>` with a long option inside `.ctrl`. → Exclude `.katex-mathml` from the "wide" list and bisect by hiding sections (verify/probe_overflow*.py in the ch05 run); shell: `.ctrl select{max-width:100%}`.
- visual_audit V2 flags the numbered thread badges that sit on their own thread line (circle with solid fill) in every overview/recap map (10 "failures"). → Either draw badges beside the line, or teach V2 to skip a label whose own edge carries it; until then record them as deliberate in the summary.
- extract_units.py dropped a `<ul id>` without class `pts` (the reference list) — 6 missed texts. → SURFACES should capture any `ul[id]`/`ol[id]` in a unit.
- DOM word count gave supplement/book = 1.07 while the audit's lower bound said 0.83 — weight telemetry from the audit is not enough; report the DOM count.

## 2026-10-31 — AFML ch 9 (Hyper-Parameter Tuning), single writer, 7 units
- The book's own exercise setup broke the run: getTestData uses make_classification(shuffle=False), so unshuffled 10-fold gave single-label test folds; log_loss raised, GridSearchCV silently stored NaN and every node's mean became NaN while best_params_ still came back. → Before quoting any search result, check that CV scores are finite and print the label share per fold.
- The exercise replication ran >30 min with block-buffered stdout and no output, then had to be killed. → Time one worst-case fit first, print with flush=True, and reduce scale (say so in the block) when the projection exceeds ~15 min.
- s2-a (optimism vs number of configurations tried) compared a high-capacity single node with low-capacity 5/25 nodes; the supplement check showed capacity, not count, drove most of the effect. → When a simulation varies "how many tried", use nested configuration sets (1 ⊂ 5 ⊂ 25).
- s5-a stated "none of 20 seeds below p = 0.05" as if it were the pass rule; a correct sampler fails that ~64% of the time. → A multi-seed test states the expected rejection share (≈ α), not "never rejects".
- s3-a called log loss "proper, so a calibrated learned model always beats the base rate", backed by a widget whose learned model was calibrated by construction. → A widget built to satisfy a condition cannot evidence the claim; say "in expectation, if calibrated" and name the out-of-sample failure.
- screenshot.py crashed on a zero-size element again (third run); the copy patch guarding resize did not catch it. → Fix the shipped script at the screenshot step (skip elements with an empty bounding box), not at the contact-sheet step.
- Tested in sklearn 1.9.1: GridSearchCV weights the scorer for a plain estimator with sample_weight, but NOT for a Pipeline with step__sample_weight (the book's path); SVC(probability=True) is deprecated. → Version claims in Áp dụng blocks come from a label-flip test run in the block's verify script, never from memory.

## 2026-10-31 — AFML ch 7 (Cross-Validation in Finance), three writers
- The planner's sklearn probe checked only `cross_val_score`; writer C's code then showed that in sklearn 1.9.1 `GridSearchCV` (routing off) DOES pass `sample_weight` to the scorer while `cross_val_score` does not — the book's "avoid cross_val_score" advice holds for one entry point only. → For any time-bound library claim, the probe covers every entry point the reader will actually call (cross_val_score, cross_validate, GridSearchCV, Pipeline), with and without the new API switch, before the outline states the current status.
- Planner hypotheses overturned by writer code again: "large k makes purging expensive" (per-fold loss ≈ 2ℓ/(T − T/k) barely moves with k; ℓ/T decides), "purging removes nothing for 1-bar labels" (inclusive ≤ removes one per side), ".01T removes the post-test excess" (≈ 40%, wide CI). And the book's own k → T diagnostic is blind to a shuffled leak (flat at 0.75 for every k). → Keep "outline supplement claims are hypotheses"; ask writers to test the book's diagnostic against the failure it is meant to catch AND one it is not.
- Pass B found N meaning "configurations" in s1-a and "observations" in u5/s5-a, and n/N/T drifting for counts. → The symbol table binds every COUNT up front (observations n, bars T, configurations M, folds k), not only the chapter's named symbols.
- The critic caught spoilers the planner's own Stage-2 check missed: a unit question phrased as the answer ("vì sao CV vẫn báo là dự báo được?"), map labels naming the three overlap conditions ("train starts within / ends within test" implies both sides). → Stage-2 spoiler check reads every node label for what it IMPLIES about a predict, not only for answer phrases.
- A widget marker line drawn from the plot top crossed the legend (visual audit V2). → Selection/marker lines start below the legend box.
- DOM word count gave supplement/book 1.17 vs the audit's 1.00 — again report the DOM count.

## 2026-10-31 — AFML ch 8 (Feature Importance)
- The book's §8.6 experiment uses make_classification(shuffle=False) + contiguous purged folds, so 8 of 10 test folds were ~99% one class; the book's SFI exceptions (I_6, I_2, I_9, I_1, I_3, R_5) reproduced exactly *because* of it, and its MDA exception R_6 vanished once rows were shuffled. → Before reproducing a source experiment, check row ordering against the fold scheme; reproduce both the source setting and a corrected one.
- p5 was designed on a book claim ("both identical features look outright irrelevant" under MDA) that the planner's own probe had already contradicted (permutation ≈ halves; drop-column ≈ 0). The critic caught it. → Check every predict's intended answer against the probe numbers before sending the outline to the critic.
- Run infrastructure copied from the previous chapter carried that chapter's config (map_guard forbidden list + target file, audit_cfg TERMS/SCOPE_LINES/L3_STRUCTURE, assemble.py title). → Run-setup checklist: grep every copied script for the old chapter's name and words before Stage 3.
- Critic answers written as "-> applied: …" fail L5. → Use only "-> fixed:" / "-> kept:" (with a reason long enough to read as one).
- W1 opened with a single simulated run and showed "trung bình 14.0" for a quantity whose typical value is 20; Pass A flagged the mismatch with the body. → A simulation widget's initial state shows the typical result (pre-seeded many runs), not one draw.
- A supplement's "match PCs across windows by max |cos|" advice failed on its own example (near-equal eigenvalues → one PC matched twice). → Alignment/stability advice is tested on a degenerate case; with near-equal eigenvalues track the subspace (principal angles).
- The fix round put beyond-book sentences into book voice (a mechanism gloss in u3, "random fluctuation" as a cause of negative MDA in u5) after the cold read had run. → After the fix round, the orchestrator re-reads every changed book-voice sentence against the source before delivery.
- extract_units.py flattens <ol> without numbers, so Pass-A readers report "unnumbered list, later cited as 'điều 1'" for lists that are numbered. → Emit "1. 2. …" for ol items in the extractor.

## 2026-11-02 · ITBB ch 10 (v5.2, 4 writers)
- `audit_template.py` still compared fragments against a scope with newlines (10 false FAILs) and `_idea_blocks` still did not decode `&amp;` ("P&L monitoring" enumeration FAIL); both were logged as fixed in earlier runs. → Port the fixes into the shipped template (scope `re.sub(r"\s+"," ")`; `html.unescape` in `_idea_blocks`).
- `check_form` demands a topic sentence inside `.idea` for every `ul.pts`, including lists inside supplement blocks (3 FAILs). → Lists inside `.supp` use `ul.sl` (shell needs the style), or the check skips `.supp`.
- `extract_units.py` matched `<ul>` / `<ul id>` but not `<ul class="…">`, silently dropping 24 supplement list items. → SURFACES: `<(?:ul|ol)(?: (?:id|class)="[^"]*")*>`.
- Writers regenerated their reports in the fix round and overwrote the orchestrator's DEFERRED corrections (5 FAILs came back). → Orchestrator corrections to a writer's report go into the writer's generator (or the fix-round brief), not into the JSON.
- The inventory missed a source-internal tension that only shows when numbers are added (≈40% + another 36% vs "more than 50% in total"); a cold reader caught it. → Stage 1: for every set of percentages describing one episode, check they are arithmetically consistent and log F items.
- Fix-round sentences drifted beyond the book in small words ("chỉ" for "primary", "điều lạ" for "Note that", "của cả cuộc khủng hoảng"). → Keep the orchestrator's sentence-by-sentence re-read of every changed book-voice line against the source; ask writers to list old → new.

## 2026-11-02 — ITBB ch 7 (Execution), v5.2
- `extract_units.py` captured only the first row of a JS-built `<table>` inside a `.widget` (W5 timeline), so cold readers would have seen a one-row widget. → Before Pass A, diff every `.widget` innerText (headless) against the extract; add `.widget table` (rendered innerText) to SURFACES.
- In the fix round a writer "clarified" a book definition by adding examples the book does not give (footprint: "size, thời điểm, có hiện hay không") — beyond-book text in the book voice, invisible to every gate. → Fix-round brief: a definition the book states keeps the book's words; examples go in a supplement or a later book-grounded sentence. The orchestrator diffs changed book-voice sentences against the source (lessons 379) and looks specifically at definitions.
- A supplement simulation's headline (VWAP misses your own impact) came mostly from a modelling assumption (every trade in a bin prints at the same price) that its sensitivity check never varied; the supplement reader caught it. → For every simulation, name the load-bearing assumption and either vary it in the sensitivity run or state plainly that the result follows from it.

## 2026-11-02 — ITBB ch 9 (Research), v5.2 run
- `audit_template.py` still compared source fragments against a scope with line breaks and soft hyphens (U+00AD), and `_idea_blocks` did not collapse whitespace ("<b>A</b> trông" never matched): 59 FAILs on the first run, ~50 of them false. → Fix the shipped template (scope = whitespace-collapsed, strip U+00AD, collapse + unescape in `_idea_blocks`), not only run copies.
- `extract_units.py` silently missed `<h3>` sub-section headings and `p.sub.epigraph` (it warned). → Add both to SURFACES.
- Figures drawn at viewBox 640 shrank to ~55% at 375 px and their labels became unreadable, although visual_audit and the overflow check passed. → shell: under 520 px, `.widget{overflow-x:auto}` and wide SVGs `min-width:540px`.
- In the fix round writers rewrote their K_report.json from their own state and undid fragment fixes the orchestrator had made after the first audit. → Orchestrator edits to a writer's report go into the writer's fix brief, or are made only after the writers finish.
- The fix round put beyond-book glosses into the book voice in 12 places despite the rule; a fresh reader given the 60 changed paragraphs plus source.txt flagged 9 (hedge "several" → "nhiều", glosses of jokes and metaphors, a 1990s rationale turned into a present-tense rule). → After every fix round, run a fidelity re-read of changed book-voice paragraphs against the source with a fresh reader; it is cheap (~2 min).
- A predict (p7: "a lower-Sharpe strategy can still help the whole?") had an answer the book only implies; the cold read flagged it and it could only be kept. → At Stage 2, check that the book states the predict's answer in so many words; if it is only implied, make it a supplement question.

## 2026-11-02 — ITBB ch 8 (Data) v5.2 run

- Orchestrator edits to writers' `K_report.json` (dropping Notes-only contradictions, short guards) were silently undone when writers regenerated their reports in the fix round; the audit failed again on the same items. → Put such decisions in the writer brief (or filter them in the audit loader), never only in a one-off patch of the report.
- Shipped `audit_template.py` still compares source fragments against a scope with raw newlines and soft hyphens, and `extract_units.py` still empties `div.math` (both logged as fixed earlier). → Patched in the run copy again; fix the shipped scripts.
- At 375 px every widget SVG with a 620–640 viewBox rendered its labels at ~5 px; no gate catches it (visual audit checks overlap, not rendered size). → shell rule `@media (max-width:520px){.widget>svg{min-width:560px}.widget{overflow-x:auto}}` plus a headless check that the page itself stays 375 wide.
- A writer's fix for "the data cube is hard to picture" made the book voice say what the book does not (date as the third axis, while the book says a cube is created every day). Caught only by the orchestrator's re-read of changed sentences. → Fixes for "hard to picture" go into the widget or a supplement; the book voice keeps the book's structure.
- The planner's outline claims were wrong again (forward-fill lowers vol; s7-a catches all bad prints at every k; asynchronous-close probe numbers; s8-b design (i) cannot create Type I when the whole series shifts). The critic caught two, writer code the rest. → Keep "outline claims are hypotheses" and ask the critic to check supplement logic explicitly.

## 2026-11-02 · AFML ch 11 (The Dangers of Backtesting)
- The outline stated Lo's SE(Sharpe) with an annual SR and T in years (0.55 at 5 years); the verify script copied that formula into its "formula" column while its own simulation gave 0.447, and nobody compared the two columns until the supplement reader did. → A verify script prints the formula exactly as the text will state it next to the simulation, and asserts agreement within ~5%; a mismatch blocks the claim.
- W8's first seed showed a positive IS→OOS slope beside the book's "strong decay", and the s8-a headline numbers came from a 20-seed python run that disagreed with a 60-seed run of the widget's own JS engine. → Headline simulation numbers come from ONE large run (≥ 60 seeds) of the same engine the widget uses; the widget's default seed is the median case of that run, with a reseed button.
- The extractor copied from a previous run (ch08) still dropped `ul.sl`, `<details><summary>` text and `<ol>` numbering; four cold-read findings were "missing list / unnumbered steps" that render fine. → Fix the shipped `extract_units.py` (SURFACES: ul.sl, ol numbering, details>summary, tooltip data-tip as "[gloss: …]") and diff extract vs rendered innerText before Pass A.
- The cold-read fix round again pushed beyond-book glosses into the book voice (a definition of "flawless" the book does not give, a lottery analogy in §11.3, a dropped "may", an added "thường"); the fresh fidelity reader caught 10 sentences in 18 changed paragraphs. → Lesson 400 holds; also give the fidelity reader the OLD text so it can see which words the fix introduced.

## 2026-11-02 — AFML ch 13 (synthetic backtesting, 3 writers)
- The artifact viewer's CSP blocks the KaTeX stylesheet from cdnjs (scripts from cdnjs are allowed): publish warned and formulas would render unstyled. → assemble.py inlines katex.min.css with its woff2 fonts as data URIs (~370 KB); never `<link>` a CDN stylesheet.
- extract_units.py warns "17 reader-facing texts missing" for every `div.mathblock` because it compares TeX source with the captured data-fallback; the fallbacks were in the extract. → Treat mathblock TeX as captured when its data-fallback is present.
- The binding metaphor mapped φ to "độ chùng" (slack) and half-life to "độ giãn" (stretch); two cold readers flagged a band that is slack and stretched at once. → Bind a metaphor so no two mapped quantities are opposite states of the same object (here: φ = how weak the band pulls, distance = stretch).
- The supplement check caught three wrong teacher claims that every gate passed: ranking negative-SR nodes by Sharpe (the least-negative node lost 3.8× more), "narrow the stop when τ̂ rises" (the model's own OTR widens), and N = (2/SR)² ignoring the skew the same artifact had just measured. → Brief writers: any decision rule in an Áp dụng block is tested against the artifact's own simulations in the regime where the objective changes sign or the distribution is skewed.
- A binding "node order (PT, SL)" for the heat-map axes reversed the book's tuple (π, π̄) = (SL, PT); the fidelity re-read flagged it. → When a display convention differs from the book's notation, say so once in the body and keep the book's tuple where the book's symbol is quoted.

## 2026-11-02 — AFML ch 12 (Backtesting through CV), 2 writers
- Pass B's top finding was a sense shift in an OPERATION, not a symbol: "chạy ngược" meant reordering observations (book's S&P example) in u2 and reversing the price series (Exercise 12.1) in s2-a/s9-a; the two give opposite conclusions about drift. → At Stage 2, bind the meaning of every operation term the source uses in two places (reverse, shuffle, resample, roll) next to the symbol table, not only symbols and counts.
- The planner's null-market simulation (s8-a) could not test the book's claim it was meant to test ("WF has higher variance because early decisions use little data"): with no edge, every position is set before its return, so any rule's Sharpe has the same sampling noise. Only the supplement check saw it. → A simulation meant to test "method X is noisier" needs a setting where the mechanism can act (a weak real edge mis-estimated in small samples); under the null it tests selection bias only — say so in the outline before the writer runs it.
- A writer found a source-internal tension the inventory missed: the book defines σ_i² in words as the spread across paths while its formula needs each path's variance as a random variable (they differ by 1 − ρ̄). → Stage 1: for every formula, check that the words defining each symbol give the formula's result when substituted.
- The fix round again put two beyond-book clauses in the book voice (an interpretation of "played backwards", a regime-knowledge caveat); the orchestrator's old → new re-read caught both. Keep asking writers for the old → new list.
- The critic caught a planned-why that a later block refuted (k = 2 "default rule" vs 500 500 fits for 1 000 paths) and a spoiler chain (Part 2 title + hero sub endorsing the answer of p4). → Keep the critic's explicit spoiler pass over titles and hero.

## 2026-11-02 — AFML ch 10 (Bet Sizing), three writers
- The critic flagged all four collapsed "Tóm tắt nhanh" blocks as predict spoilers because the Pass C prompt does not say they are exempt. → Add to the Pass C prompt: collapsed part summaries are allowed to hold answers (they are exempt from PREDICT_GUARDS).
- "turnover" was used for traded volume in one part and for the number of trades in another, and the meta-labeling second model had ~5 names; Pass B caught both, and the fix brief had to bind them. → The outline's symbol table binds count-vs-volume words (turnover = Σ|Δm|, "số lệnh" = count) and one name for every model role (primary / secondary model) before writing.
- A block created in the fix round (s2-d) and rewritten supplement tables escaped the supplement check; the orchestrator's fidelity re-read then found s2-d's opinion false on the book's own path and a loss counted on the wrong basis in s7-a. → Fix rounds either create no new blocks, or every new/rewritten supplement claim goes through a fresh check together with the book-voice diff.
- Fix-round "clarity" edits moved teacher findings into book voice (a red callout saying the book's formula is wrong; a qualifier written as if it were the book's). → The fidelity re-reader rules explicitly on every new callout and every qualifier inserted into a book sentence; a source error is stated as a tension sentence pointing to its supplement.
- extract_units.py's `<ul class>` pattern had been patched only in run copies (lesson 385). → Ported to the shipped script in this run.

## 2026-11-03 — ITBB ch 12 (Evaluating Quants), v5.2, 4 writers
- The shipped `audit_template.py` still compared fragments against a scope with newlines/soft hyphens and `_idea_blocks` still did not collapse/unescape (lessons 383/396/406 again); `extract_units.py` still misses `p.sub.epigraph` even with the class added to SURFACES; `shell.css` still lacks the 520 px widget rule, `ul.sl` and a wrap rule for `table.contrast tbody th` (nowrap squeezed the question column at 375 px). → Fix the shipped files, not run copies.
- The fix round's cold-read fixes drifted beyond the book in 10 places (a superlative for "important", "không nghĩ hộ" for "do not do a good job", "gần hết" for "most", an invented "the author compares the two ends of Exhibit 12.1", a mechanism inside a tooltip). A Pass A request to reorder a paragraph also broke the book's own logical link. → Keep the fresh fidelity re-read with OLD/NEW + source after every fix round; when it conflicts with a cold-read fix, fidelity wins.
- Pass A readers flag every required source-tension sentence ("Exhibit has X, the list lacks Y") as "talks about the source". → Tell Pass A that a plain sentence stating a source-internal tension is required apparatus, like section headings.
- Pass B caught an Áp dụng block that relabelled the book's "four questions about edge" with four different questions (merged from a planned block at the critic stage). → When the critic merges two blocks, the merged block must reuse the book's enumeration verbatim and put teacher sub-questions under it.
- On a non-quantitative chapter the critic cut supplements to 12 and the weight landed at ~0.35–0.4; nothing was wrong with that. → Do not chase the ~0.8 pilot weight on chapters without mechanisms.
- A writer's inventory count ("21 sample questions") was wrong; the book prints 23. → Stage 1: count enumerated questions/items by line, not by eye.

## 2026-11-03 — ITBB ch 16 (opinion-heavy chapter, 2 writers)
- Fix-round "the author gives no reason here" sentences were themselves wrong twice (the source had a reason one sentence earlier, or an implied one). → When a fix says the book does not say X, the fidelity reader checks the whole scope for X before it ships.
- A fix round added a new knob (common-factor ρ) to a supplement engine, and the new knob overturned a decision rule in the next block (chasing helps Sharpe at Δ 0.5 once ρ ≥ 0.1). → Any new parameter added in a fix round is swept against every rule in every block that uses the same engine.
- The running metaphor mapped pods and platforms to the same object ("bench in the big workshop"); the outline's mapping table was internally consistent but two units used it at different levels. → Bind the metaphor per level (inside one firm vs across firms), not only per object.
- extract_units.py still drops `p.sub.epigraph` (lessons 397 not ported). → Port it.

## 2026-11-03 — ITBB ch 11 (Criticisms of Quant Trading), v5.2, 4 writers
- Binding tooltip wordings the orchestrator wrote into the fix-round brief broke TERMS ("short (bán khống …)") and the 25-word tooltip cap; four writers copied them verbatim into 10 places. → Binding wordings in any brief pass the same TERMS/length check as writer text before sending.
- Both `wrong` findings of the fidelity re-read came from orchestrator fix DECISIONS, not writer drift: replacing the book's own question ("where do quants come in?" → "toán học dính vào đâu?") to satisfy a cold reader, and dictating a "verdict" sentence that attached the author's answer to the wrong argument. → A fix decision that changes a book-voice sentence cites the source line in the brief, and the fidelity re-read covers orchestrator-directed rewrites too.
- Surfaces that quote another writer's part drifted in the fix round: the overview/recap map spec (writer A) kept "Lập luận 3 · bằng chứng" after writer D renamed it, and the capstone table s12-a cited a statistic (median) and a multiple (5×) that the linked blocks had changed. → After every fix round, diff map cards, capstone rows and part summaries against the final text of the blocks/units they cite (a headless dump of h2s + card labels is ten lines).
- The supplement check found a monitor rule (returns-based R² for crowding) that fails inside the artifact's own simulation (s4-a: R² ≈ 4% at true exposure 1.0). → Every Áp dụng measurement rule is run on the data-generating process of the artifact's own related simulation before it is written.
- The critic's maths was wrong once (SE of an annual Sharpe √((1+SR²/2)/T) "at any frequency"; it holds only for annual sampling) and the writer's simulation caught it. → Critic and checker formulas are hypotheses too; writers run code before adopting them.
- `extract_units.py` still misses `p.sub.epigraph` (part openers) and probes `ul.sl` nested in `li` as missing. → Add `sub epigraph` to the part-opener regex in the shipped script; flatten nested lists before the probe.
- `check_cold_read` rejects outcomes under 12 characters after "fixed:" as well as "kept:". → Write each outcome as what changed ("fixed: W4 moved under u4-3"), never "fixed".

## 2026-11-03 · Aggarwal Recommender Systems ch 1 (resumed run)
- The previous session stopped mid-Stage 3; writers A and B left drafts but no K_report.json, and audit_cfg.py skips a missing report silently, so an audit at that point would have passed u1–u7 vacuously. → When resuming, list parts/K.html without K_report.json first; audit_cfg should FAIL when a part file has no report.
- extract_units.py had no surface for the part epigraph (`p.sub.epigraph`) and exited 1 on it even after adding the class to the `p class=` alternation. → Add epigraph to SURFACES properly in the shipped script (or move epigraphs into the part h2 block the extractor already reads).
- Fixers' "synthesis" sentences in book voice (a name-equivalence the book does not state; a "the item that helps most…" summary) passed the text audit. → The orchestrator's post-fix source re-check (lesson 379) must cover every sentence a fixer marks as "my synthesis"; reject or rewrite to the source's exact claim.
- `visual_audit.js` passed a W7 label touching the figure title and two duplicate origin labels; its glyph-width estimate misses them. → Stage 4b also measures real `getBBox()` overlaps of all SVG text in a headless page at desktop and 375 px (svg_overlap.py in the ch11 run).
- A second Pass B on the fixed artifact still found 10 cross-unit defects (a sense shift of "degrees of freedom" between t-distribution and build choices, three names for one block, two units on 2008 that looked contradictory). → After the fix round, run Pass B again on the final text; it is cheap and the fix round itself creates drift.

## 2026-11-03 — ITBB ch 14 (High-Speed Trading), v5.2, 4 writers + hero/overview file
- assemble.py only knows parts A–D and moves `#recap`; a writer owning hero + overview had nowhere to go first. → Give hero/overview their own part file (`O.html`) and put it first in the order list (`["O","A","B","D","C"]`); keep recap in the last writer's file, built after the others hand in their answer sentences.
- extract_units.py again missed reader-facing text: `p.sub.epigraph` in a part opener and `p.obnote` (a widget's per-step note). → Add both to SURFACES (unit pattern and side_text) in the shipped script; diff the extract against rendered text before Pass A.
- The overview/recap maps (viewBox 1240, min-width 900) sat inside the 760 px `main`, so desktop readers had to scroll sideways too. → shell.css: `@media (min-width:980px){#overview .mapwrap,#recap .mapwrap{width:min(1240px,calc(100vw - 48px));margin-left:calc(50% - min(620px,calc(50vw - 24px)))}… svg{width:100%}}`; check it with a viewport screenshot, not an element screenshot (the element box hides the breakout).
- audit_template.py still lacked U+00AD stripping, whitespace-collapsed scope/artifact and unescape+collapse in `_idea_blocks` (4th run). → Port to the shipped template; until then patch the run copy before Stage 3 and ship a `scope_flat.txt` so writers can check source fragments.
- The planner's null-model probe showed the author's "each row should be 1/10 of the row above" argument (Exhibit 14.11) is failed ~36× by a stationary Poisson process too (counting noise in small windows); the real evidence is the in-row spread. → Before building a widget or predict on an author's statistical argument, run the obvious null model; if it also "passes", the supplement says so plainly and the predict rests only on the book's numbers.
- The fidelity re-read caught 5 drifts in 42 fix-round sentences (a weakened intensifier "rất", an added analogy, a dropped "not trivial", an inferred comparison class, a hedge strengthened "scarcely" → "không"). → Keep the OLD/NEW fidelity reader; tell writers that a fix may remove words only if the book's claim survives.
- Pass B caught summary and recap surfaces repeating a number whose tension is only flagged later in the body (">40 messages", "10 µs (0.1 ms)"). → A number that carries a source tension never appears in a summary or recap without its tension wording; the bindings file lists such numbers.
- Writer C hit the API spend limit mid-task; its recap had already been written to disk. → Writers save after each component; the orchestrator inspects files on disk before relaunching.

## 2026-11-03 — ITBB ch 13 (HFT intro, v5.2)
- The book's own arithmetic was wrong (SEC fee $22.40/1M × $70 = $0.00157, book says ~$0.006 → "about triple" the $0.001 margin; true ratio ~0.8) but its direction held. → Design the predict so the book's figure and the recomputed one fall in the SAME option ("cùng cỡ với toàn bộ khoản lãi, có thể hơn"); the book voice states only the surviving direction + one tension sentence, the book's numbers are quoted inside the correcting supplement.
- Three writers in their fix round would have assembled into the same artifact file at once. → Fix-round brief: each writer assembles to `writerK/fix.html` and audits it with `ILA_ARTIFACT`; only the orchestrator writes the final file.
- The post-fix fidelity reader caught 3 hedge drops inside NEW metaphor sentences ("on a typical day" lost when the shop image was added) and one supplement rescale error ("252 days → every annual figure −3%" ignores the fixed cost F). → Fix-round brief: a metaphor sentence added for a cold reader carries the book sentence's hedges; any rescaled figure says which terms are fixed.
- Shipped scripts still unpatched (audit scope whitespace/soft hyphen, shell `ul.sl`/520 px rule, extractor `p.sub.epigraph`): patched in the run copy a fourth time. → Fix the shipped files.

## 2026-11-03 — ITBB ch 15 (HFT), v5.2, 3 writers
- The ila-tools venv has playwright but no numpy; every writer silently fell back to system python3 for simulations. → SKILL.md "Tooling" should say: simulations with system python3 (numpy), playwright/screenshot with the venv — or add numpy to the venv.
- A fix-round gloss added to recap card lines ("something structural (quan hệ kinh doanh)") overflowed into the neighbouring card; the writer's own preview said "no overlaps" because it checked one map, the shared visual audit caught 3 collisions. → After any fix round, re-run visual_audit on the assembled artifact before the fidelity re-read, never trust a writer's partial preview.
- For a chapter whose content is at another frequency than the reader's system, the critic pass was most useful when told to name which blocks a low-frequency builder would skip: 16 → 12 blocks, weight 0.60, and 13 why-lines were rewritten to name a decision at the reader's own horizon (limit order left over news, signal-to-fill gap). → For lens/scope mismatches, give the critic that exact question.

## 2026-11-03 — Aggarwal Recommender Systems ch 2 (formula-heavy), 5 writers
- The run shell loaded KaTeX from `cdnjs …/KaTeX/0.16.22/`, which is a 404; ch01 had no formulas so nobody noticed, and every ch02 writer reported "KaTeX did not load in the sandbox" and checked only the fallbacks. → Before Stage 3, `curl -sI` every CDN URL the assembler emits; a "did not load" report from more than one writer is a URL problem until proven otherwise (0.16.11 works).
- A widget calculator with a teacher's assumption (10⁹ ops/s) printed "≈ 116 ngày" two units before the book's own misprinted "115.74 days" was corrected to 1157 — Pass B #2 caught the collision. → When a supplement corrects a book number, grep the artifact for near-equal numbers produced under other assumptions and say which assumption each uses.
- A writer put the 10× correction of the author into book voice during the fix round ("con số in trong sách … nhỏ hơn 10 lần"). → The fix brief must repeat: a correction of the author lives only in a labelled supplement; the book voice states the book's figure plus a pointer.
- The critic caught a mechanism error in a planned Áp dụng claim: a significance-weighting discount common to all neighbours cancels in Eq 2.4's normalised average, so it cannot "stop neighbours from dominating" a cold-start user. → For any supplement claim about a weighting/normalisation knob, check whether a uniform factor cancels in the formula it feeds.
- The fidelity re-read caught 8 drifts in 75 fix-round sentences (an added "Vì thế" cause, "After all" reversed, a lost "might have", "more easily" → "ngay", an added mechanism, "combining the ideas" → an identity, a dropped "when at least k users…" condition). → Keep the OLD/NEW fidelity reader after every fix round; conditions in book sentences ("when…", "in traditional…") are the most often dropped.
- extract_units.py run with system python3 reported 104 missing surfaces (no playwright); with the ila venv it reported none. → Always run the extractor with the venv python.

## 2026-11-04 — Aggarwal Recommender Systems ch 4 (content-based, music-game lens)
- The binding "book figure + one tension sentence" wording made every writer assert the book's wrong claim as fact and retract it in the same paragraph (u8, u9, u11); three cold readers flagged the whiplash. → Writer brief: from the first draft, introduce a printed calculation or claim that a supplement corrects as the example's own ("Phép tính in kèm ví dụ…", "Ví dụ in kèm nói…"), then the tension sentence; never state it in the plain assertive voice first.
- Two Bibliographic-Notes E items (E23, E25) were in the inventory but assigned to no writer; only a writer's hand-in note caught it. → Outline: every E and F item names its unit/writer in the coverage summary; the planner greps the inventory ids against the outline before Stage 3.
- `visual_audit.js` aborted part B's script on `window.matchMedia` (jsdom has none), so B's SVGs were silently unchecked by the first visual run. → Shell helpers / writer brief: guard `window.matchMedia && …`; treat any "part K TypeError" line in the visual-audit output as a FAIL.
- The supplement checker caught an Áp dụng decision table (per-user Bayes / logistic / SVM by play count) that silently needs a negative class the lens's unary labels do not supply. → For implicit/unary lenses, every model-choice rule in an Áp dụng block states where the negatives come from.
- The fidelity re-read caught 12 drifts in ~80 fix-round sentences, including two deletions that removed book claims found nowhere else ("different source of data", "logistic … particularly useful for binary"). → Fix brief: a deletion for "repetition" names the surviving sentence that carries the claim; the fidelity reader checks deletions, not only rewrites (lesson 474 holds).

## 2026-11-04 — Aggarwal Recommender Systems ch 5 (Knowledge-Based), 4 writers
- The outline itself planned a reconciling sentence for a source tension (F1 "empty set not an issue" vs "fruitless session": "the first claim is about the first retrieval"); the writer shipped it, and the fidelity reader flagged it as resolving the book's tension in book voice. → Stage 2: for an F item the outline lists both sides and a plain tension sentence only; never a reconciliation the book does not make.
- Pass B found a tension Stage 1 missed: the book attaches a support list (25/20/20/15%, Locality=Yonkers) to "the example of Table 5.2", a five-house table with no Yonkers. → Stage 1: for every example the book attaches to a printed table, check that the example's values can come from that table.
- The first version of the tension sentence had wrong arithmetic ("with five houses support is a multiple of 20%" ignores retrieved subsets); caught by the fidelity reader. → Any arithmetic inside a tension sentence is verified by code like a supplement number.
- The supplement check found an Áp dụng rule (prune vs re-search) "evidenced" by a widget run in which the two modes give identical results (same-direction critiques nest). → An Áp dụng claim about a design choice cites a simulation run in BOTH modes, not one mode's number.
- The critic caught a planned Áp dụng (hard filter difficulty ≤ skill + δ) that contradicted the book's own warning two units later (an estimated value the user never chose put into the query). → Pass C should check every Áp dụng against the book's warnings in later units, not only earlier ones.
- Writer A's maps copy unit questions from the outline; two writers changed their h2 later and the maps drifted (fixed by the orchestrator). → After hand-in, diff map card strings against final unit h2s before the audit (scriptable).

## 2026-11-04 — Aggarwal Recommender Systems ch 6 (ensemble/hybrid), 4 writers
- Three source-internal tensions (entry-wise subsampling "every user represented" vs "dropping entries leaves users unpredictable"; Burke's cascade "incl. boosting" in §6.1 vs "narrow, author broadens" in §6.5; meta-level "monolithic" flatly vs "in many cases not a true ensemble") reached the artifact and were caught only by Pass A / Pass B #2. → Stage 1: for every taxonomy member defined in an intro section, diff that definition against the member's own section and log F items.
- The critic called a supplement mechanism "circular" (pseudo-plays for a new song) and the block was cut to match; the supplement checker traced the mechanism and showed it is a real co-play signal. → When two reviewers disagree on a mechanism, the one who traced it (code or step-by-step) wins; record both verdicts and the resolution in COLD_READ.
- visual_audit.js flagged 13 items; all 13 were false positives (edge-crossing estimates, glyph-width estimate), while a real getBBox pass at 1280 and 375 px showed 0 overlaps / 0 overflow. → Ship the getBBox text-overlap + rect-overlap check as a script next to visual_audit (lesson 465 again).
- A verify output (`C_switch.json`) was 0 bytes while the widget had already embedded its numbers. → Writers' self-check asserts every verify output file is non-empty.
- L4 prose length counted a Notes paragraph (227 words) as a FAIL. → Exempt `#notes` from L4, or tell writers Notes lines are one fact each.
- `map_guard.py` copied from the previous run hardcoded the previous artifact name and part maps. → Parameterise it (artifact from audit_cfg.ARTIFACT, maps from L3_STRUCTURE).
- Simulations went against the user's own design hints twice (hot slots RAISE top-1% concentration; the switching threshold is a sensitivity, not a number). → Keep "outline claims are hypotheses" for user-suggested Áp dụng too; report such reversals plainly in the delivery summary.

## 2026-11-04 — Aggarwal Recommender Systems ch 3 (Model-Based CF), 5 writers + O file
- `assemble.py` `order` still lacked "E" after the split grew from 4 to 5 writers; every writer flagged it and previewed with scratch copies. → Set `order` the moment the writer split is decided; writers check it in their first preview.
- The critic's maths was wrong twice (α = 0.3 "diverges" is a bounded 2-cycle; "the global penalty protects light users" did not hold in the toy) and writer code caught both. → Critic/planned-why claims stay hypotheses until a verify script prints them (reinforces earlier lessons).
- Appending critic outcomes as an override section left pre-critic text in titles, map cards, unit questions and predicts that five writers copy from. → Patch the outline body in place (metaphor table, part titles, map cards, unit questions, predict blocks); keep the override section only as the record.
- A predict premise that was itself the simulation's scenario (p10: "2 rating, 10 con số") was undercut when the supplement reported the nuanced result (λ helps those users in 40–85% of seeds). → Predict premise = the book's own scene; specific scenarios live in the supplement with their nuance.
- 44 critic outcomes written as "-> downgraded:" / "-> dropped:" failed `check_cold_read`. → Write every outcome as "-> fixed: …" or "-> kept: …" with a ≥ 12-char reason from the start.
- One 5-unit part column drove the overview canvas to ~2100 px with a 600 px empty band under the other columns. → In the map spec, split any part with > 3 units into sub-columns and trim the viewBox to content.
- `audit_cfg.py` now reads `ILA_ARTIFACT` so each writer audits its own `writerK/fix.html`. → Port to the template.
- Fidelity re-read after the fix round: 16 drifts / 1 wrong in 145 changed sentences; the one `wrong` was a recap card written from the outline (B_ij = μ + …), not from the body. → After the fix round, diff recap answer lines against writers' final `RECAP_ANSWERS` and the unit text, not the outline.
- `extract_units.py` still misses JS-rendered labels inside widgets and text containing `&lt;` in an `<li>`; appended by hand for the readers. → Probe with rendered innerText, not raw HTML.
- Fidelity vs critic conflict: the critic wanted no hedge in the right predict option; the fidelity reader flagged the unhedged option as stronger than the book ("can cause overfitting"). → Fidelity wins; keep option lengths equal by hedging the wrong options too where natural.

## 2026-11-05 — Aggarwal ch07 (Evaluating Recommender Systems), 20 units, 5 writers
- The outline itself planned two PREDICT_GUARDS violations (a supplement above p18 stating its answer; a deep book item two parts above p19 stating its direction); only the advisor caught them. → Before the critic, grep the outline for each predict's answer fragments in every unit, block and map chip above it.
- 18 of 19 planned predicts had the correct answer at (b), usually the longest, mechanism-bearing option. → Assign correct letters and balance option lengths at outline time; the critic checks the distribution.
- Six outline-mandated "tension sentences" (six goals vs eight subsections, "only difference" vs proportions, summary omissions) were flagged by the fidelity reader as teacher corrections in book voice and moved to Notes. → Only a cross-section tension a reader will trip on gets a body sentence; the rest are Notes lines from the start.
- The planner's MNAR probe compared an oracle-ish scorer with a log-trained model; with both trained on the same log the effect held only at 25–50% random slots. A planned "correction of the author" (discount ordering) was itself wrong; the critic's script caught it. → Planner probes train every compared model the same way; a correction claim is swept over its whole parameter range before it is planned (lesson 426/457 again).
- shell.css dark-mode `--apply-bg` (brown Áp dụng background) came from an early dark block outranking the v5.2 tokens. → Fixed in the shipped run-shell/shell.css.

## 2026-11-07 — v6: key takeaways replace "Tóm tắt nhanh"
- The collapsed part summary at the top of each part was a dense recap paragraph (ch 9 part 2: 10+ ideas in one block), useless for a quick review. → v6: a visible `aside.keys#keysN` after each part's last unit (3–8 key concepts, 3–5 one-sentence takeaways linking to their unit), and `#keys-all` generated by `scripts/collect_keys.py`. Entries above that mention "collapsed summaries" (432, 475) now apply to the keys block: Pass B/C exempt the part's own predict answers, never a later part's; a number with a source tension stays out of it.
- First real retrofit (ch 3, 7 parts): with "one line ≤ 20 words" and "3–5 one-sentence takeaways" the blocks read as telegraphic notes, unreadable without context, and big parts (7 units) dropped whole units' conclusions (carry/LTCM 1998). → Concepts 1–2 complete sentences ≤ 40 words; takeaways ≥ 1 per unit, ≤ 2 per unit, 1–2 sentences ≤ 45 words; check_keys enforces unit coverage.
- Second ch 3 retrofit: one part-level block with ≥ 1 takeaway per unit was still a wall (14 bullets for a 7-unit part) and lost the link between a unit's question and its answer. The user pointed at v4.3's per-unit "What to keep" box as the model. → v6: a "Tóm lại" summary as the last block of every unit (2–4 bullets answering its question), part end keeps only Key concepts, `#keys-all` lists question → summary per unit.

## 2026-11-08 — AFML ch 15 (Understanding Strategy Risk), v6, 2 writers + orchestrator maps
- The orchestrator's own fix brief told writer B to soften the book's ".7 → .67 will wipe out all the profits" to "gần như" because θ(.67) = 0.114; the fidelity re-read flagged it as a weakened book claim in book voice. → When a book number is a rounded boundary (.67 for 2/3), book voice keeps the book's wording; the rounding goes to Notes or a labelled block, and only a predict option may hedge.
- audit_template.py still compares L1/HEDGES source fragments against an uncollapsed scope (5th run): hedges split across line breaks ("stop-\nloss") failed until patched. → Patch the shipped template: collapse whitespace, strip U+00AD, accept both "-\n" joins (keep and drop the hyphen).
- visual_audit.js again reported 6 path-crosses-label failures on the maps and w2 that a real getBBox pass at 1280/375 px showed as 0 (after one real w2 legend fix it had also flagged). → Ship verify/svg_bbox_check.py (getBBox text overlaps + strokes sampled through text boxes) next to visual_audit.js; treat the jsdom estimate as a pointer, the getBBox result as the gate.
- The book's printed approximation for the bootstrap (N[p̄, p̄(1−p̄)], no 1/⌊nk⌋) was found only because the planner re-ran the snippet against an actual bootstrap at Stage 1. → For every "approximation" an author prints next to a procedure, run both and compare before planning the unit.

## 2026-11-08 · AFML ch 16 (HRP), v6 run
- The outline and the critic quoted a 2 000-run sensitivity result ("σ₀ = 10% flips the ranking") as fact; the writer's 10 000-run re-run with a bootstrap CI showed a tie. → A sensitivity number may enter the outline or a critic answer only with the same iteration count as the headline result, or with a CI; otherwise it is labelled "chưa chắc" and the writer must re-run before stating it.
- The book says weights "rebalance only among peers" of the tree, and three units' metaphors (org chart: khối → phòng → người) repeated it, while the algorithm bisects the sorted LIST by position and cuts a cluster in the book's own example; Pass B caught it. → When the book attributes a property to a structure but the algorithm runs on a derived object, audit every metaphor/summary sentence against the algorithm, not the structure.
- macOS has no `timeout`; a `timeout 500 python screenshot.py` silently skipped the post-fix screenshots. → Use the Bash tool's timeout parameter or run_in_background for long screenshot runs.
- visual_audit counted hidden (display:none) toggle states and edges drawn under opaque node circles as collisions. → Trim graph edges at the node radius and place toggle-state notes outside the other state's paths, so the gate is clean rather than explained away.

## 2026-11-08 — AFML ch 14 (Backtest Statistics), v6, 4 writers, 2 fix rounds
- The planner's "binding formula" for π (TWRR) had P̄_{j,t} where the page prints P̄_{j,t−1}; writer B caught it from the page image. → Outline LaTeX transcribed by the planner is a hypothesis: writers re-transcribe every formula from the page image and flag differences.
- `audit_cfg` FATAL on "part file without report" blocked every writer's own preview audit while others were still writing (each audited a scratch copy). → Make the FATAL apply only to the final artifact (not `writerK/*.html`), or let writers pass `ILA_PARTS=K`.
- The shared `verify/stats.py` held only the book's (buggy) snippet ports; writer D's s14-b recipe used them and inherited exactly the bugs s3-a/s5-c/s6-a warned about (supplement check caught it). → Put the corrected functions in the shared module before writers start, and say which one each recipe must call.
- Pass B #2 flagged predict back lines citing "(b)" while options were unlabelled bullets in 5 units. → Writer brief: predict buttons always carry "(a)/(b)/(c)" labels.
- The first fidelity read found 23 drifts, 19 of them teacher mechanisms/arithmetic in book voice (TWRR cash-flow invariance, PSR denominator sign argument, cost ×2 consequence) and in Tóm lại bullets; the post-fix re-read still found 13 (mostly tooltips that defined a term beyond the book). → Writer brief: tooltips are book voice too — a gloss may name, not explain a mechanism the book does not give.
- `screenshot.py` at 375 px on a 300 KB artifact exceeded the 120 s tool timeout. → Run it in the background from the start.
- Supplement weight rose from 0.96 to 1.10 during fixes because fidelity fixes MOVE mechanisms from book voice into supplements. → Expect the weight to rise in fix rounds; trim at the critic stage with that margin in mind.

## 2026-11-10 — AFML ch 17 (Structural Breaks), v6, 4 writers + orchestrator maps
- The critic rewrote p5's stem to the book's "bubble → burst → bubble" case; the writer's own s5-b then showed SDFC catches that path 88% when the last bubble is still running at T, so the keyed answer was wrong for the stem as written (Pass A caught it). → When a predict stem describes a scenario the artifact simulates, run that exact scenario before the stem ships; the stem fixes every free detail (here: the sample ends after a burst).
- s13-b normalised SADF_t by its simulated per-t 95% quantile; that quantile is ≈ 0 or negative just after t = τ, so the ratio explodes/flips sign (supplement check). → Features calibrated against a simulated null use a difference (stat − q95_t) or the null percentile, never a ratio.
- For sup-type statistics (CSW sup_n, SADF_t) planners and writers mixed per-bar and per-path rates and per-t vs whole-sample nulls; the critic caught the SADF case (0.4–0.7 per t vs 2.10 whole sample). → Any threshold for a running statistic names its unit (per bar / per path) and which null (per-t / max over t) it is calibrated on.
- My own fix brief told writer A to "make the losers' identity explicit"; the fidelity reader flagged the resulting sentence as beyond the book (lesson 454 again). → Before sending a fix brief, check that every requested book-voice change can be made from the book's own words; otherwise route it to "kept".
- The shipped audit_template still compared source fragments against an uncollapsed scope (6th run); patched the run copy (three variants: as is, hyphen kept, hyphen dropped).

## 2026-11-10 — AFML ch 18 (Entropy Features), 5 writers
- The orchestrator's binding decision for "window" (the 2n span around i) picked one of the book's two senses; the book also calls n itself "window length/size" (L238, L259, L285, L293). The post-fix fidelity reader caught it after writers had renamed every "window length n". → Before binding a term's meaning in a fix brief, grep the source for every use of the term and bind all senses the book uses, not the one that looks cleanest.
- screenshot.py hung for 17+ minutes on a 25-widget page: every element screenshot timed out at 30 s and most unit sections were skipped. → For heavy pages use viewport shots after scrollIntoView on chosen ids (ch18 verify/viewshots.py, ~1 min for 38 shots at light/dark × 1280/375); run screenshot.py only as a background extra, never as the gate.
- A supplement quoted AUCs for one setting from three separate random draws (0.873 in the table, 0.882 two paragraphs later); the supplement re-check caught it. → Writer brief: every number quoted for one setting comes from one draw (same seed/blocks); a re-run for a new paragraph regenerates the table too.
- The book compared an LZ estimate in bits on quantile codes with the Gaussian differential entropy in nats (1.42) and called it "the correct answer"; Figure 18.1 was not reproducible from the printed code. → For every "estimator recovers the theoretical value" claim, check the units, the log base, and that both sides are the same object (differential vs discrete vs estimator output) before planning the unit's predict.
- Snapshot ALL.txt before each fix round (scratch/pre_fix/) so the OLD/NEW fidelity reader has a diff; it found 15 then 9 drifts, mostly recap lines dropping hedges/conditions. → Keep the recap in the last writer's hands and rebuild it from final usum bullets after every fix round.

## 2026-11-11 — AFML ch 19 Microstructural Features (v6, 19 units, 5 writers, 7 part files)
- The critic, allowed to run code, found a failure mode nobody planned: an estimator from an earlier unit feeding a later one makes it circular (tick-rule sign = sign of Δp, so a regression of Δp on tick-rule signed volume shows t ≈ 156 with zero true impact). → Pass C prompt: for every estimator that consumes another unit's output, ask what happens when that input is itself derived from the regression's left-hand side; let the critic run the planner's engine.
- A simulation parameter was worded two ways ("probability of copying the previous sign" vs "probability of repeating it"), which implies two different correlations for the same number; Pass A and Pass B both caught it. → The outline binds every simulation parameter as its generating process in words PLUS the statistic it implies (ρ = copy probability ⇒ lag-1 correlation ρ, P(same sign) = (1 + ρ)/2).
- New supplement claims written in the fix round were wrong again (a "combined case" number that was pure noise because the true covariance is exactly 0; advice to prefer b·log V that the block's own tape contradicts; a one-sided vs two-sided threshold). The post-fix supplement re-check caught all three. → Keep the supplement re-check after EVERY fix round, pointed at the list of new/rewritten claims the writers report.
- A capstone table that paraphrases other writers' blocks introduced 4 of the 13 supplement findings (reversed rule, dropped condition, other seed's numbers). → Capstone rows quote the linked block's own sentence and number, are built last, and are re-diffed after every round; or ship only the tier column with links.
- The orchestrator's own fix decision ("describe the axis by the construction, printed label to Notes") was flagged `wrong` by the fidelity reader: it silently replaced the book's words (lesson 454 again). → For a printed slip in a description, keep the book's words with a neutral gloss in parentheses; never substitute.
- The audit's weight telemetry (1.00) and a DOM count (1.13) disagree in the other direction this time (audit counts Tóm lại after a unit's last block as supplement for some parts, DOM count opens code `details`). → Report the DOM count with and without code blocks; a writer's per-part ratio must be computed the same way as the orchestrator's.
- visual_audit.js flagged 3 labels (2 V3 overflow, 1 V2 crossing) that getBBox at 1280/375 px and screenshots show clean. extract_units.py still lists every display formula's TeX as "missing" although the fallbacks are captured. → Still unported: bbox check as the shipped gate; mathblock TeX treated as captured.
- Splitting one writer over two non-adjacent part files (A = hero/overview/Part 1, G = exercises/refs/recap) with assemble order A–G worked; the recap and capstone were done in a separate last step after each round. → Keep "writer A step 2" as an explicit step in every fix brief.

## 2026-11-11 — AFML ch 20 (Multiprocessing and Vectorization), v6, 4 writers
- Four writers timed multiprocessing code on one 8-core machine at the same time; Pass B found five values for "pool start-up" and three for the same Snippet. → For a chapter whose supplements are timings, the orchestrator runs ONE canonical benchmark alone on a quiet machine before Stage 3 (`verify/bench_final.py`), names one home block for it, and the brief forbids writers from timing anything else in parallel.
- The planner's Stage-1 probe (pool start-up 0.78–4.57 s, "main1 slower than main0") was true only because the probe script imported pandas; under spawn each worker re-imports what the job forces it to (main script, callback module, pickled pandas objects). The supplement checker found it by re-running with and without the import. → Any process start-up number states the start method and what the main script and the job import; measure both variants before planning a block on it.
- `extract_units.py` drops KaTeX display formulas from ALL.txt (11 here), so no reader saw them. → Until the extractor carries the `data-fallback` text, the orchestrator compares screenshots of every display formula with the page images before delivery.
- After a fix round a writer's `OUTLINE_TOPICS` kept three paragraph openers that no longer existed (the writer's own report check said 0 problems). → The orchestrator runs the audit on the assembled file after every fix round, not only the writers' previews.
- A map whose viewBox height is set from `getBBox()` in JS fails the jsdom visual audit (no getBBox) with a false overflow. → Give such SVGs an explicit initial viewBox tall enough for the content; let JS trim it.
- The critic caught five predict leaks that came from the OUTLINE itself (unit questions and map member names stating the answer: "vì sao Python phải dùng multiprocessing", "để không hết RAM", the four reason names). → Before the critic, read every unit question, part title and map member list against each predict's options.
- Fix-round advice written by a writer to resolve a checker finding ("keep pandas out of the main script") was itself wrong for the lesson's own engine (jobs carry pandas objects); the second supplement check caught it. → Keep the second supplement check after every fix round that adds advice.
