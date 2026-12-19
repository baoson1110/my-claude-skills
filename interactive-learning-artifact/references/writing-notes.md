# Writing notes — background, not a checklist

This is the long form of the Writing section of SKILL.md, kept from the earlier version of the skill. Consult it when a cold-read finding needs a precedent (how a story unit is framed, how a callout is de-duplicated, what density of devices worked in the ITBB ch 3 retrofit). It is not required reading before a build, and nothing here is a gate unless SKILL.md or the audit says so.

## Voice (earlier version)

Two registers. Both are plain English: the reader is smart but new to the field.

### Body — the narrative register

The body of each unit is written **from the Stage-2 outline, not from the source text**. Rules:

- **One paragraph, one idea, stated in the first sentence.** The first sentence is a plain assertion a reader could underline as "the point". A named enumeration is *one* idea — its umbrella sentence plus every member — never one idea per member. The sentences after it explain *why* or *how*, then the paragraph ends.
- **Length follows the idea, not a target.** One idea, its opening assertion, and the support that idea actually needs — typically 3–5 sentences, up to 7 when every extra sentence supports the opener rather than starting a second idea. Sentences ≤ ~25 words. The audit prints the length distribution as telemetry and fails only at the outer bound (a paragraph over 160 words, a sentence over 60). There is deliberately no warning band in between: whether a paragraph holds one idea is Stage 4c's question, and a warning on length reads as an instruction to split.
- **Never split a paragraph to move a number.** If a paragraph is doing too much, restructure it: decide which idea it is about, keep that idea and the concrete thing that makes it real together in the opening paragraph, and move the rest out. A paragraph whose first sentence is a generalisation and whose supporting sentences are all also generalisations is the signature of a split done for a number.
- **Plain English, freely rewritten.** Do not follow the author's sentence structure or word order. Use the simplest word that is exact. Industry terms stay and are **bolded at first use**, glossed in plain words in the same or next sentence — they are what the reader is here to learn. Reading order binds: a term is explained before the top-to-bottom reader meets it.
- **Coherent, not choppy.** Paragraphs are short *and* connected: each follows from the previous because the outline put them in that order, and a half-sentence of transition says how ("That trade-off is why…", "The same problem appears in…"). Do not add recaps, forward references, or "in other words" restatements as a matter of routine — use one only where a reader would otherwise lose the thread. Delete any sentence that adds no insight.
- **Stories are told as stories, but framed by the idea.** Open with one sentence saying *why this story is here* ("Axcom shows trend following can compound for decades — and what selling early costs"), then narrate in sequence, numbers verbatim, split into 2–3 paragraphs by idea, not by year. Never flatten a story into fact-rows; never let it run as one 200-word block.
- **Paraphrase; quote rarely.** A verbatim quote only for the author's coinages or wording that is itself the point; at most one short quote per paragraph, most paragraphs none. No meta-commentary voice ("the chapter records…", "the source asserts…", "the author notes…") — state the claim. Two exceptions: source-internal contradictions, and `[not in source]` / `[developed outside scope]` marks. This is enforced by the cold read's `voice` question, not by a phrase list.
- **Anchored paragraphs are entry points.** Every inventory item's teaching paragraph carries an HTML `id`; map nodes and the coverage list link there. Because every paragraph opens with its point, landing mid-unit is never landing mid-thought.

Why the rewrite freedom is safe: plain-language paraphrase is *translation*, not addition. Adding a fact, example, or analogy the source does not contain still needs a `[not in source]` marker — so **no invented analogies** (lemonade stands, rubber bands); use only the author's own.

### Form — the body is not paragraphs only

"One paragraph, one idea" fixes what a paragraph *contains*. It says nothing about what *shape* the support takes, and a body where every idea's support is running prose reads like a novel. The reader needs a few places to land: what the unit concludes, which items are parallel, which sentence is the warning, which sentence is the one to remember. One test, asked per idea, mirroring the picture test:

> *Would the reader take this in faster, or more correctly, in a form other than running prose?* If clearly yes, change the form. If not, it stays a paragraph — most do.

The relations already marked in the Stage-2 outline usually answer it, which is why no keyword rule is needed: `⊃` with three or more parallel members → topic sentence, then a list; `↔` on two or more criteria, with no diagram of the same contrast beside it → topic sentence, then a small contrast table; `!` on a core idea → the breaking condition pulled out as a red callout after its paragraph; a procedure of `→` → numbered steps; the author's coinage, or the one sentence a unit turns on → a pull quote. Two forms every unit gets regardless: a **lede** (one or two sentences right under the unit's question, answering it in plain words, no numbers) and a **takeaway box** at the end of the body (2–4 full sentences the reader can carry away, before the key-terms box). Markup and CSS: `references/interaction-patterns.md` → "Text-form devices".

**An enumeration is never split.** The umbrella ("'Trend' can be specified in at least three incompatible ways") and every member live in one `div.idea`: a topic sentence and a list, or — when each member needs a paragraph — the umbrella followed directly by a run of run-in-head paragraphs. Stranding the third member in the next paragraph under its own topic sentence leaves the reader counting two where the text promised three. `check_enumerations` blocks it.

Guardrails, because the opposite failure is the flashcard: a list never stands alone — the idea's topic sentence comes first as a `<p>`, the list supports it, and the outer wrapper carries the paragraph's `id`; every bullet is a complete sentence, never a fragment; no nesting; the paragraph after a list still connects to it. Run-in heads (a 2–4-word bold lead) only on a run of three or more sibling paragraphs that each treat one member of a set, never on an isolated paragraph, and the sentence after the head still states the point. **Never say a sentence twice on the same screen**: a sentence moved into a callout or pull quote leaves the paragraph it came from (the exception is a pull quote of the paragraph's own topic sentence — then drop the pull quote, the paragraph needs it). Density is governed by the one-color rule: roughly one callout and one pull quote per unit; if every unit has three, none of them marks anything. A unit that ends up with most of its paragraphs turned into lists is being summarized — stop and restructure. The reference retrofit came out at about 85 % paragraphs untouched, 8 lists and 5 tables across 13 units, one callout and one pull quote per unit.

### Bounded surfaces — the reference register

Key-terms review entries (2–3 connected sentences, ~45 words), map storyline steps (≤ 25 words), quiz questions and reveals, diagram labels and captions. Terse, self-contained, connected sentences — never labeled field rows ("Definition: … Mechanism: …").

---

