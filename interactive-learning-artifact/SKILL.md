---
name: interactive-learning-artifact
description: Build a verified, interactive HTML learning artifact from a chapter, section, or paper of an attached source (book PDF, lecture notes, article). Use this skill whenever the user asks to create an interactive learning experience, a study artifact, a "learn chapter X" deliverable, or wants to turn dense source material into something visual and interactive for studying — in any domain (quant finance, economics, ML/DL/RL, recsys, mathematics, or anything else). Also use it when the user asks to "teach me chapter X from this book" with an attached source file. The core guarantees are completeness (nothing in scope silently dropped) and provenance (every number traceable to a source sentence via a mechanical audit) — so this skill applies even when the user only says "make slides/materials from this chapter" but expects faithful, complete content.
---

# Interactive Learning Artifact

Turn a bounded scope of a source text (chapters of a book, sections of a paper) into a single interactive HTML artifact for studying — with three non-negotiable guarantees:

1. **Completeness within scope.** Omission is a defect, not editorial judgment. Every named concept, number, worked example, figure, assumption, and disambiguation in scope appears in the artifact — including **every member of every named enumeration** (the letters of an acronym, "the six types of X"), each with the source's definition of that member.
2. **Provenance.** Every quantitative claim in the artifact is mechanically traced back to a source sentence by a blocking audit script. Verification by code, never by self-report — a model attesting "I checked" is not verification.
3. **Readable presentation.** Fidelity constraints bind the *data layer*; the *presentation layer* is judged as something a human reads and looks at. Verification apparatus — line refs, field labels, `[not in source]` markers — must never dominate the reading line, and generated graphics must be visually clean (no overlapping labels), which is itself gated by a script (Stage 4b), not by self-report.

The output is always **one artifact**, even for multi-chapter scope, organized internally by argument units. The pipeline runs **end-to-end without user checkpoints**; the audit scripts are the gate.

## Why this pipeline exists (failure modes it closes)

Naive generation from a source fabricates plausible numbers (substituting conventional values for the author's), drops qualifier-level content (caveats, corrective heuristics, disambiguations — the material that doesn't survive "what is this chapter about?"), names a taxonomy without defining its members, cites out-of-scope material with wrong attributions, buries the reading experience under its own verification apparatus, and produces "audit theater" — a coverage checklist that confidently verifies wrong numbers while the concept map renders as an unreadable label pile. Every stage below targets one of these.

---

## Pipeline

### Stage 0 — Extract the scope

- Read the source with the right tool (consult the file-reading / pdf-reading skills; `pdftotext -layout` for PDFs). **Never work from memory or partial retrieval of the source** — extract the full text to a working file.
- Locate the exact line range of the scope via structural markers (chapter headings, section numbers). Record the range; every later stage slices by it.
- State on line 1 of the working notes: **domain + epistemic mode(s)** — empirical / mathematical / procedural (a scope can mix modes; classify per concept later).
- Content outside the range is forbidden. If a concept is developed elsewhere in the source, it may be *named* and marked `[developed outside scope]` — never pulled in, never silently cited under an in-scope location.

### Stage 1 — Inventory (the ground truth)

Read the entire scope end to end and write `inventory.md` in the working directory. Six categories, **every item with its source line number**:

- **A. Named items** — concepts, metrics, methods, theorems, models, heuristics, using the source's own name for each (keep the author's coinages verbatim, in quotes).
- **B. Every quantitative commitment** — threshold, range, count, %, unit, sample size, period, hyperparameter, dataset, baseline — with the quantity it belongs to, its direction, and the source's **hedging verbatim**. "≥1.0 acceptable, ≥1.5 ideal" is NOT "≥1.5 required".
- **C. Worked examples, derivations, ablations** — with their actual figures, end to end.
- **D. Every figure, table, and algorithm block** — plus what *structure* each one shows, and whether its underlying data is printed in the source (this decides what can be recreated vs. what needs a stand-in).
- **E. Every assumption, hypothesis, limitation, drawback, failure condition** — including ones the author raises and then dismisses.
- **F. Every disambiguation** — "often confused with", "not the same as", "here this term means", and any place the author distinguishes two similar formulas or terms.

Rules:
- **Enumeration expansion.** When the source names a list, taxonomy, acronym, or typology, the inventory records **every member as a sub-item under the parent A-item** (a4.1, a4.2, …), each with the source's definition or characterization of that member and its line number. A named enumeration whose members the source defines is not one item — it is one parent plus N sub-items, and each sub-item is under the same coverage contract. Rendering the member names without the source's definition of each member is an omission.
- If the source **contradicts itself** (text says one threshold, a table says another), record **both values with both locations**. The artifact will show both; never resolve it silently.
- The inventory is a coverage contract: every item (including enumeration sub-items) must land in the artifact, and the artifact's coverage section maps each item to its anchor.
- Watch specifically for the qualifier layer — the content summarization loses first: caveats with their named diagnostic and named alternative; corrective heuristics that adjust a nominal number to reality; derived quantities (especially any the author calls most important); second-order relations (how X varies with Y).

### Stage 2 — Interaction design

Classify each inventory item by its structural type and assign a rendering from the **three-tier rendering budget** — read `references/interaction-patterns.md` for the full per-mode tables and mandatory component specs. The tiers:

> **Interactive** — granted only where manipulating something teaches a relation, a distribution, or a procedure that a static form would flatten. **Static visual** — a hand-rolled SVG diagram for content whose structure is relational but fixed: taxonomies, pipelines, timelines, part–whole, contrast pairs, annotated formulas. Structure a reader would sketch in the margin gets *drawn*, not written. **Prose / static table** — everything else. Never add interaction without pedagogic payoff; never leave sketchable structure as a wall of text.

Mandatory components in every artifact (specs in the reference file):
1. **Hero: the Question** — open with the problem the scope answers, never a definition; then "why the obvious answer fails".
2. **Clickable concept dependency map** — nodes = inventory-A items, edges = depends/feeds, breaking-condition branches visually distinct; every node links to its card. **Above ~25 nodes, one map is not a reading aid**: build a units-level overview map plus linked per-unit sub-maps (spec in reference).
3. **Concept cards, tiered.** *Full card* for every load-bearing concept (≥2 dependency edges, owns a threshold, or anchors an argument unit) — fields per the reference spec, with all fields the source is silent on **collapsed into a single closing line**, never rendered as labeled empty rows. *Compact card* (Definition · one distinguishing fact · Depends/Feeds footer) for every other A-item. Completeness is enforced by the coverage section and the audit — the card is a reading surface, not the completeness instrument.
4. **Predict-before-reveal** for at least one counterintuitive relation.
5. **Self-test** — questions answerable only with a threshold, hypothesis, or breaking condition.
6. **Flat coverage inventory section** — all items (including enumeration sub-items), plain list, each with an anchor link and source line ref. This is what makes omission visible in an interactive artifact whose content otherwise hides behind tabs.

Steppers carry an invariant: **every stepper over an iterating or moving structure ships with a persistent synoptic overview** — all iterations/windows/passes drawn at once, with the stepper driving a highlight on the overview, never replacing the view. Interaction may zoom; it must never delete the gestalt.

Size rule (single-artifact constraint): as scope grows, **cut interactivity, never content**. Live simulations are the most expensive component — cap them (≈1 per argument unit) and downgrade lower-value interactions first (interactive → static visual → prose), always tier by tier.

### Stage 3 — Build (data-first)

- **Read the frontend-design skill** before writing UI code. Follow any visual direction the user has specified exactly; otherwise a clean, single-accent, white-background scheme suits study material.
- Single HTML file. **All content lives in one data object (`SRC`) at the top of the script; the UI renders only from it.** Numeric entries carry their source line refs. This makes the audit scriptable and content fixes one-line edits.
- **Provenance placement.** Source line refs are *machine-facing*, and live in exactly three visible places: the `SRC` data layer, the flat coverage section, and quiz / predict-before-reveal answers. Reading prose carries **no inline line refs** — with one exception: source-internal contradictions, where the two locations *are* the content. A concept card shows at most one ref, in its footer. The audit reads refs from the data layer; it never needed them displayed.
- Simulations/recomputations must be **seeded with the source's own data** (printed trade lists, table rows, example values). Where the source's figure data is not printed, use the nearest printed dataset as a stand-in and label it.
- Every implementation decision the source does not specify gets a visible `[implementation choice]` block in the UI. Any statement supplied from general knowledge (avoid these) gets `[not in source]`.
- Body language: English by default; honor an explicit user preference otherwise.

### Stage 4 — Text audit (mechanical, blocking)

Copy `scripts/audit_template.py` into the working directory, customize its claim list from the Stage-1 inventory, and run it. It checks three layers:

1. **Artifact → source**: every number/name in the artifact's data layer greps back to the scope slice.
2. **Source → artifact** (reverse completeness): every inventory-B number, every row of reproduced tables, **and a definition fragment for every enumeration sub-item** appears in the artifact.
3. **Structure**: mandatory components present (map, per-concept cards, linkage footers, coverage section, labels).

Any FAIL → fix the artifact (or mark `[not in source]` if genuinely absent) and **re-run until clean**. Never present the artifact with a failing audit. Never substitute "I re-read it and it looks right" for the script. Beware the classic audit bug: slicing the source by a `find()` that hits the table of contents — slice by the Stage-0 line range.

### Stage 4b — Visual audit (mechanical, blocking)

The text audit cannot see a broken layout: a label pile passes every grep. Run `scripts/visual_audit.js` against the artifact (requires `npm install jsdom`; it executes the artifact's scripts headlessly, so it sees JS-generated SVG). It checks every inline SVG for:

- **text–text collisions** (estimated bounding boxes overlapping),
- **edge–label collisions** (`<line>` segments crossing text boxes),
- **overflow** (text outside the viewBox).

Any FAIL → fix the layout — increase spacing, reroute edges, or apply the map scalability rule (split into overview + sub-maps) — and re-run until clean. The script's geometry is an approximation (glyph-width estimate; transformed elements skipped); a clean run is necessary, not sufficient — still glance at the rendered artifact. Both audits must be clean before delivery.

### Stage 5 — Deliver

- Copy the artifact to the outputs directory and present it with `present_files`.
- The summary must state: both audit results (text n/n checks; visual clean), every `[implementation choice]` made, every source-internal inconsistency found, and anything marked `[not in source]`. These disclosures are part of the deliverable — the user verifies the artifact against them.

---

## Auto-fail conditions

Definition-first opening · a threshold stated without its direction or hedging · a source number rounded or replaced by a conventional/industry value · an invented number (including intermediate counts where the source gives only endpoints) · citation outside the scope range, or in-scope citation attached to out-of-scope content · a source table paraphrased or sampled instead of reproduced in full · a second-order relation flattened to two values · **a named enumeration rendered as bare member names where the source defines the members** · a full concept card with no breaking condition and no `[not in source]` marker · **silent fields rendered as labeled empty rows instead of one collapsed line** · **a stepper over an iterating structure with no persistent synoptic overview** · **inline source line refs scattered through reading prose** · content reachable only through interaction with no entry in the flat coverage section · a coverage section that lists an item the artifact does not actually contain (audit theater) · reporting completion with either audit failing or unrun.
