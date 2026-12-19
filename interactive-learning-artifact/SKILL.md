---
name: interactive-learning-artifact
description: "Build an interactive HTML lesson from a chapter, section, or paper of an attached source (book PDF, lecture notes, article), in any domain. Use whenever the user asks for an interactive learning experience, a study artifact, \"learn/teach me chapter X from this book\", or \"make materials from this chapter\". The artifact is a teacher using the book as the syllabus: the book's content retold in plain, spoken language that goes from a concrete scene to the idea, interactive widgets that let the reader manipulate the mechanism, and clearly labelled supplement blocks that go deeper than the book where the reader's work needs it. The book-voice layer is audited to say nothing wrong (every number traced to a source sentence, every hedge at the right strength); completeness lives in a reference layer."
---

# Interactive Learning Artifact (v6 — teacher mode + unit summaries)

v6 = v5.2 with one change: the collapsed "Tóm tắt nhanh" at the top of each part is replaced by (1) a visible **"Tóm lại" summary at the end of every unit** that answers the unit's question, (2) a **Key concepts** block at the end of every part, and (3) a generated review page (`#keys-all`) that lists, part by part, the concepts and every unit question with its summary.

Turn a bounded scope of a source (a chapter, a section, a paper) into **one** interactive HTML lesson.

## What success looks like

The reader is smart, new to the field, and studying in order to **use** the material (the user states the use; for this user: building a quant trading system). After the lesson they should be able to:

1. **Understand** why each idea works and when it fails, well enough to apply it to a case the book does not describe;
2. **Decide** — for every choice the material implies (method A or B, which parameter, which risk), know the trade-off;
3. **See the structure** — the parts, the members of every taxonomy, what contrasts with what.

Length is not the enemy; **repetition is**. A lesson may be longer than the chapter when the length is depth on something that matters. It may not say the same thing on several surfaces.

## The two voices

The artifact speaks in two clearly separated voices.

- **Book voice** (default, unlabelled): what the book says, retold for understanding. Audited to be **not wrong**: every number traces to a source sentence, every hedge keeps its strength, nothing the author did not say is put in the author's mouth.
- **Supplement** (labelled "ngoài sách" / "beyond the book"): what a teacher adds. Two block types:
  - **Đào sâu / Deep dive** — mechanism, maths, assumptions, failure modes the book skips.
  - **Áp dụng / Apply** — the lens of the user's stated use (here "Áp dụng khi build system"): which option to choose when, what breaks in practice. Off when the user states no use.

Supplement blocks are **block-level only**, never mixed into a book-voice sentence. Each one hangs off a specific book idea (no free-floating mini-course), and carries a **kind** label and a one-line **why** (see Depth triage). If a supplement disagrees with the author, it says so plainly ("Sách nói X; chính xác hơn là Y, vì…") — never a silent correction.

Supplement claims are verified by kind:

| kind label | what it is | how it is verified |
|---|---|---|
| `toán` / maths | a formula, derivation, worked number | derived in the block; checked by running code; a widget that computes it must agree |
| `mô phỏng` / simulation | a seeded simulation illustrating a mechanism | seed fixed; what it shows was checked by running it (not assumed) |
| `nguồn` / reference | an established fact from the field | name a source you are certain exists (author, title, year); no padding |
| `ý kiến` / opinion | practitioner judgment | labelled as opinion, with the conditions under which it holds |
| `code` | the source's code listing (snippet), rewritten | saved under `verify/snippets/`, run by a test script; the block shows that same file |

**Code listings in the source** (snippets, listings) are never transcribed, and never only named. Each one gets a `code` block right after the book-voice paragraph that describes it, with the code collapsed in `details.deep`. The rewrite keeps the source's public API (function names, parameter names and order, output columns) so the body and the book line up, and writes the body from the description for current library versions. Every defect of the printed version (undefined names, removed APIs, wrong arguments) is fixed and named in the block's text. Inline code that is not a function in the source may be wrapped in one; the name is an implementation choice and goes in Notes. Code that depends on infrastructure from another chapter (e.g. a multiprocessing engine) runs single-threaded and says so. One file per snippet under `verify/snippets/`; the test script and the HTML both read those files, so the displayed code is the tested code. A later snippet that extends an earlier one shows its full final version and marks the new lines.

A mechanism the author asserts but does not explain may be explained in a supplement; label it as the teacher's explanation, and keep the author's own argument in the book voice.

## Language and register

- **Language** is a parameter. Default: the source's language. For this user: **Vietnamese prose, English terms.** Every term of the field stays in English as its name — the everyday ones too (risk, leverage, volatility, exposure, hedge) and every term the book names or defines (theory-driven, empirical, dispersion, penalty function, made-to-order factor). Never a Vietnamese translation as the name (*not* "rủi ro", "đòn bẩy", "mô hình lý thuyết", "thực nghiệm"). Vietnamese explains: a plain gloss at first use, by tooltip (`.term[data-tip]`) or in the sentence. The planner lists these terms in the outline's binding-names table (`TERMS` in the audit).
- **Talk like a teacher sitting next to the reader.** Go **concrete scene → intuition → name → formula**: "12 cổ phiếu hôm qua cùng giảm 2%, hôm nay mỗi con một hướng — ngày nào nguy hiểm hơn?" before "cross-sectional standard deviation".
- **One sentence, one idea.** At most one inserted clause (parenthesis, dash, semicolon) per sentence. A sentence a reader must read twice is a defect, however accurate. Not an essay competition: everyday words, ordinary syntax.
- **One running metaphor per chapter**, chosen at Stage 2 and reused wherever it helps (ITBB ch 4: "a disciplined bettor"). No one-off metaphors stacked on each other.
- **Explain, don't re-tell.** The book's text is raw material. Read the section, close it, write from the outline, reopen only to check facts. Quote only the author's coinages or wording that is itself the point.
- **Unpack the author's figures of speech.** An idiom or image from the source ("aiming too high", "the tip of the iceberg") is never carried over word for word. Write the concrete consequence it stands for: what happens, to what, in which situation. Bad: "có lúc ta nhắm quá cao (τ ≫ σ)". Good: "lúc thị trường yên τ quá xa so với σ (τ ≫ σ) nên barrier hiếm khi bị chạm". The cold read asks for this (`voice`).
- **State the claim, not where it comes from.** Write "Volatility đo độ bất định", not "Theo chú thích của tác giả, volatility…"; never "Sách gọi…", "Tác giả mời ta…", "Lấy lại ví dụ ở đầu chương", "Câu này đặt cạnh một câu ở đầu chương". Attribute to the author only where attribution carries information: the author's own opinion or coinage ("tác giả không tin luật này"), or a place where a supplement disagrees. In the ch 4 v5 run every writer's first draft did this dozens of times; reread your draft for it before handing in.
- **One name per thing, everywhere.** The names the overview and part maps use are binding for the body, summaries and supplements ("giữ rủi ro cố định", not "ổn định" three units later). A term is explained (tooltip or sentence) at its first use in the artifact *and* before any later use in the same unit.
- **Hedges keep their strength** in plain words: *many* ≠ *phần lớn/most*; *may* ≠ *will*; *significantly* ≠ *slightly*; *one advantage* / *at least one reason* ≠ the only one; *many … etc.* ≠ a closed count; *seems* / *likely* / *can* are not dropped; the author's stance (*I am afraid*, *I believe*) stays the author's, not a stated fact. This is where paraphrase drifts most; it is audited (`HEDGES`).

## The shape of the lesson

```
hero question
chapter overview      question map: wide (~1240 px, scrolls on phones), parts as columns, every taxonomy member by member, labelled cross-part threads — questions, no answers — clickable
part opener ×P        heading + question · part map (figure)
  unit ×U             h2: question + source coordinate (§x.y verbatim heading)
    predict           FIRST block of the unit (when the unit has a counterintuitive core)
    body              book voice: paragraphs, lists, tables, widgets — in reading order
    back-reference    one line closing the predict ("Quay lại câu hỏi đầu bài: …")
    supp.deep ×n      Đào sâu · ngoài sách
    supp.apply ×n     Áp dụng · ngoài sách
    unit summary      aside.usum, LAST block of the unit: "Tóm lại", 2–4 self-contained bullets answering the unit's question
  key concepts        aside.keys after the part's last unit: Key concepts (term → 1–2 sentences)
recap map             <section id="recap">: the same map with the answers filled in
review page           <section id="keys-all">: per part, its key concepts, then every unit question with its summary — generated by scripts/collect_keys.py, never hand-written
reference layer       Notes (line refs, schematic notes, corrections, tensions) · coverage
```

What is **not** in the lesson, on purpose: a lede that answers the unit's question; a v4-style takeaway box that re-teaches (the v6 unit summary is a recall surface, see below); a per-unit key-terms box (terms are tooltips); a self-test at the end; map storylines that narrate the diagram again. Each of those re-states the body and was the main source of repetition in v4.

- **One place to learn an idea, one place to recall it.** The body (prose + its widget) teaches; the unit's **Tóm lại** summary recalls it, and the part's **Key concepts** recall the names. `#keys-all` is a generated copy of both, not another surface. Nothing else restates it. The predict question asks, it does not explain.
- **Review surfaces** (written last from the shipped body — never from the outline):
  - **Self-contained, not telegraphic.** The reader opens these weeks later, without the unit in their head. Every line must make sense on its own: complete sentences with a subject and a verb, the thing being talked about named in the sentence, the reason given when it is the point. No note-style fragments, no chains of clauses joined by semicolons, no pronoun or "thiểu số / nhóm này" whose referent is elsewhere. Bad: `data-driven → Dùng kỹ thuật phân tích dữ liệu thay cho lý thuyết; thiểu số đang lớn dần.` Good: `data-driven → Cách xây alpha model bắt đầu từ dữ liệu: thuật toán tự tìm pattern thay vì quant đặt giả thuyết trước. Hiện chỉ một thiểu số quant làm theo cách này, nhưng nhóm này đang lớn dần.`
  - **Unit summary** (`aside.usum`, "Tóm lại", the unit's last block, after its supplements): **2–4 bullets that together answer the unit's question** (the h2 question), each 1–2 sentences, ≤ 45 words. Include the predict's answer, the decision and its trade-off, the breaking condition or warning. Read alone, the question plus its bullets must be a usable answer.
  - **Key concepts** (`aside.keys`, after the part's last unit): 3–8 terms the part introduces, each `term → 1–2 sentences` (≤ 40 words), binding name, same meaning as the body's gloss. Not every tooltip: only the names a reader needs to recall the part.
  - **No new facts.** Every bullet restates the body; it may reuse a body sentence verbatim. A number appears only if it is in the body verbatim and carries no source tension; a hedge keeps its strength. A bullet from a supplement block is marked `<span class="ns">ngoài sách</span>` (at most one per unit).
  - A unit summary sits after its unit's predict, so it may state that answer; it sits above later units, so it may not state theirs (PREDICT_GUARDS reads it).
  - The hero links to `#keys-all` ("Ôn nhanh").
- **Predicts beat skimming.** Answers are recalled only after the units that teach them (the unit summary, the recap map); the overview and part maps show questions and taxonomies, never the answer to a predict. **Two maps:** the opening map is as rich as v4.3's (`assets/examples/overview_structure.png`) minus the answers; the recap map at the end repeats it with every answer arrow and verdict, so the chapter's structure is learned twice — once as questions, once as conclusions.
- **Predict design** — three conditions, all required:
  1. answerable by everyday intuition, without the unit's jargon;
  2. at least one wrong option a sensible reader would pick for an identifiable reason;
  3. the answer is **in the book voice below it** — the direction and the reason, in unlabelled body text; a supplement may add the exact number or the mechanism the book does not give, but the book voice must answer the question on its own. **Never above it** (not in the overview, a part map, an earlier unit's body) and never revealed on click — the click only records the choice. If the book itself gives no answer, the question is a supplement question: put it inside the supplement block, not at the top of the unit.
  Use 1 predict per unit with a counterintuitive core; skip units without one.
- **Widgets and text share the work.** The reader looks at the widget first and reads the text when it is not enough, so both must be present, with different jobs: the widget **shows** the mechanism; the **caption** says how to read it (≤ 2 sentences, no re-teaching); the **body** says why, when it breaks, and what follows. A widget illustrating a book idea sits in the body; readouts that come from supplement maths are tinted and labelled "ngoài sách".
- **Pictures earn their place.** A structure → diagram; a contrast on several criteria → table or small multiples; a quantitative relation → a widget the reader can move. `references/interaction-patterns.md` has the test.
- **Audit apparatus stays out of the reading path.** Line refs, "schematic", implementation choices and source ambiguities go in Notes. A source tension the reader must know gets one plain sentence in the body.

The voice exemplar is `assets/examples/s4.1_pilot_v5.html` (ITBB §4.1). Read it before writing. Its `details.sum` predates v6: units now end with `aside.usum` and parts with `aside.keys`, and `references/build.md` is authoritative for structure.

## Depth triage

Every inventory item gets one of four tiers, decided by the planner against the user's stated use:

| tier | when | where it goes |
|---|---|---|
| **deep** | it is a **decision** the user will make, or it has a **failure mode** that costs money/correctness, or **intuition gets it wrong** | body + a Đào sâu and/or Áp dụng block |
| **explain** | a foundation concept the deep items need | body, taught properly |
| **mention** | true and useful, does not change any decision | one sentence in the body, or a tooltip |
| **skip** | anecdote, history, a third example of the same point | reference layer (coverage), with a reason |

- **No cap on deep-dives.** Each deep item needs a one-line **why** naming the decision or the failure mode ("chọn giữa hard limit và penalty cho từng giới hạn"; "hiểu sai thì leverage sai đúng lúc thị trường biến động"). "Important concept" is not a reason. The why is shown on the supplement block.
- **Never skip** a failure condition or assumption (inventory E) or a disambiguation/contradiction (F), and never a number of a deep or explain item.
- A **critic** argues every deep item down to explain before writing (Stage 2b). A deep item that survives may keep a block — or none, when the body explanation is enough. One block may serve several deep items in a unit.
- **A block exists only when it adds what the body cannot carry.** One home per idea across the artifact: a formula, a method (EWMA), a practice rule (fractional Kelly) is taught in one block and referred to elsewhere by link.
- **Weight telemetry.** Supplement words / book-voice words is reported by the audit. The approved §4.1 pilot runs at ~0.8 and ch 4 v5 at 0.75: depth is welcome. Above ~1.0 the supplement outweighs the book and the lesson starts to read as a second book layered on the first — the critic and the cold read should then ask which blocks a reader would skip. A signal, not a gate.

## Conventions (decided in the ch 4 v5 run)

- **Unit header**: `<span class="sec">§x.y Heading</span><br>Question`. Display the heading in title case; record the printed form (e.g. CAPITALS) in Notes. A unit without a section number (a chapter opening) uses the chapter title as its coordinate.
- **Part header**: `<span class="sec">Phần N · §x</span><br>Part question`.
- **Epigraph**: under the part heading, never before a unit's predict.
- **Single-unit part**: the part map is optional (it sits right above the only predict and must not answer it); its key concepts may have 1–3 entries.
- **Tooltip gloss** of a term the book names but never defines (CDS, credit spread) is a teacher's gloss: fine, but it does not count as the book's definition for L2.
- **Palette and type (v5.2)**: the v4.3 house theme — Fraunces headings, Source Serif 4 body, Inter for labels and figures. **Đào sâu** = slate tinted panel; **Áp dụng** = green outline on white; predict = blue. Slate and the green outline mean "beyond the book" and nothing else. **Tóm lại / Key concepts** = neutral card with a dark top rule (book voice recalled, not beyond the book). Use `assets/run-shell/shell.css` as is.
- **Multi-writer builds**: `references/orchestration.md`.

## Pipeline

Runs end to end without user checkpoints. Three gates block delivery: text audit, visual audit, cold read.

### Stage 0 — Extract the scope
Extract the full text to a working file: `pdftotext -layout` if installed, otherwise `~/.local/share/ila-tools/venv/bin/python <skill>/scripts/extract_pdf.py book.pdf source.txt`; reuse an existing extraction if one exists. Locate the scope's line range by structural markers (a `find()` on the chapter title usually hits the table of contents — check). Include the scope's endnotes. Book-voice content outside the range is forbidden; a supplement may use general knowledge, labelled.

### Stage 1 — Inventory (the ground truth)
Read the whole scope and write `inventory.md`, every item with its source line:
- **A. Named items** — concepts, methods, heuristics (coinages verbatim), tagged *concept* or *fact*. Expand every named enumeration into members with their definitions and the umbrella sentence.
- **B. Quantitative commitments** — numbers, thresholds, ranges, with direction and the hedge verbatim.
- **C. Worked examples and derivations.**
- **D. Figures, tables, formulas** — what each shows, whether its data is printed.
- **E. Assumptions, limitations, failure conditions.**
- **F. Disambiguations and source-internal contradictions** (both sides, both locations; never resolved silently).
- **H. Hedges** — every claim whose strength is carried by a word (many, most, usually, may, significantly, little justification, one/at least one, seems, likely, I am afraid…), verbatim. These feed `HEDGES` in the audit.
Record section headings verbatim with line ranges.

### Stage 2 — Plan (before any prose)
Write `outline.md` from `assets/outline_template.md`:
1. **Chapter-level**: the running **metaphor**; the **lens** (the user's use, or none); the overview diagram spec; the part grouping.
2. **Per unit**: the question; the predict (question, options, why the wrong option is tempting, where the answer lands); the ideas, one line each as plain assertions in teaching order (concrete case first); every item's **tier** and, for deep items, the **why**; the supplement blocks planned (kind, what it adds, how it will be verified); the form of each idea (prose, list, table, widget) and a full spec for every figure (what is drawn, axes, what the reader should *see* that prose cannot show).
3. **Coverage**: every inventory item in exactly one tier; skipped items with a reason.

### Stage 2b — Critic (blocking, before writing)
One fresh subagent gets `outline.md` and the user's stated use, nothing else, and argues **every deep item down to explain** and every explain item down to mention where it can. The planner answers each argument: `-> kept: <why>` or `-> downgraded`. This is cheaper than cutting written prose, and it is the counterweight to "everything is important". Prompt in `references/cold-read.md` → Pass C.

### Stage 3 — Write and build
Write unit by unit (a separate writer subagent per part keeps planning and writing apart): **read** the section, **close** it, **write** from the outline in the book voice, then **check** numbers, names and hedge strength against the source. Write supplement blocks from the outline's plan; run the code that verifies every `toán`/`mô phỏng` claim before the claim is written. Before handing in, reread the book voice for three defects the cold read otherwise has to catch: sentences about the source instead of the claim; a predict whose answer lives only in a supplement; the same point made twice in one unit.

Read `references/build.md` (markup contract, palette, KaTeX with fallback, svgkit) and `references/interaction-patterns.md` (widgets, predicts, maps), then assemble one HTML file. With several writers, follow `references/orchestration.md` (shared shell, writer report schema, `scripts/assemble.py`). Each part's writer writes its unit summaries and key-concepts block **after** its units are final. Then run `python3 <skill>/scripts/collect_keys.py artifact.html` to build `#keys-all`; rerun it after every fix that touches a summary or keys block.

### Stage 4 — Text audit (mechanical, blocking)
Copy `scripts/audit_template.py`, fill its CUSTOMIZE blocks, run it. It checks:
- **L1** every book-voice number/claim traces to the scope slice; **L2** every deep/explain number and enumeration-member definition appears **in the book voice** (supplement and predict blocks are stripped first, so a supplement cannot stand in for book content); both sides of every contradiction appear;
- **HEDGES** every hedge from inventory H appears with its strength (artifact-side fragment you write after checking it);
- **PREDICT_GUARDS** no predict's answer (fragments of 3+ words) appears anywhere above the predict — its unit, an earlier unit, the overview, a part opener — outside a collapsed summary;
- **SUPP_VERIFY** every supplement block id has an entry stating its kind and how it was verified;
- **form**: no `p.lede`, `aside.takeaway`, key-terms box or self-test; every unit's first block after its heading is the predict (or the unit is listed in `NO_PREDICT`); every `.supp` has a tag, a kind and a why; captions ≤ 2 sentences; the same sentence never twice on one screen;
- **keys** (v6): every unit ends with one `aside.usum` (2–4 bullets, ≤ 2 sentences and ≤ 45 words each); one `aside.keys#keysN` per part after its last unit (3–8 concepts of ≤ 40 words); `#keys-all` holds an exact copy of every keys block and unit summary; summaries and keys are not book voice (L1/L2 cannot be satisfied by them);
- structure (overview diagram, part maps, coverage, notes), enumerations in one block, skipped items only in coverage, prose length outer bound (telemetry otherwise), cold read answered.
Transcription telemetry is meaningful only when the artifact is in the source's language; across languages it is reported as n/a.

### Stage 4b — Visual audit (mechanical, blocking) + look
`node scripts/visual_audit.js artifact.html` (needs `jsdom`): collisions, overflow, HTML inside SVG `<text>`, LaTeX without a renderer. Then `python3 scripts/screenshot.py artifact.html --out shots/` and **look** at light and dark, desktop and 375 px. If a tool is unavailable, say so in the summary; never skip a blocking gate silently.

**Tooling (installed on this machine).**
- Python with playwright + chromium + pillow + pymupdf: `PY=~/.local/share/ila-tools/venv/bin/python` — use it for `screenshot.py`, `extract_units.py`, `figure_stats.py`, `extract_pdf.py`.
- jsdom: `NODE_PATH=~/.local/share/ila-tools/node/node_modules node <skill>/scripts/visual_audit.js artifact.html`.
- `<skill>` = `~/.claude/skills/interactive-learning-artifact`. The audit template, `transcription.py` and `assemble.py` run with any python3.

### Stage 4c — Cold read (judgment, blocking)
Follow `references/cold-read.md`. Input from `scripts/extract_units.py`. **Pass A**: one fresh reader per part (or per unit for short scopes), that text only. **Pass B**: one reader for the whole body in order. Pass B also checks every unit summary and key-concepts block against the body above it: a bullet that adds a fact, changes a hedge or names a thing differently is a finding. **Supplement check**: one reader gets every supplement block and checks each claim against its kind (is the maths right, does the named source exist, is the opinion labelled and conditioned). Every finding gets `-> fixed:` or `-> kept: <reason>`.
**Fix by rewriting, never by appending.** A fix may not make the sentence it touches longer; if it must add, it adds a new sentence. Fixes that bolt clauses onto sentences are how v4's unreadable sentences were made.

### Stage 5 — Deliver
Present the artifact. The summary states: the three gate results; word counts **by voice** (book / supplement / predict / summary / notes) and the supplement/book ratio next to the source's word count (note that Vietnamese syllable counts run ~1.3–1.5× English words); every place the supplement corrects or goes beyond the author; every source-internal tension; tier counts per unit; what was not tested (dark mode, mobile) if anything.
Then: would the next session repeat a mistake from this build? If so, append a dated entry to `references/lessons.md` (rule after "→").

## Non-negotiables (each checked by a gate)

1. A book-voice number rounded, invented, stripped of its hedge, or cited from outside the scope (L1, L2, HEDGES).
2. A supplement claim in the book voice, or a supplement block without its label, kind and why (`check_form`, `SUPP_VERIFY`).
3. A predict answered anywhere above itself, or answered only inside a supplement (`PREDICT_GUARDS`, cold read).
4. A lede, per-unit takeaway box, key-terms box, self-test or v5 `details.sum` in the artifact; a unit without its summary, a part without its key-concepts block, or a summary/keys line that adds a fact the body does not state (`check_form`, cold read).
5. An inventory item in no tier; a skipped E/F item or a skipped number of a deep/explain item (`check_deferred`).
6. A named enumeration split across blocks or without its members' definitions (`check_enumerations`).
7. A source-internal contradiction resolved silently (`CONTRADICTIONS`).
8. A formula as ASCII where the source has notation, or without an offline fallback; HTML inside SVG `<text>`; overlapping or clipped labels (visual audit, screenshots).
9. A cold read or critic pass missing, or a finding left unanswered (`check_cold_read`).
10. Reporting completion with a gate failing or unrun.

`references/lessons.md` is the log of defects from earlier builds; skim its "→" lines before starting.
