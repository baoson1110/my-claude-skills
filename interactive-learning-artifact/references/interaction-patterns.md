# Interaction Patterns Reference

Consulted at Stage 2. Three parts: (1) the three-tier rendering budget — which structural types earn which rendering, per epistemic mode; (2) specs for the mandatory components; (3) design notes.

## 1. Rendering budget — three tiers

Every inventory item is assigned one of three tiers:

1. **Interactive** — granted only where manipulating something teaches a relation, a distribution, or a procedure that a static form would flatten.
2. **Static visual** — a hand-rolled SVG diagram for content whose structure is *relational but fixed*: things connected, ordered, nested, or arranged in space or time. The test: *would a reader sketch this in the margin?* If yes, draw it — a taxonomy tree, a pipeline, a timeline, an annotated formula — even with zero interactivity. Fidelity rules apply to diagrams identically: only source content on the canvas, `[not in source]` on anything supplied.
3. **Prose / static table** — content that survives intact as a sentence or a table.

Never add interaction without pedagogic payoff; never leave sketchable structure as a wall of text. The old failure was one-sided ("decoration"); the equal-and-opposite failure is a text-only artifact that reads like an annotated index.

### Empirical mode (experimental sciences, finance, ML results, economics data)

| Structural type | Tier | Rendering |
|---|---|---|
| X varies with Y (second-order relation) | interactive | Slider or selector driving a live curve; mark the source's discussed points on it; axes labeled with units |
| Distribution / spread / uncertainty | interactive | Re-runnable simulation showing the envelope (percentile band) plus sample paths — never just the summary statistic |
| Worked numeric example | interactive | Live recomputation: user changes an input, sees the source's arithmetic replay; defaults = the source's exact values |
| Threshold / parameter value | prose | Static, with direction and hedging verbatim |
| Comparison table, printed results table | table | Reproduced in full — no sampled rows |
| Trend/claim about direction only | prose | A sentence |

### Mathematical mode (theorems, proofs, formal models)

| Structural type | Tier | Rendering |
|---|---|---|
| Theorem with hypotheses | interactive | Hypothesis toggles: switch one off → show the counterexample or what breaks (from the source if given, else `[not in source]` and omit) |
| Proof / derivation | interactive | Stepper: one inference per step, with the hypothesis used at that step highlighted — plus the synoptic overview required of all steppers (see §2) |
| Formula with several interacting symbols | static visual | Annotated formula: the expression drawn large with callout lines from each symbol to its definition, domain, units |
| Quantifier structure / domain of validity | prose | Static, notation never translated |
| Parametrized family / bound | interactive | Slider over the parameter's meaningful range showing the bound tighten/loosen |
| Definition | prose | Static; if the source contrasts it with a nearby notion, a contrast table (see F items) |

### Procedural mode (algorithms, workflows, protocols)

| Structural type | Tier | Rendering |
|---|---|---|
| Multi-step procedure with decisions | interactive | Stepper with explicit decision gates: the numeric/logical rule at each branch shown at the moment of branching — plus the synoptic overview required of all steppers (see §2) |
| Pipeline / lifecycle / sequence of stages | static visual | Flow diagram: stages as boxes in order, with each stage's input/output on the arrows |
| Invariant that must hold | interactive | Violation-spotting quiz: present a scenario, user identifies which invariant broke |
| Alternative path (when the main method's precondition fails) | interactive or static visual | Its own block, wired to the failing gate — never a footnote |
| I/O contract per step | prose | Static, per step |

### Cross-mode

| Structural type | Tier | Rendering |
|---|---|---|
| Named enumeration / taxonomy with defined members | static visual | Tree or labeled grid: every member drawn with the source's definition of that member attached — never a bare list of names (see enumeration expansion rule, Stage 1) |
| Temporal/spatial arrangement (windows over a timeline, regions of a space, nested ranges) | static visual | Positional diagram showing all elements at once in their true arrangement |
| Conflated pair (inventory F) | table + interactive | Contrast table (dimension \| A \| B, ≥3 dimensions) + one quiz item on the error the confusion causes |
| Counterintuitive magnitude or relation | interactive | **Predict-before-reveal** (see spec below) |
| Corrective heuristic (adjusts a nominal number) | interactive | Tiny input widget applying the correction to a user-supplied value, with the source's own example as default |
| Source-internal contradiction | prose | Both values, both locations, visibly flagged — never resolved silently |

## 2. Mandatory component specs

### Concept dependency map
- SVG, every node an `<a href="#anchor">` to its concept card.
- Edges = "output feeds into"; a **breaking-condition branch** (what to do when a precondition fails) is a visually distinct edge (color + dash) with a label naming the failed condition.
- Derived quantities sit one level deeper than their inputs — position encodes derivation.
- **Scalability rule: above ~25 nodes, a single map stops being a reading aid and becomes wall art.** Build instead: (a) a units-level overview map — one node per argument unit, edges = which unit's output the next unit consumes — and (b) one sub-map per unit containing that unit's A-items, each linked from the overview. Every A-item appears in exactly one sub-map; cross-unit edges are drawn as labeled stubs ("→ Unit 4") on both sides.
- Labels must be collision-free and inside the viewBox — enforced mechanically by the Stage-4b visual audit, not by eyeballing.
- A short prose "reading of the graph" paragraph follows each map.

### Concept cards — two tiers

**Classification.** A concept is *load-bearing* if it has ≥2 dependency-map edges, owns a threshold or validity condition, or anchors an argument unit. Load-bearing → full card. Everything else → compact card. (Enumeration members render inside their parent's card or taxonomy diagram, not as separate cards.)

**Full card** — fields, in order, populated *only where the source has content*:
1. **Definition** — the source's own framing; author coinages verbatim in quotes.
2. **Terminology / Disambiguation** — if an F item attaches to this concept.
3. **Mechanism** — causal chain or proof idea, not the outcome.
4. **Formalization** — every symbol defined with domain and units.
5. **Validity conditions / Thresholds** — the source's numbers with hedging intact.
6. **Assumptions** — what must hold.
7. **Breaking condition** — degradation regime + diagnostic (empirical) / counterexample from dropping a hypothesis (mathematical) / violated invariant (procedural). Where the source names a diagnostic test or an alternative method, both are named here.
8. **Trade-off** — what adopting it costs.
9. Footer line: `Depends on: … | Feeds: … · [one source ref]` — must match the map's edges exactly.

**Silent-field rule:** every field the source is silent on collapses into a *single* closing line — `Source is silent on: formalization, trade-off [not in source]` — never a sequence of labeled empty rows. Breaking condition keeps its special status: if absent from the source it must be named in that line (a full card may not simply omit it).

**Compact card** — three lines: Definition (source's framing) · the one fact that distinguishes it (its threshold, its role, or its disambiguation — whichever the source gives) · `Depends on / Feeds` footer. No other field labels appear.

The *section* around a card still opens WHY-first (what breaks without this → the naive approach → the concept as the response); "Definition" is a field inside the card, not the opening move.

### Steppers — the overview + step invariant
Every stepper over an iterating or moving structure (windows sliding over data, passes over a dataset, rounds of a protocol, inductive steps) ships with a **persistent synoptic diagram**: all iterations drawn at once in their true arrangement (e.g., all five windows on one timeline, overlaps visible), with the stepper driving a *highlight* on that diagram. The step detail panel supplements the overview; it never replaces it. Rationale: a stepper atomizes — the reader sees each step and never the shape of the whole. Interaction may zoom; it must never delete the gestalt.

### Predict-before-reveal
A question with 2–4 tappable magnitude options, asked **before** the chart/number is shown; the reveal contains the source's answer, the source's data plotted (every point a printed number), and the source citation. Use for the scope's most counterintuitive relation at minimum.

### Self-test
3+ questions; each is only answerable by recalling a threshold, hypothesis, or breaking condition — never vocabulary recognition. Wrong options should be *plausible under the misconception the source warns about*. Reveal includes the source line ref.

### Flat coverage section
- `<details>` groups A–F, each item: ✓ · name · anchor link(s) · source line ref. Enumeration sub-items listed under their parent, each with its own anchor.
- Items with stand-ins or gaps carry their `[implementation choice]` / `[not in source]` note inline.
- This section is the anti-tab-blindness device: in an interactive artifact, hidden-and-missing look identical — the flat list is where a human can diff the artifact against the scope in one pass.

### Labels and provenance placement
- `[implementation choice]` — yellow callout block in the UI wherever the build made a decision the source doesn't specify (simulation seeds, tie-breaking, measurement conventions). State the choice concretely.
- `[not in source]` — inline marker for any statement not traceable to the scope. The correct number of these is small but non-zero; zero usually means fabrication went unlabeled.
- **Provenance placement:** source line refs appear in exactly three visible places — the `SRC` data layer, the flat coverage section, and quiz/predict reveals. Reading prose carries no inline refs (exception: source-internal contradictions, where the locations are the content). One ref per card maximum, in the footer. The audit consumes refs from the data layer; displaying them buys no verification and costs readability.

## 3. Design notes

- Data-first: one `SRC` object holds all content; components render from it. A content fix is a one-line data edit, and the audit script reads claims straight from it.
- Simulations: implement exactly the source's described procedure (sample sizes, replacement, horizons, units); seed with the source's printed data. If the artifact's results are compared to the source's printed results, show them side by side and explain any gap honestly (usually: partial seed data) — the gap itself often teaches an assumption.
- Performance: keep simulation loops in plain JS arrays; a few hundred thousand draws is fine. Store a capped number of paths (~400) for envelope rendering.
- No external network dependencies unless necessary; hand-rolled SVG charts are enough and keep the file self-contained.
- Layout for the visual audit: compute SVG element positions in JS and set them as plain `x`/`y`/`x1`… attributes (not CSS transforms) — the Stage-4b checker reads attributes, and transformed elements are skipped, i.e. unverified.
