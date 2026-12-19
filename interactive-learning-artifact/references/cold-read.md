# Cold read — Stage 4c

The third gate, and the only one that is not code. Runs after Stage 4 (text) and
Stage 4b (visual) are both clean, before delivery. Blocking.

**v5: four readers.** Pass C (critic) runs at Stage 2b on the outline, before any prose. Pass A, Pass B and the supplement check run on the built artifact.

**Two passes, asking two different questions.** Pass A reads one unit at a time
and asks whether each paragraph works. Pass B reads the whole body in order and
asks whether the artifact holds together. They are not the same question at two
zoom levels, and neither substitutes for the other.

## Why it exists

Stage 4 and 4b decide things that are **decidable**: does this number appear in
the source slice, do these two labels overlap, is every inventory item accounted
for. They are the right tool for that and they should not be weakened.

Neither can answer the questions that actually decide whether the artifact
teaches: *does this paragraph stand on its own? does this content want a picture?
do these two statements contradict each other?* Those need judgement. Before this
stage existed, the pipeline pretended the scripts covered them — the prose WARN
on paragraph length was the vestige — and the result was a long, complete
paragraph split at the nearest sentence boundary, leaving an opener made only of
generalities with its concrete case stranded below. Every script passed.

**The rule this stage encodes, for future maintenance: encode the question, not
the symptom.** A list of trigger words or a fixed threshold catches the one
instance you just saw, misses every rephrasing of it, and grows forever. If the
thing you want to catch needs reading to recognise, it belongs here.

## Building the input

```
python3 scripts/extract_units.py artifact.html --out coldread/
```

Writes `coldread/u1.txt … uN.txt` (pass A) and `coldread/ALL.txt` (pass B).

**A cold reader must see everything a reader sees.** An earlier version of the
extractor pulled only `<p id>`, figure captions and the key-terms box, and
silently dropped every widget — the predict-before-reveal, the self-test, the
interactive panels. Content living only in a widget then looked *absent* to the
reader, which produced a confident, entirely false finding that a concept had
never been introduced. The script now carries paragraphs, captions, key-terms
boxes, widgets, callouts, tables, and the text-form devices (ledes, `.idea`
blocks with their lists and contrast tables, pull quotes, takeaway boxes), and
it exits non-zero if it can see reader-facing text it failed to capture. If you
add a new surface to the artifact, add it to `SURFACES` in the script. A list
appears in the extract as its topic sentence followed by `• item` lines, so the
reader can judge its form as well as its content.

---

## Pass A — one unit at a time

**One subagent per unit.** Not one pass over the whole body — a single reader
across hundreds of paragraphs skims, and skimming is the failure this pass exists
to catch.

**The reader gets that unit's text and nothing else.** No source, no inventory,
no outline, no other unit, no explanation from you. That isolation is the whole
mechanism: the defects here are invisible to the writer, who knows what they
meant, and obvious to a reader who does not. A reviewer holding the source will
silently repair the gaps from context and report the unit clean.

### The prompt

Calibration matters more than wording. A reader told only "you know nothing"
flags every noun and returns thirty findings, which is how this stage becomes a
rubber stamp. Three constraints keep it useful: name the audience, cap the
output, and say what is deliberate apparatus.

> You are reading one unit of a study artifact, cold. You have not read the book
> it is based on and you have nothing else to go on. Answer only from the text
> below.
>
> You are smart and numerate but new to this field. Flag a term only if you could
> not follow the sentence without it.
>
> **Other units come before this one.** Do not flag a term merely because this
> unit does not explain it — it was very likely explained earlier. Another reader
> checks that separately.
>
> Blocks labelled "ngoài sách" (Đào sâu, Áp dụng) are deliberate supplements by
> the teacher; read them like the rest. A predict at the top of a unit is meant
> to be answered by the text below it. Each part ends with a "Key takeaways"
> block that recalls the units above it, so an answer inside one is not a spoiler
> for that part. Naming the author
> is allowed when it marks his opinion, his advice or his coinage ("tác giả cho
> rằng…", "tác giả gọi…"); flag only sentences that talk about the book instead of
> stating a claim ("Chương này nói về…", "Lấy lại ví dụ ở đầu chương"). English
> technical terms inside Vietnamese prose are deliberate.
>
> For **each paragraph**: `id`; `about` — quote the words **in the first
> sentence** that name what concrete thing is being discussed, or `NONE`; `new` —
> in one sentence, what does this paragraph tell you that the paragraphs before
> it did not, or `NOTHING_NEW`; `local_order` — a term that is both *used* and
> *explained* in this unit, but explained after it is used.
>
> For **the unit as a whole**: `wants_a_picture` — relations you would grasp
> faster or more reliably from a picture than from the sentences (an ordering or
> scale, a mechanism in steps, a quantity varying with another, a set of named
> positions); for each, which paragraph and whether a figure near it already
> shows it. Judge by reading, not by looking for particular words, and leave out
> anything a single sentence already makes clear. `form` — passages whose *shape*
> fights the reader: a run of three or more parallel items you had to untangle
> from one sentence and would rather scan as a list; a warning or breaking
> condition typeset exactly like the sentence before it; and the reverse — a
> list whose items are fragments or that should have stayed a paragraph, a table that hides the *why*, a caption that re-teaches instead of saying how to read the figure, a callout
> or quote that says again what the paragraph above just said. For each, the
> paragraph id and the form you would want. `voice` — sentences that talk
> *about* the source instead of stating the claim; sentences you had to read twice
> (quote them); a sentence carrying more than one inserted clause; a second
> metaphor competing with the chapter's running one; a figure of speech that
> leaves you guessing what concrete thing or consequence it means (quote it and
> say what you had to guess). `predict` — is the answer
> to the unit's predict stated anywhere above the predict, and does the body below
> actually answer it in unlabelled text (not only inside a "ngoài sách" block)? `answers` — after reading only this unit, what question does
> it answer?
>
> **At most 8 findings for the whole unit**, ranked by how much each would
> actually stop a reader. More than 8 means you are reporting preferences.
>
> Return JSON. Do not soften a finding you are unsure about.

---

## Pass B — the whole body, in order

**One subagent for the artifact** (or one per part, if the body is too large for
a careful single read). It gets `ALL.txt`: the hero question, then every unit in reading order with its coordinate and stated question.

It is told explicitly that pass A already did the paragraph-level work and that
repeating it is out of scope. Everything it looks for is invisible from inside a
single unit.

### The prompt

> You are the SECOND reader. Another reader has already gone through each unit in
> isolation and reported paragraph-level problems. **Do not repeat that work.** Do
> not report anything that can be seen inside a single unit.
>
> You are here for what only becomes visible reading the whole thing in order:
>
> - `first_use` — a term, acronym or coined phrase used somewhere before it is
>   explained, across the artifact as a whole. Give the id where it is first used
>   and the id where it is finally explained. A term explained in an earlier unit
>   and reused later is CORRECT and must not be reported.
> - `sense_shift` — one name used with two different meanings in different
>   places. Quote both uses. This is the inverse of drift and it is more
>   dangerous, because nothing looks wrong locally.
> - `contradictions` — two statements anywhere that cannot both be true, or that
>   point at the same thing and disagree. Look especially at numbers, counts,
>   chapter and section pointers, and claims about what something is called.
> - `drift` — one thing given two or more names in different places.
> - `arc` — a unit that assumes something a later unit explains; a unit whose
>   stated question its content does not answer; an order that fights the reader.
> - `redundancy` — the same idea stated on several surfaces (summary, body,
>   caption, supplement, another unit). In v5 an idea has one place to be taught
>   and one place to be recalled (the part's Key takeaways block); a third surface
>   that adds nothing new is a finding. Quote every surface.
> - `voice_boundary` — a claim in unlabelled (book-voice) text that sounds like
>   it comes from outside the book, or a supplement block that only repeats the
>   book.
> - `keys` — a "Tóm lại" bullet or a key-concept line that says something the
>   text above it does not: a new fact or number, a stronger or weaker hedge, a
>   different name, a later unit's answer; or a summary that does not answer its
>   unit's question. Quote the bullet and the body sentence.
>
> **At most 10 findings**, ranked. You are smart and numerate but new to this
> field. Provenance marks and line refs are apparatus, not defects.
>
> Return JSON with `type`, `what`, `where` (ids), `quote`, `confidence`.

---

## Reading the results

| signal | what it usually means |
|---|---|
| A · `about: NONE` | the opener is a generality; the concrete case is probably in the next paragraph, or missing |
| A · `new: NOTHING_NEW` | the paragraph restates its neighbours — cut it, or it is a recap the Voice rules forbid |
| A · `local_order` | a term glossed after its own first use inside one unit |
| A · `wants_a_picture`, no figure | the Stage-2 picture test was answered against an inventory item and never re-asked against the written prose |
| A · `voice`, figure of speech | an idiom carried over from the source word for word; unpack it into the concrete consequence (SKILL.md → Unpack the author's figures of speech) |
| A · `form` | the Form test (SKILL.md → Writing) was skipped for that idea, or over-applied: a semicolon-run that wanted a list, a warning that wanted a callout — or a list of fragments, a lede that previews instead of concluding, a sentence said twice on one screen |
| B · `sense_shift`, `contradictions` | **the highest-value findings this stage produces.** A reader going through finished prose with no source to defer to catches clashes a Stage-1 inventory missed, precisely because it cannot look the right answer up |
| B · `drift` | the source called one thing by two names and the prose carried both through faithfully; fidelity is right, the reader needs a bridging clause |
| B · `first_use` | reading order is broken across units — the only pass that can see this |

`about: NONE` is not automatically a defect — an opener can legitimately be a
definition or a transition. It is a prompt to look.

## Answering findings

Every finding gets an outcome in `COLD_READ` in `audit.py`: one key per unit,
including clean ones, **plus a `"cross"` key for pass B**.

```python
COLD_READ = {
    "u1": [
        "u1-5 about=NONE: opener names no concrete strategy -> fixed: opener now "
        "leads with the longer-term trend/momentum case",
    ],
    "u2": "clean",
    "cross": [
        "sense_shift: 'factor' is a synonym for alpha model at u1-6 and a component "
        "of one at u8-14b -> fixed: u1-6 now flags the second sense",
        "redundancy: the premise is defined at u2-5 and again at u8-1 -> kept: two "
        "framings in two units, one as the empiricist's theory, one as the method",
    ],
}
```

`-> fixed:` means the artifact changed. `-> kept:` means it stays, and the reason
also goes into the delivery summary. `check_cold_read` fails if a unit has no
entry, if the `"cross"` key is absent, if a finding has no outcome, or if the
reason behind `-> kept:` is too thin. It never judges the finding itself.

## Fixing, without re-breaking

**Rewrite, never append.** A fix may not make the sentence it touches longer.
If the finding says something is missing, add a new short sentence or move the
idea into its own paragraph. Fixes that bolt a clause onto an existing sentence
("The rule is general rather than complete: the 3 percent cap… and the opening's
first use of a risk model, bound bets the alpha model does forecast") are how v4
produced its unreadable sentences: 75 fixes, almost all of them additions.

**Prefer deleting.** When a finding is about repetition or a surface that adds
nothing, the fix is to cut the weaker surface, not to reword it.


When a finding says a paragraph does too much, **do not split it at the nearest
sentence boundary to get under a number.** Decide which idea the paragraph is
about, keep that idea and the concrete thing that makes it real together in the
opening paragraph, and move the rest out.

When a finding reports a contradiction, the urge is to go and look up which side
is right. That lookup lands outside the scope slice, which Stage 0 forbids.
Record both sides from inside the scope and stop.

## What the trials showed

**Pass A**, on two units of an artifact whose text and visual audits were clean,
found an opening sentence still naming no concrete strategy in a paragraph that
had already been rewritten once to fix exactly that, and a term used in two
senses a few paragraphs apart. It also over-fired at ~35 findings per unit before
the cap, the audience calibration and the apparatus note were added — listing
"portfolio" and "cheap" as undefined terms, every sentence pair as a contrast,
and provenance line refs as voice defects. An uncapped cold read is worse than
none: nobody reads a list that long, and a list nobody reads gets rubber-stamped.

**Pass B**, on the whole body of the same artifact, returned 10 findings with
**zero overlap** with pass A, of which 8 were real and 6 were structurally
invisible to a per-unit reader:

- `sense_shift` — "factor" as a synonym for *alpha model* in one unit and as an
  atomic component of one in two others, three units apart, each locally fine.
- `contradiction` — one horizon band described so that it read as a fifth
  category while the figure, the key-terms box and a later exhibit all said four.
- `contradiction` — a recap naming five of eight phenomena, three units after the
  eight were listed.
- `first_use` — a term used seven units before it is defined; neither the reader
  of the early unit nor the reader of the late one can see the problem alone.
- `drift` — one bet structure under three different names across a unit, its
  key-terms box and a later exhibit caption.

It cost about as much as two pass-A units, for the whole chapter.

It also found the extractor bug described above, by reporting that a concept was
missing when it was only missing *from the input*. Treat a pass-B finding of the
form "X is never explained anywhere" as a question about the extract first.

---

## Pass C — critic (Stage 2b, on the outline, before writing)

**One subagent**, given `outline.md` and the user's stated use. No source, no
inventory. Its job is the counterweight to "everything is important".

> You are reviewing the plan for a lesson, not the lesson. The reader's goal is:
> <user's stated use>. Every item is tagged deep / explain / mention / skip, and
> every deep item carries a one-line reason.
>
> For **every deep item**, argue the strongest case for downgrading it to
> explain: is the stated reason a real decision or failure mode the reader will
> face, or a generic "it is important"? Would an explanation in the body be
> enough without a deep-dive or apply block? For **every explain item**, argue
> whether a single sentence (mention) would do. For each planned supplement
> block, say whether it adds something the book voice does not already give, and
> whether its claim can be verified as planned (maths by code, a named source,
> a labelled opinion).
>
> Also flag the reverse: an item tagged mention or skip that is in fact a
> decision or a failure mode for this reader.
>
> Each part's "Key takeaways" plan sits after that part's units, so it may name
> that part's predict answers. Flag it only if it names a later part's answer or
> a fact that is not in that part's idea lines.
>
> Return JSON: `item`, `current_tier`, `proposed_tier`, `argument`. No cap, but
> every argument must name the decision or failure mode at stake, or its absence.

The planner answers each one: `-> kept: <why>`, `-> downgraded: <to what>` or
`-> upgraded: <to what>`, recorded under the `"critic"` key of `COLD_READ`.

## Supplement check (on the built artifact)

**One subagent** gets every `.supp` block and `.rd-supp` readout (from
`ALL.txt`), the widgets' code for any simulation, and nothing from the source.

> Each block below is a teacher's addition to a lesson, labelled with its kind:
> toán (maths), mô phỏng (simulation), nguồn (reference), ý kiến (opinion).
> For each claim: maths — re-derive it and say whether it is right; simulation —
> read the code and say whether it shows what the text says it shows; reference
> — say whether you are confident the named work exists and says this; opinion
> — is it labelled as opinion and does it state when it holds? Flag any claim
> presented as fact that is really opinion, and any correction of the author
> that is itself wrong. At most 10 findings, ranked by how much a reader acting
> on the claim would lose.

Findings go under the `"supp"` key of `COLD_READ`.
