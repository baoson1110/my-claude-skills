#!/usr/bin/env python3
"""
Audit template for interactive-learning-artifact v6 (Stage 4, teacher mode).

v6: check_keys -- one aside.keys per part at the part's end, #keys-all an exact copy;
keys blocks are not book voice and count as visible text for PREDICT_GUARDS.

v5: L1/L2/HEDGES read the BOOK VOICE only (supplement .supp blocks, .predict
blocks, .rd-supp readouts, Notes and coverage are stripped first). New gates:
HEDGES, PREDICT_GUARDS, SUPP_VERIFY; check_form fails on lede/takeaway/
key-terms/self-test and requires predict-first units and labelled supplements.

Copy into the working directory, fill the CUSTOMIZE blocks from the
Stage-1 inventory and the built artifact, and run:

    python3 audit.py

Exit code 0 = clean. Non-zero = artifact must be fixed and audit re-run.
Never present the artifact with a failing or unrun audit.

Three layers:
  L1 artifact -> source : every claim in the artifact traces to the scope slice
  L2 source -> artifact : every inventory-B number / reproduced-table cell
                          appears in the artifact (reverse completeness)
  L3 structure          : mandatory components and anchors exist in the
                          artifact —
                          including, per concept map, a numbered storyline
                          whose steps ship verbatim, respect the per-step
                          word budget, and mention every node of the map;
                          and, per registered cross-card construct, a gloss
                          or home-card link near every use (self-containment);
                          and every Stage-2 outline idea line opening an
                          anchored paragraph (check_outline); and every
                          DEFERRED item listed in the coverage section with a
                          reason and absent from the body (check_deferred); and
                          every named enumeration's umbrella + members inside
                          one idea block (check_enumerations)
  L4 prose              : paragraph/sentence length as TELEMETRY plus an outer
                          bound (FAIL). Everything between the telemetry and the
                          bound is a judgement, not a measurement, and belongs to
                          Stage 4c.
  L5 cold read          : every unit was cold-read by a reader with no source and
                          no outline, and every finding it returned has an
                          outcome (fixed, or kept with a reason)

Known pitfall this template avoids: slicing the source with .find() on a
chapter title, which usually hits the table of contents. Slice by the exact
line range recorded at Stage 0.

This script is Stage 4 (text). It cannot see layout defects; Stage 4b
(scripts/visual_audit.js) is a separate, equally blocking gate. It also cannot
see whether the prose reads -- Stage 4c (the cold read, references/cold-read.md)
is the third gate, and L5 here only checks that it ran and was answered.

Division of labour, and the reason for it: code decides what is DECIDABLE (does
this number appear in the source slice, do these two labels overlap, is every
inventory item accounted for). A reader decides what needs JUDGEMENT (does this
paragraph stand on its own, does this content want a picture). Encoding a
judgement as a keyword list or a threshold catches the one instance you just saw,
misses every rephrasing of it, and has to be maintained forever.
"""

import sys, unicodedata, re

# ---------------------------------------------------------------- CUSTOMIZE 1
SOURCE_TXT   = "source.txt"          # full pdftotext extraction
SCOPE_LINES  = (0, 0)                # (start_line_1indexed, end_line_inclusive) from Stage 0
ARTIFACT     = "artifact.html"
LANG_ARTIFACT = "vi"                 # language of the artifact body
LANG_SOURCE   = "en"                 # language of the source; transcription telemetry is n/a when they differ
WORD_SCALE    = 1.4                  # length bounds x this (Vietnamese syllables ~1.3-1.5x English words); 1.0 when same language
# ----------------------------------------------------------------------------

# ---------------------------------------------------------------- CUSTOMIZE 2
# L1: {label: (artifact_substring, source_substring)}
# When a narrative rewrite rewords a claim, update artifact_substring to the
# new wording; source_substring never changes (it is the verified side).
# artifact_substring: how the claim appears in the artifact's data layer/UI.
# source_substring : a verbatim fragment of the source sentence stating it.
# One entry per inventory-B item, per named method/diagnostic/alternative,
# and per hedged threshold (hedging phrase included in source_substring).
L1_CLAIMS = {
    # "runs-per-simulation": ("2,500", "2,500 runs"),
}

# L2: reverse completeness — values that MUST appear in the artifact
# (core and supporting tiers only; deferred items go in DEFERRED below)
# (every inventory-B number; every cell-value of tables reproduced in full;
# AND one definition fragment per enumeration sub-item — for every member of
# a named list/taxonomy/acronym, a short verbatim-ish fragment of the source's
# definition of that member, so bare member names cannot pass as coverage).
L2_MUST_APPEAR = [
    # "7811", ">0.10",
    # "trades in the direction of",   # e.g. definition fragment for member "stop and reverse"
]

# Source-internal contradictions found at Stage 1: both sides must be present.
CONTRADICTIONS = [
    # ("median-return", [">50", ">40"]),
]
# ----------------------------------------------------------------------------

# ---------------------------------------------------------------- CUSTOMIZE 3
# L3: structural anchors — extend with the artifact's concept-card ids.
L3_STRUCTURE = [
    'id="overview"',        # chapter overview (structure diagram)
    'id="coverage"',        # flat coverage section (reference layer: completeness)
    'id="notes"',           # notes appendix (line refs, schematic notes, corrections)
    'class="usum"',         # v6: "Tóm lại" at the end of each unit (check_keys)
    'class="keys"',         # v6: key concepts at the end of each part (check_keys)
    'id="keys-all"',        # v6: generated review page (collect_keys.py)
    'id="recap"',           # v5.2: recap map after the last unit (answers filled in)
    # one 'id="..."' per inventory anchor: the paragraph/span where each item
    # is taught (map nodes and the coverage list link to these)
]
# ----------------------------------------------------------------------------

# ---------------------------------------------------------------- CUSTOMIZE 4
# Map storylines — one entry per map (the overview and every sub-map).
#   nodes: one fragment per node on that map — the node's label, or the exact
#          short form the storyline uses to mention it (matched
#          case-insensitively). Every fragment must appear in the storyline
#          text: this is the full-node-coverage check.
#   steps: every storyline step VERBATIM as shipped in the artifact. Each
#          step is grepped back into the artifact (so pasted steps cannot
#          drift from shipped ones) and word-counted against the budget.
# v5: storylines are NOT required (they re-tell the map). Leave empty unless a map ships one.
STEP_WORD_BUDGET = 25
MAP_STORYLINES = {
    # "u1-what-counts-as-risk": {
    #     "nodes": ["risk management", "alpha", "definition", "long tech"],
    #     "steps": [
    #         "Two ideas meet at the top: risk management, and alpha — the return the strategy is deliberately chasing.",
    #         "Together they force the chapter's definition: risk is any exposure the alpha model is not trying to forecast.",
    #     ],
    # },
}
# ----------------------------------------------------------------------------

# ---------------------------------------------------------------- CUSTOMIZE 5
# Cross-card constructs — self-containment check. One entry per construct the
# build coins and reuses across cards ("the two daily questions", "the
# chapter's test"): phrase -> (home_card_anchor, [gloss fragments]).
# Every occurrence of the phrase in the artifact must have, within ~250 chars,
# either a link to the home card or one of the gloss fragments — so no card
# reads as a riddle unless another card is open.
# Leave empty ONLY if the scope truly coins no reused constructs — rare.
# If a phrase also occurs verbatim in the SRC data layer far from any gloss,
# narrow the phrase (e.g. include surrounding words) rather than dropping it.
CROSS_REFS = {
    # "two daily questions": ("#c-two-questions",
    #                         ["what to own, and how much",
    #                          "what to own, or how much"]),
}
# ----------------------------------------------------------------------------


# ---------------------------------------------------------------- CUSTOMIZE 6
# Stage-2 outline: paste every idea line of outline.md (per unit). Each must
# appear as the OPENING of an anchored paragraph in the artifact — i.e. within
# the first ~120 characters after some <p id="..."> (or <p ... id="...">).
# Rewording during the build is fine: update the line here to the shipped
# wording. Leaving this empty is a FAIL — no outline means prose was written
# from the source order.
OUTLINE_TOPICS = [
    # "Trend following wins when a move continues and loses when it reverses.",
]

# Deferred tier (Stage 2): items judged peripheral. Each must appear in the
# coverage section (id="coverage") with its reason, and must NOT appear in body
# prose. Key = how the item is named in the coverage line; value = the reason
# text as shipped. Never put E/F items or numbers of a core idea here — that is
# an auto-fail, and the reviewer will look at this list first.
DEFERRED = {
    # "Axcom founding year": "founding date, not used again",
}

# Named enumerations (inventory a4 -> a4.1, a4.2, ...): the umbrella sentence and
# ALL members must live in one idea block -- one <div class="idea"> (topic sentence
# + list), or the umbrella block followed directly by a contiguous run of run-in-head
# paragraphs (<b class="ri">). A member promoted to its own paragraph elsewhere is
# the split this check exists for ("three incompatible ways" with the third way
# stranded in the next paragraph). Fragments are artifact-side, matched
# case-insensitively: a phrase of the umbrella sentence, one phrase per member.
ENUMERATIONS = {
    # "trend-definitions": {"umbrella": "three incompatible ways",
    #                       "members": ["total return", "moving average", "breakout"]},
}

# ---------------------------------------------------------------- CUSTOMIZE 7
# Stage 4c cold read. ONE KEY PER UNIT plus a "cross" key for the whole-body
# pass B -- every unit in the artifact must appear,
# including the ones that came back clean, which is how the script knows the read
# actually covered the artifact rather than the two units you remembered.
# Value: "clean", or a list of findings, each ending in an outcome:
#     "<what the cold reader said> -> fixed: <what changed>"
#     "<what the cold reader said> -> kept: <why it stays>"
# Every "kept" must also appear in the delivery summary. The cold reader judges;
# this script only checks that each judgement was answered.
COLD_READ = {
    # "cross": [
    #     "sense_shift: 'factor' is a synonym for alpha model at u1-6 and a component "
    #     "of one at u8-14b -> fixed: u1-6 now flags the second sense",
    # ],
    # "u1": [
    #     "u1-5 about=NONE: opener names no concrete strategy -> fixed: opener now "
    #     "leads with the longer-term trend/momentum case",
    #     "relation: three-rung scale described in prose, no figure -> fixed: added "
    #     "the continuum diagram",
    # ],
    # "u2": "clean",
}
# ----------------------------------------------------------------------------

# ---------------------------------------------------------------- CUSTOMIZE 8 (v5)
# HEDGES: inventory-H items. label -> (source_fragment verbatim, artifact_fragment as
# shipped in the BOOK VOICE after you checked its strength). "many are quite simple"
# -> "Nhiều risk model" (not "Phần lớn"). Both sides are grepped.
HEDGES = {
    # "simple-models": ("many are quite simple", "Nhiều risk model làm việc này"),
}

# PREDICT_GUARDS: predict id -> fragments (3+ words each) that state its answer. None may
# appear anywhere above the predict -- its own unit, an earlier unit, a part opener, the
# overview. v6: the part key-takeaways blocks (aside.keys) are visible and ARE read.
PREDICT_GUARDS = {
    # "p2": ["càng ít rủi ro", "ít rủi ro hơn"],
}
# Units deliberately without a predict (no counterintuitive core).
NO_PREDICT = [
    # "u5",
]

# SUPP_VERIFY: every supplement block id (div.supp) -> "kind: how it was verified".
# kind is one of toán / mô phỏng / nguồn / ý kiến (or maths / simulation / reference / opinion).
SUPP_VERIFY = {
    # "s3-a": "toán: f* = p - q/b and g(f) checked by kelly_check.js (g(.1)/g(.2)=0.747)",
}
# TERMS (v5.2): English term -> Vietnamese renderings that must not be used as its name.
# Reported as WARN with counts (the reader-facing text, scripts/notes/coverage excluded);
# a rendering may be legitimate in another sense ("về lý thuyết") -- the cold read judges.
TERMS = {
    # "risk": ["rủi ro"], "leverage": ["đòn bẩy"], "theory-driven": ["dựa trên lý thuyết", "mô hình lý thuyết"],
}
# ----------------------------------------------------------------------------

# L4 prose. The numbers below are an OUTER BOUND only -- nobody defends a
# 170-word paragraph. The readable/unreadable judgement in between is Stage 4c's
# (the cold read's) job, because "is this paragraph doing too much" cannot be
# measured, only read. The audit prints the length distribution as telemetry;
# read it, do not chase it, and never split a paragraph to move a number.
PARA_FAIL_WORDS = 160
SENT_FAIL_WORDS = 60
# Telemetry reference points, printed but not enforced.
PARA_REPORT_WORDS = 110
SENT_REPORT_WORDS = 35
# ----------------------------------------------------------------------------


def norm(s: str) -> str:
    """Normalize unicode (PDF extractions mix hyphens/quotes variants)."""
    s = unicodedata.normalize("NFKC", s)
    return (s.replace("\u2010", "-").replace("\u2011", "-").replace("\u2012", "-")
             .replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
             .replace("\u2018", "'").replace("\u2019", "'")
             .replace("\u201c", '"').replace("\u201d", '"'))


def _strip_div_blocks(html: str, open_pat: str) -> str:
    """Remove every balanced <div ...> block whose opening tag matches open_pat."""
    import re
    out, i = [], 0
    pat = re.compile(open_pat, re.I)
    while True:
        m = pat.search(html, i)
        if not m:
            out.append(html[i:]); break
        out.append(html[i:m.start()])
        depth, j = 1, m.end()
        while depth and j < len(html):
            n = re.search(r"<div\b|</div>", html[j:], flags=re.I)
            if not n:
                j = len(html); break
            depth += 1 if n.group(0).lower().startswith("<div") else -1
            j += n.end()
        i = j
    return "".join(out)


def book_voice(art: str) -> str:
    """The artifact with every non-book surface removed: scripts, styles, supplement
    blocks, predicts, supplement readouts, notes and coverage. L1/L2/HEDGES read this."""
    import re
    b = re.sub(r"<script.*?</script>|<style.*?</style>", " ", art, flags=re.S | re.I)
    b = re.sub(r'<section[^>]*id="(?:coverage|notes|keys-all)".*?</section>', " ", b, flags=re.S | re.I)
    b = re.sub(r'<aside class="(?:keys|usum)".*?</aside>', " ", b, flags=re.S | re.I)   # v6: recall, not book voice
    for cls in (r'<div class="supp\b[^"]*"[^>]*>', r'<div class="predict\b[^"]*"[^>]*>', r'<div class="rd-supp\b[^"]*"[^>]*>'):
        b = _strip_div_blocks(b, cls)
    return b


def check_storylines(art: str, fails: list) -> int:
    """Per-map storyline checks. Returns the number of checks performed."""
    checks = 0
    if not MAP_STORYLINES:
        return 0          # v5: storylines are optional
    for map_id, sl in MAP_STORYLINES.items():
        steps = sl.get("steps", [])
        nodes = sl.get("nodes", [])
        if not steps:
            fails.append(f"L3 storyline {map_id}: no steps listed"); checks += 1
        if not nodes:
            fails.append(f"L3 storyline {map_id}: no nodes listed"); checks += 1
        tour = norm(" ".join(steps)).lower()
        for i, step in enumerate(steps, 1):
            checks += 2
            if norm(step) not in art:
                fails.append(f"L3 storyline {map_id} step {i}: not found verbatim in "
                             f"artifact (pasted step drifted from shipped step?)")
            n_words = len(step.split())
            if n_words > STEP_WORD_BUDGET:
                fails.append(f"L3 storyline {map_id} step {i}: {n_words} words "
                             f"(budget {STEP_WORD_BUDGET})")
        for frag in nodes:
            checks += 1
            if norm(frag).lower() not in tour:
                fails.append(f"L3 storyline {map_id}: node never mentioned in the "
                             f"storyline: {frag!r} (full node coverage is mandatory)")
    return checks


def check_crossrefs(art: str, fails: list) -> int:
    """Every use of a registered cross-card construct must ship with a nearby
    gloss or a link to its home card. Returns the number of checks performed."""
    checks = 0
    hay = art.lower()
    for phrase, (home, glosses) in CROSS_REFS.items():
        p = norm(phrase).lower()
        home_key = norm(home).lower().lstrip("#")
        gloss_keys = [norm(g).lower() for g in glosses]
        pos, seen = 0, 0
        while True:
            i = hay.find(p, pos)
            if i < 0:
                break
            seen += 1
            checks += 1
            window = hay[max(0, i - 250): i + len(p) + 250]
            if home_key not in window and not any(g in window for g in gloss_keys):
                fails.append(f"L3 crossref {phrase!r}: use #{seen} has neither a "
                             f"link to {home} nor an inline gloss nearby — the "
                             f"card does not survive being read alone")
            pos = i + len(p)
        if seen == 0:
            checks += 1
            fails.append(f"L3 crossref {phrase!r}: registered but never found in "
                         f"the artifact (stale registry entry?)")
    return checks


def _body_paragraphs(art: str):
    """Yield (id_or_None, plain_text) for every <p> outside script/style/coverage/data."""
    import re
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", art, flags=re.S | re.I)
    # drop the flat coverage section and any <details> (reference surfaces)
    body = re.sub(r'<section[^>]*id="coverage".*?</section>', "", body, flags=re.S | re.I)
    body = re.sub(r"<details.*?</details>", "", body, flags=re.S | re.I)
    body = re.sub(r'<section[^>]*id="keys-all".*?</section>|<aside class="(?:keys|usum)".*?</aside>', "", body, flags=re.S | re.I)
    # a <div class="idea" id=X> carries its paragraph id on the wrapper; the topic
    # sentence is the first <p> inside it -- give that <p> the id for anchoring checks
    body = re.sub(r'<div class="idea" id="([^"]+)">\s*<p>', r'<p id="\1">', body, flags=re.S)
    body = re.sub(r'<div class="idea" id="([^"]+)">\s*<blockquote class="pull">(.*?)</blockquote>',
                  r'<p id="\1">\2</p>', body, flags=re.S)
    # list items and takeaway bullets are body prose too (fragments are the cold read's call;
    # the outer length bound applies to them like any sentence)
    for m in re.finditer(r"<p\b([^>]*)>(.*?)</p>", body, flags=re.S | re.I):
        attrs, inner = m.group(1), m.group(2)
        idm = re.search(r'\bid="([^"]+)"', attrs)
        txt = re.sub(r"<[^>]+>", "", inner)
        txt = re.sub(r"\s+", " ", txt).strip()
        if txt:
            yield (idm.group(1) if idm else None, txt)


def check_outline(art: str, fails: list) -> int:
    """Every OUTLINE_TOPICS line opens an anchored paragraph."""
    checks = 0
    if not OUTLINE_TOPICS:
        fails.append("L3 outline: OUTLINE_TOPICS is empty -- no Stage-2 outline; "
                     "prose was written from the source order")
        return 1
    openings = [(pid, norm(__import__("html").unescape(txt))[:160].lower()) for pid, txt in _body_paragraphs(art) if pid]
    for line in OUTLINE_TOPICS:
        checks += 1
        key = norm(line).lower().rstrip(".").strip()
        # accept the first ~10 words of the line as the opening
        head = " ".join(key.split()[:10])
        if not any(op.startswith(head[:40]) or head in op for _, op in openings):
            fails.append(f"L3 outline: idea line does not open any anchored paragraph: {line!r}")
    return checks


def _idea_blocks(art: str):
    """Ordered body blocks: each balanced <div class="idea"> is one block; every other
    anchored <p id=...> is one block. Returns [(raw_html, plain_lower_text)]."""
    import re
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", art, flags=re.S | re.I)
    body = re.sub(r'<section[^>]*id="coverage".*?</section>', "", body, flags=re.S | re.I)
    blocks, i = [], 0
    pat = re.compile(r'<div class="idea"[^>]*>|<p\b[^>]*\bid="[^"]+"[^>]*>', re.I)
    while True:
        m = pat.search(body, i)
        if not m:
            break
        if m.group(0).lower().startswith("<div"):
            depth, j = 1, m.end()
            while depth and j < len(body):
                n = re.search(r"<div\b|</div>", body[j:], flags=re.I)
                if not n:
                    j = len(body); break
                depth += 1 if n.group(0).lower().startswith("<div") else -1
                j += n.end()
        else:
            e = body.find("</p>", m.end()); j = len(body) if e < 0 else e + 4
        raw = body[m.start():j]
        visible = re.sub(r"<details.*?</details>", " ", raw, flags=re.S | re.I)
        blocks.append((raw, norm(re.sub(r"<[^>]+>", " ", visible)).lower()))
        i = j
    return blocks


def check_enumerations(art: str, fails: list) -> int:
    """Umbrella + every member of a named enumeration in one idea block (see ENUMERATIONS)."""
    import re
    checks = 0
    blocks = _idea_blocks(art)
    for name, spec in ENUMERATIONS.items():
        checks += 1
        um = norm(spec["umbrella"]).lower()
        hits = [k for k, (_, t) in enumerate(blocks) if um in t]
        if not hits:
            fails.append(f"L3 enumeration {name}: umbrella sentence not found in any idea block: {spec['umbrella']!r}")
            continue
        k = hits[0]
        text = blocks[k][1]
        for raw, t in blocks[k + 1:]:          # contiguous run-in-head siblings count as the same idea
            if re.match(r'<p\b[^>]*>\s*<b class="ri">', raw):
                text += " " + t
            else:
                break
        missing = [mbr for mbr in spec["members"] if norm(mbr).lower() not in text]
        if missing:
            fails.append(f"L3 enumeration {name}: member(s) {missing} are not inside the idea block that "
                         f"opens with the umbrella -- keep the enumeration together (list, or run-in heads)")
    return checks


def check_overview(art: str, fails: list) -> int:
    """The chapter overview exists near the top and carries a structure diagram."""
    import re
    m = re.search(r'<section\b[^>]*\bid="overview"[^>]*>(.*?)</section>', art, flags=re.S)
    if not m:
        fails.append('L3 overview: no <section id="overview"> (big picture of the chapter on one screen)')
    elif "<svg" not in m.group(1) and "<canvas" not in m.group(1):
        fails.append("L3 overview: the overview has no structure diagram (svg)")
    return 1


def check_transcription(art: str, scope_text: str, warns: list) -> int:
    """Telemetry: how much of the body shadows the source sentence by sentence, in book order.
    A guideline signal for the writer and the cold read, never a hard gate."""
    import os, sys
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path[:0] = [os.path.join(here, "interactive-learning-artifact", "scripts"), here]
    try:
        from transcription import measure
    except ImportError:
        print("L4t transcription: scripts/transcription.py not found next to the skill -- skipped")
        return 0
    if LANG_ARTIFACT != LANG_SOURCE:
        print(f"L4t transcription: n/a (artifact {LANG_ARTIFACT}, source {LANG_SOURCE})")
        return 0
    r = measure(scope_text, art)
    print(f"L4t transcription: {r['body_matched']:.0%} of body sentences shadow a source sentence; "
          f"{r['src_covered']:.0%} of source sentences shadowed; book-order rho {r['order_rho']:.2f}; "
          f"quotation {r['quoted_word_share']:.0%} of body words, {r['long_quotes']} quotes of 9+ words")
    if r["quoted_word_share"] >= 0.05 or r["long_quotes"] >= 3:
        warns.append("transcription: the body leans on the author's wording (quotation) -- say it in the page's "
                     "own words; quote only coinages and wording that is itself the point")
    if r["body_matched"] >= 0.45 and r["order_rho"] >= 0.85:
        warns.append("transcription: about half the body shadows the source in book order -- rewrite the "
                     "affected units from the outline (closed-book), then re-run")
    return 1


def check_deferred(art: str, fails: list) -> int:
    """Deferred items: in coverage with reason, absent from body prose."""
    import re
    checks = 0
    m = re.search(r'<section[^>]*id="coverage".*?</section>', art, flags=re.S | re.I)
    cov = norm(re.sub(r"<[^>]+>", " ", m.group(0))).lower() if m else ""
    body = " ".join(t for _, t in _body_paragraphs(book_voice(art))).lower()   # v5: book voice only
    for item, reason in DEFERRED.items():
        checks += 1
        it, rs = norm(item).lower(), norm(reason).lower()
        if not cov:
            fails.append("L3 deferred: no <section id=\"coverage\"> found"); break
        if it not in cov:
            fails.append(f"L3 deferred: item not listed in coverage section: {item!r}")
        elif rs not in cov:
            fails.append(f"L3 deferred: item listed without its reason: {item!r} -> {reason!r}")
        if it in body:
            fails.append(f"L3 deferred: item marked deferred but appears in body prose: {item!r} "
                         f"(promote it to core/supporting or remove from DEFERRED)")
    if DEFERRED:
        print(f"L3 deferred: {len(DEFERRED)} item(s) deferred")
    return checks


def check_prose(art: str, fails: list, warns: list) -> int:
    """L4: outer bound (FAIL) plus a printed length distribution (telemetry).

    There is deliberately no WARN band. A WARN on paragraph length reads as an
    instruction to split, and splitting at the nearest sentence boundary is how a
    complete paragraph becomes a hollow opener followed by its own specifics.
    Whether a paragraph holds one idea is Stage 4c's question."""
    import re, statistics
    checks = 0
    paras = list(_body_paragraphs(art))
    for pid, txt in paras:
        checks += 1
        tag = f'<p id="{pid}">' if pid else "<p>"
        n = len(txt.split())
        if n > PARA_FAIL_WORDS * WORD_SCALE:
            fails.append(f"L4 prose: paragraph {n} words (> {PARA_FAIL_WORDS * WORD_SCALE:.0f}) {tag} {txt[:70]!r}...")
        for sent in re.split(r"(?<=[.!?])\s+", txt):
            w = len(sent.split())
            if w > SENT_FAIL_WORDS * WORD_SCALE:
                fails.append(f"L4 prose: sentence {w} words (> {SENT_FAIL_WORDS * WORD_SCALE:.0f}) {tag} {sent[:70]!r}...")
    if paras:
        plen = [len(t.split()) for _, t in paras]
        slen = [len(s.split()) for _, t in paras
                for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]
        print(f"L4 telemetry: {len(paras)} paragraphs, median {statistics.median(plen):.0f} words, "
              f"max {max(plen)}, {sum(1 for x in plen if x > PARA_REPORT_WORDS)} over {PARA_REPORT_WORDS}. "
              f"{len(slen)} sentences, median {statistics.median(slen):.0f} words, "
              f"max {max(slen)}, {sum(1 for x in slen if x > SENT_REPORT_WORDS)} over {SENT_REPORT_WORDS}.")
        print("L4 telemetry is reported, not enforced. Read it; the cold read judges.")
    return checks


def check_form(art: str, fails: list) -> int:
    """L4b (v5): the lesson shape. FAIL on the decidable defects:
    - any lede / takeaway box / key-terms box / self-test (v4 summary layers);
    - a unit whose first block after its <h2> is not its predict (unless in NO_PREDICT);
    - a supplement block without an id, a tag, a kind or a why;
    - a caption (p.cap) longer than two sentences;
    - the same sentence twice inside one unit;
    - a .pts list without its topic sentence inside the same .idea."""
    import re
    checks = 0
    def plain(h):
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()
    noscript = re.sub(r"<script.*?</script>|<style.*?</style>", " ", art, flags=re.S | re.I)
    for bad, what in ((r'<p class="lede"', "a lede"), (r'<aside class="takeaway"', "a takeaway box"),
                      (r'class="[^"]*\bkeyterms\b', "a key-terms box"), (r'id="selftest"', "a self-test"),
                      (r'<details class="sum"', 'a v5 "Tóm tắt nhanh" (v6 uses aside.keys at the part\'s end)')):
        checks += 1
        if re.search(bad, noscript):
            fails.append(f"L4b form: the artifact contains {what} -- v5 has one place to teach (body) and one to recall (the part's key takeaways)")
    units = re.findall(r'<section\b[^>]*\bid="(u\d+)"[^>]*>(.*?)</section>', noscript, flags=re.S)
    if not units:
        fails.append('L4b form: no <section class="unit" id="uN"> found'); return checks + 1
    for uid, body in units:
        checks += 1
        after = body.split("</h2>", 1)[1] if "</h2>" in body else body
        first = re.search(r"<(div|p|ul|ol|table|figure|section|details|aside|blockquote)\b[^>]*>", after)
        if uid not in NO_PREDICT and not (first and 'class="predict' in first.group(0)):
            fails.append(f"L4b form {uid}: first block after the heading is not the predict "
                         f"(found {first.group(0)[:50] if first else 'nothing'!r}); add it or list {uid} in NO_PREDICT")
        for m in re.finditer(r'<div class="supp (deep|apply)"([^>]*)>', body):
            checks += 1
            head = body[m.end():m.end() + 900]
            if 'id="' not in m.group(2):
                fails.append(f"L4b form {uid}: a supp.{m.group(1)} block has no id (needed for SUPP_VERIFY)")
            for need in ('class="tag"', 'class="kind"', 'class="why"'):
                if need not in head:
                    fails.append(f"L4b form {uid}: supp.{m.group(1)} block lacks {need}")
        for m in re.finditer(r'<p class="cap">(.*?)</p>', body, flags=re.S):
            checks += 1
            n = len([x for x in re.split(r"(?<=[.!?])\s+", plain(m.group(1))) if x.strip()])
            if n > 2:
                fails.append(f"L4b form {uid}: caption of {n} sentences (> 2): {plain(m.group(1))[:70]!r}")
        nosum = re.sub(r'<aside class="usum".*?</aside>', " ", body, flags=re.S)   # v6: a summary may reuse a body sentence
        sents = [x.strip().lower() for x in re.split(r"(?<=[.!?])\s+", plain(nosum)) if len(x.split()) >= 8]
        seen = set()
        for x in sents:
            checks += 1
            if x in seen:
                fails.append(f"L4b form {uid}: the same sentence twice in one unit: {x[:70]!r}")
            seen.add(x)
        for m in re.finditer(r'<(?:ul|ol) class="pts">', body):
            checks += 1
            before = body[:m.start()].rstrip()
            if not re.search(r'<div class="idea" id="[^"]+">\s*<p>(?:(?!</p>).)*</p>\s*$', before, flags=re.S):
                fails.append(f"L4b form {uid}: list at offset {m.start()} has no topic sentence <p> directly before it inside a .idea")
    n_supp = len(re.findall(r'<div class="supp ', noscript))
    print(f"L4b form: {len(units)} unit(s), {sum(1 for u, _ in units if u not in NO_PREDICT)} with predict, "
          f"{n_supp} supplement block(s)")
    return checks


def check_keys(art: str, fails: list) -> int:
    """v6 review surfaces.
    - every unit ends with exactly one aside.usum ("Tóm lại"): 2-4 bullets (1-4 if it is the
      only unit of its part), each <= 2 sentences and <= 45 words;
    - aside.keys#keysN (Key concepts) for every section#partN, after the part's last unit and
      before the next part opener; 3-8 concepts (1-3 in a single-unit part), dd <= 40 words;
    - #keys-all holds an exact copy of every keys block and every unit summary, in order.
    Whether a bullet adds a fact or fails to answer the question is the cold read's call."""
    import re
    checks = 0
    def plain(h):
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()
    def sentences(t):
        return [x for x in re.split(r"(?<=[.!?])\s+", t) if x.strip()]
    noscript = re.sub(r"<script.*?</script>|<style.*?</style>", " ", art, flags=re.S | re.I)
    allsec = re.search(r'<section id="keys-all">.*?</section>', noscript, flags=re.S)
    main = noscript.replace(allsec.group(0), " ") if allsec else noscript
    parts = [(m.group(1), m.start()) for m in re.finditer(r'<section\b[^>]*\bid="part(\d+)"', main)]
    unit_spans = [(m.group(1), m.start(), m.end(), m.group(2)) for m in
                  re.finditer(r'<section\b[^>]*\bid="(u\d+)"[^>]*>(.*?)</section>', main, flags=re.S)]
    order = []
    for i, (n, start) in enumerate(parts):
        end = parts[i + 1][1] if i + 1 < len(parts) else len(main)
        mine = [u for u in unit_spans if start < u[1] < end]
        single = len(mine) == 1
        sums_here = []
        for uid, _, _, body in mine:
            checks += 1
            sums = re.findall(r'<aside class="usum"[^>]*>(.*?)</aside>', body, flags=re.S)
            if len(sums) != 1:
                fails.append(f"KEYS {uid}: {len(sums)} unit summary block(s) -- need exactly one aside.usum"); continue
            if re.sub(r"\s+", "", body[body.rfind("</aside>") + len("</aside>"):]):
                fails.append(f"KEYS {uid}: aside.usum is not the last block of the unit")
            sums_here.append(plain(sums[0]))
            lis = re.findall(r"<li[^>]*>(.*?)</li>", sums[0], re.S)
            if not ((1 if single else 2) <= len(lis) <= 4):
                fails.append(f"KEYS {uid}: summary has {len(lis)} bullet(s) -- need {'1' if single else '2'}-4")
            for li in lis:
                t = plain(re.sub(r'<span class="ns">.*?</span>', " ", li, flags=re.S))
                if len(sentences(t)) > 2 or len(t.split()) > 45:
                    fails.append(f"KEYS {uid}: summary bullet over 2 sentences or 45 words: {t[:70]!r}")
        checks += 1
        m = re.search(r'<aside class="keys" id="keys' + n + r'">(.*?)</aside>', main, flags=re.S)
        if not m:
            fails.append(f"KEYS part{n}: no <aside class=\"keys\" id=\"keys{n}\"> after the part's last unit")
        else:
            order.append(plain(m.group(1)))
            if not (start < m.start() < end) or (mine and m.start() < mine[-1][2]):
                fails.append(f"KEYS part{n}: keys{n} is not between the part's last unit and the next part opener")
            dts, dds = re.findall(r"<dt>(.*?)</dt>", m.group(1), re.S), re.findall(r"<dd>(.*?)</dd>", m.group(1), re.S)
            lo, hi = (1, 3) if single else (3, 8)
            if not (lo <= len(dts) <= hi) or len(dts) != len(dds):
                fails.append(f"KEYS part{n}: {len(dts)} concept(s) / {len(dds)} explanation(s) -- need {lo}-{hi}, one dd each")
            for d in dds:
                if len(plain(d).split()) > 40:
                    fails.append(f"KEYS part{n}: concept explanation over 40 words: {plain(d)[:70]!r}")
        order += sums_here          # review page order: per part, keys first, then its unit summaries
    checks += 1
    if not allsec:
        fails.append("KEYS: no <section id=\"keys-all\"> -- run scripts/collect_keys.py artifact.html")
    else:
        copies = [plain(c) for c in re.findall(r'<aside class="(?:keys|usum)"[^>]*>(.*?)</aside>', allsec.group(0), flags=re.S)]
        if copies != order:
            fails.append(f"KEYS: #keys-all ({len(copies)} block(s)) is not an exact copy of the {len(order)} keys/summary "
                         f"block(s) -- rerun scripts/collect_keys.py after the last fix")
    n_sum = len(re.findall(r'<aside class="usum"', main))
    n_keys = len(re.findall(r'<aside class="keys"', main))
    print(f"KEYS: {n_sum}/{len(unit_spans)} unit(s) with a summary, {n_keys}/{len(parts)} part(s) with key concepts; "
          f"#keys-all {'present' if allsec else 'MISSING'}")
    return checks


def check_predict_guards(art: str, fails: list) -> int:
    """No predict's answer above it: not in its unit before the predict, not in the
    overview, not in a part opener outside the collapsed summary."""
    import re
    checks = 0
    def plain(h):
        return norm(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).lower()
    noscript = re.sub(r"<script.*?</script>|<style.*?</style>", " ", art, flags=re.S | re.I)
    pre = []
    ov = re.search(r'<section\b[^>]*\bid="overview"[^>]*>(.*?)</section>', noscript, flags=re.S)
    if ov: pre.append(("overview", plain(ov.group(1))))
    for pid, pb in re.findall(r'<section\b[^>]*\bid="(part\d+)"[^>]*>(.*?)</section>', noscript, flags=re.S):
        pre.append((pid, plain(re.sub(r'<details class="sum">.*?</details>', " ", pb, flags=re.S))))
    for pid, frags in PREDICT_GUARDS.items():
        m = re.search(r'<div class="predict"[^>]*\bid="' + re.escape(pid) + r'"', noscript)
        checks += 1
        if not m:
            fails.append(f"PREDICT {pid}: no <div class=\"predict\" id=\"{pid}\"> in the artifact"); continue
        ustart = noscript.rfind("<section", 0, m.start())
        above = plain(noscript[ustart:m.start()])
        # v5.1: also every earlier unit and part opener (collapsed summaries excepted)
        earlier = plain(re.sub(r'<details class="sum">.*?</details>', " ", noscript[:ustart], flags=re.S))
        for f in frags:
            checks += 1
            fl = norm(f).lower()
            if len(fl.split()) < 3:
                fails.append(f"PREDICT {pid}: guard fragment {f!r} is under 3 words -- too generic to tell a spoiler "
                             f"from an ordinary use; quote the phrase that states the answer")
                continue
            if fl in above:
                fails.append(f"PREDICT {pid}: answer fragment {f!r} appears above the predict in its unit")
            elif fl in earlier:
                fails.append(f"PREDICT {pid}: answer fragment {f!r} already appears earlier in the artifact "
                             f"(an earlier unit, part opener or overview) -- the predict is spoiled, or the fragment is too generic")
            for where, txt in pre:
                if fl in txt:
                    fails.append(f"PREDICT {pid}: answer fragment {f!r} appears in {where} (outside the collapsed summary)")
    n_pred = len(re.findall(r'<div class="predict"', noscript))
    if n_pred and not PREDICT_GUARDS:
        fails.append("PREDICT: the artifact has predicts but PREDICT_GUARDS is empty -- list each predict's answer fragments")
    return checks + 1


def check_supp_verify(art: str, fails: list) -> int:
    """Every supplement block id has a verification entry naming its kind."""
    import re
    ids = re.findall(r'<div class="supp (?:deep|apply)"[^>]*\bid="([^"]+)"', art)
    checks = 0
    kinds = ("toán", "mô phỏng", "nguồn", "ý kiến", "maths", "math", "simulation", "reference", "opinion", "code")
    for i in ids:
        checks += 1
        v = SUPP_VERIFY.get(i, "")
        if not v:
            fails.append(f"SUPP {i}: no SUPP_VERIFY entry -- say its kind and how it was verified")
        elif not v.lower().startswith(kinds) or len(v) < 20:
            fails.append(f"SUPP {i}: entry must start with its kind and say how it was verified: {v!r}")
    for k in SUPP_VERIFY:
        if k not in ids:
            checks += 1
            fails.append(f"SUPP {k}: listed in SUPP_VERIFY but no such block in the artifact (stale)")
    return checks


def check_hedges(book: str, scope: str, fails: list) -> int:
    import re
    checks = 0
    low_book = norm(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", book))).lower()
    for label, (src, art_frag) in HEDGES.items():
        checks += 2
        if re.sub(r"\s+", " ", norm(src)).lower() not in scope.lower():
            fails.append(f"HEDGE {label}: source fragment not in scope: {src!r}")
        if norm(art_frag).lower() not in low_book:
            fails.append(f"HEDGE {label}: artifact fragment not in the book voice: {art_frag!r} "
                         f"(reworded? re-check its strength, then update the fragment)")
    return checks


def check_cold_read(art: str, fails: list) -> int:
    """L5: Stage 4c ran on every unit, and every finding it returned was answered."""
    import re
    checks = 0
    if not COLD_READ:
        fails.append("L5 cold read: COLD_READ is empty -- Stage 4c did not run. One "
                     "entry per unit is required, including units that came back clean.")
        return 1
    units = sorted(set(re.findall(r'<section[^>]*id="(u\d+)"', art)),
                   key=lambda u: int(u[1:]))
    for u in units:
        checks += 1
        if u not in COLD_READ:
            fails.append(f"L5 cold read: unit {u} has no COLD_READ entry -- it was not read")
    for key, what in (("critic", "Stage 2b critic (Pass C) on the outline"), ("supp", "the supplement check")):
        checks += 1
        if key not in COLD_READ:
            fails.append(f"L5 cold read: no \"{key}\" entry -- {what} did not run")
    checks += 1
    if "cross" not in COLD_READ:
        fails.append("L5 cold read: no \"cross\" entry -- pass B (the whole-body read) did not run. "
                     "Per-unit readers cannot see contradictions, drift or first-use order across units.")
    n_find = 0
    for u, findings in COLD_READ.items():
        if isinstance(findings, str):
            findings = [findings]
        for f in findings:
            checks += 1
            s = str(f).strip()
            if s.lower() == "clean":
                continue
            n_find += 1
            if not any(o in s for o in ("-> fixed", "-> kept", "-> downgraded", "-> upgraded")):
                fails.append(f"L5 cold read {u}: finding carries no outcome "
                             f"(end it with '-> fixed: ...' or '-> kept: ...'): {s[:70]!r}...")
            elif len(s.split("->", 1)[1].split(":", 1)[-1].strip()) < 12:
                fails.append(f"L5 cold read {u}: outcome too thin to be a reason: {s[:70]!r}...")
    print(f"L5 cold read: {len(units)} unit(s) in the artifact, "
          f"{len(COLD_READ)} read, {n_find} finding(s) answered")
    return checks


def main() -> int:
    lines = open(SOURCE_TXT, encoding="utf-8", errors="replace").read().split("\n")
    a, b = SCOPE_LINES
    if not (1 <= a < b <= len(lines)):
        print(f"FATAL: SCOPE_LINES {SCOPE_LINES} invalid for {len(lines)}-line source"); return 2
    _raw = "\n".join(lines[a - 1:b]).replace("\u00ad", "")
    _c = lambda x: re.sub(r"\s+", " ", x)
    # whitespace-collapsed scope in three variants: as is, hyphen kept across a line break, hyphen dropped (lessons 547)
    scope = norm(_c(_raw) + " ||| " + _c(re.sub(r"-\n\s*", "-", _raw)) + " ||| " + _c(re.sub(r"-\n\s*", "", _raw)))
    art   = norm(open(ARTIFACT, encoding="utf-8", errors="replace").read())

    fails, warns = [], []
    book = book_voice(art)
    import html as _h, re as _r   # match L1/L2 against tag-stripped, entity-decoded text (lessons 307)
    bookp = norm(_r.sub(r"\s+", " ", _h.unescape(_r.sub(r"<[^>]+>", " ", book))))

    for label, (in_art, in_src) in L1_CLAIMS.items():
        if norm(in_art) not in bookp:
            fails.append(f"L1 {label}: claim text not found in the book voice: {in_art!r}")
        if re.sub(r"\s+", " ", norm(in_src)) not in scope:
            fails.append(f"L1 {label}: NO SOURCE SENTENCE in scope for: {in_src!r}  "
                         f"-> fix the number, or move the claim into a labelled supplement block")

    for v in L2_MUST_APPEAR:
        if norm(v) not in bookp:
            fails.append(f"L2 completeness: source value missing from the book voice: {v!r}")

    for label, sides in CONTRADICTIONS:
        missing = [s for s in sides if norm(s) not in bookp]
        if missing:
            fails.append(f"L2 contradiction {label}: artifact silently resolved it; missing side(s): {missing}")

    for anchor in L3_STRUCTURE:
        if norm(anchor) not in art:
            fails.append(f"L3 structure: mandatory component missing: {anchor!r}")

    storyline_checks = check_storylines(art, fails)
    crossref_checks  = check_crossrefs(art, fails)
    outline_checks   = check_outline(art, fails)
    deferred_checks  = check_deferred(art, fails)
    enum_checks      = check_enumerations(art, fails)
    overview_checks  = check_overview(art, fails)
    trans_checks     = check_transcription(open(ARTIFACT, encoding="utf-8").read(), "\n".join(lines[a - 1:b]), warns)
    prose_checks     = check_prose(art, fails, warns)
    form_checks      = check_form(art, fails)
    coldread_checks  = check_cold_read(art, fails)
    predict_checks   = check_predict_guards(art, fails)
    keys_checks      = check_keys(art, fails)
    supp_checks      = check_supp_verify(art, fails)
    hedge_checks     = check_hedges(book, scope, fails)

    total = (len(L1_CLAIMS) * 2 + len(L2_MUST_APPEAR) + len(CONTRADICTIONS)
             + len(L3_STRUCTURE) + storyline_checks + crossref_checks
             + outline_checks + deferred_checks + enum_checks + overview_checks + trans_checks + prose_checks + form_checks + coldread_checks + predict_checks + supp_checks + hedge_checks + keys_checks)
    if not total:
        print("FATAL: audit not customized — empty claim lists prove nothing (audit theater)."); return 2

    import re as _re
    _plain = lambda h: _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", h))
    _main = art.split("<main>")[1] if "<main>" in art else art
    _main = _re.sub(r'<section[^>]*id="(?:coverage|notes)".*?</section>', " ", _main, flags=_re.S)
    _bw = len(_plain(book).split())
    _sw = sum(len(_plain(m).split()) for m in _re.findall(r'<div class="supp (?:deep|apply)".*?(?=<div class="supp |<p class="back"|<section|</section>)', _main, flags=_re.S))
    if _bw:
        print(f"Weight telemetry: supplement {_sw} / book voice {_bw} words = {_sw/_bw:.2f} (approved pilot ~0.8)")
        if _sw / _bw > 1.0:
            warns.append(f"weight: supplements outweigh the book voice ({_sw/_bw:.2f}x) -- ask which blocks a reader would skip (critic, cold read)")
    if TERMS:
        _txt = _plain(_re.sub(r"<script.*?</script>|<style.*?</style>", " ", _main, flags=_re.S)).lower()
        _hits = {}
        for _en, _vis in TERMS.items():
            for _vi in _vis:
                _n = len(_re.findall(r"(?<![\w])" + _re.escape(_vi.lower()) + r"(?![\w])", _txt))
                if _n: _hits[f"{_vi} (→ {_en})"] = _n
        print(f"Terms telemetry: {sum(_hits.values())} Vietnamese rendering(s) of English terms" + (": " + ", ".join(f"{k} ×{v}" for k, v in sorted(_hits.items(), key=lambda x: -x[1])) if _hits else ""))
        if _hits:
            warns.append("terms: Vietnamese renderings used where the English term is the name -- check each (TERMS)")
    print(f"{total - len(fails)}/{total} checks pass, {len(warns)} warning(s)")
    if warns:
        print("\n".join("WARN  " + w for w in warns))
        print("Review every WARN. Never split a paragraph to clear one -- restructure, or say in the summary why it stays.")
    if fails:
        print("\n".join("FAIL  " + f for f in fails))
        return 1
    print("AUDIT CLEAN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
