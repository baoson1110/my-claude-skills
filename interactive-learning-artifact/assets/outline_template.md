# outline.md — Stage 2 (write it BEFORE any prose)

## Chapter

**Reader's use (lens):** <e.g. "build a quant trading system" — or "none": no Áp dụng blocks>
**Language:** <e.g. Vietnamese, English terms kept, tooltip at first use>
**Running metaphor:** <one image used across the chapter, e.g. "a disciplined bettor"> — where it helps: <units>
**Opening map:** v4.3-density (~1240 wide); parts as columns titled by their questions; taxonomies member by member; flow; labelled cross-part threads. No answers to any predict.
**Recap map:** same layout, answers filled in (list the answer label for each node).
**TERMS (binding, English):** every field term used as a name, everyday ones included → the Vietnamese renderings that must not be used as names (risk ↛ rủi ro, leverage ↛ đòn bẩy, theory-driven ↛ lý thuyết…).
**Parts:** Part 1 = units …, Part 2 = units …

## Part N — <the part's question>   (§x–§y)

**Part map:** <what it shows; must not answer a predict>
**Key concepts** (end of part, visible; written LAST from the shipped body): 3–8 binding names → 1–2 self-contained sentences each.
**Unit summaries** ("Tóm lại", last block of each unit, written LAST): 2–4 self-contained bullets per unit that answer its question; may state that unit's predict answer, never a later unit's.

### Unit N — §<section number> <heading verbatim>   (lines A–B)

**Question:** <the unit's question, in the reader's words>

**Predict** (or `none — no counterintuitive core`):
- question with its premises: <…>
- options: <a> / <b> / <c>
- tempting wrong option and why a sensible reader picks it: <…>
- where the answer lands in the book voice: <body paragraph k>; exact number (if any) in: <supplement id>

**Ideas** (each line = the first sentence of one paragraph, plain assertion, teaching order — concrete case first):
1. <concrete scene / example>                      [explain: a3]
2. <idea>                                          [deep: a4, b7]   why: <decision or failure mode>
3. <umbrella sentence>                             [explain: a5, a5.1, a5.2, a5.3]  form: list
   - a5.1 <member>  - a5.2 <member>  - a5.3 <member>
4. <idea>                                          [mention: b9]
5. <breaking condition>                            [explain: e2]    form: callout
   …

**Figures / widgets** (full spec each — what is drawn, axes, controls, what the reader should *see* that prose cannot show; book-voice or supplement):
- W<k> (book voice): <…>
- W<k> (supplement readouts: <…>)

**Supplement blocks** (only where a deep item needs more than the body; one home per idea across the chapter):
- s<N>-a · Đào sâu · kind: toán | mô phỏng | nguồn | ý kiến · hangs off idea <k> · adds: <…> · verify by: <code / named source / labelled opinion>
- s<N>-b · Áp dụng · kind: ý kiến · hangs off idea <k> · adds: <…> · conditions: <when it holds>

**Skip → reference** (coverage only, one line each with reason; never E/F, never a number of a deep/explain item):
- a11 <item> — <reason>

**Hedges in this unit** (inventory H → HEDGES in audit.py): <"many are quite simple" → "Nhiều …">

**Check before writing:**
- every inventory item of this unit is in exactly one tier
- every deep item has a why that names a decision or a failure mode
- the predict passes the three conditions, and nothing above it (overview, part map, heading) states its answer
- every ↔ has a table or picture; every quantitative relation has a sketch or widget
- named enumerations: count matches the umbrella; no member as a separate idea line
- after Stage 2b (critic): every argument answered under COLD_READ["critic"]
