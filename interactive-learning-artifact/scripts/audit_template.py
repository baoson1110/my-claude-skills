#!/usr/bin/env python3
"""
Audit template for interactive-learning-artifact (Stage 4).

Copy into the working directory, fill the three CUSTOMIZE blocks from the
Stage-1 inventory, and run:

    python3 audit.py

Exit code 0 = clean. Non-zero = artifact must be fixed and audit re-run.
Never present the artifact with a failing or unrun audit.

Three layers:
  L1 artifact -> source : every claim in the artifact traces to the scope slice
  L2 source -> artifact : every inventory-B number / reproduced-table cell
                          appears in the artifact (reverse completeness)
  L3 structure          : mandatory components exist in the artifact

Known pitfall this template avoids: slicing the source with .find() on a
chapter title, which usually hits the table of contents. Slice by the exact
line range recorded at Stage 0.

This script is Stage 4 (text). It cannot see layout defects; Stage 4b
(scripts/visual_audit.js) is a separate, equally blocking gate.
"""

import sys, unicodedata

# ---------------------------------------------------------------- CUSTOMIZE 1
SOURCE_TXT   = "source.txt"          # full pdftotext extraction
SCOPE_LINES  = (0, 0)                # (start_line_1indexed, end_line_inclusive) from Stage 0
ARTIFACT     = "artifact.html"
# ----------------------------------------------------------------------------

# ---------------------------------------------------------------- CUSTOMIZE 2
# L1: {label: (artifact_substring, source_substring)}
# artifact_substring: how the claim appears in the artifact's data layer/UI.
# source_substring : a verbatim fragment of the source sentence stating it.
# One entry per inventory-B item, per named method/diagnostic/alternative,
# and per hedged threshold (hedging phrase included in source_substring).
L1_CLAIMS = {
    # "runs-per-simulation": ("2,500", "2,500 runs"),
}

# L2: reverse completeness — values that MUST appear in the artifact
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
    'id="cmap"',            # concept dependency map
    "Depends on:",          # linkage footers
    "Feeds:",
    "coverage",             # flat coverage section anchor
    "[implementation choice]".replace("[", "").replace("]", ""),  # label class/text
    "not in source",
    # 'id="c-...">' one per concept card
]
# ----------------------------------------------------------------------------


def norm(s: str) -> str:
    """Normalize unicode (PDF extractions mix hyphens/quotes variants)."""
    s = unicodedata.normalize("NFKC", s)
    return (s.replace("\u2010", "-").replace("\u2011", "-").replace("\u2012", "-")
             .replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
             .replace("\u2018", "'").replace("\u2019", "'")
             .replace("\u201c", '"').replace("\u201d", '"'))


def main() -> int:
    lines = open(SOURCE_TXT, encoding="utf-8", errors="replace").read().split("\n")
    a, b = SCOPE_LINES
    if not (1 <= a < b <= len(lines)):
        print(f"FATAL: SCOPE_LINES {SCOPE_LINES} invalid for {len(lines)}-line source"); return 2
    scope = norm("\n".join(lines[a - 1:b]))
    art   = norm(open(ARTIFACT, encoding="utf-8", errors="replace").read())

    fails = []

    for label, (in_art, in_src) in L1_CLAIMS.items():
        if norm(in_art) not in art:
            fails.append(f"L1 {label}: claim text not found in artifact: {in_art!r}")
        if norm(in_src) not in scope:
            fails.append(f"L1 {label}: NO SOURCE SENTENCE in scope for: {in_src!r}  "
                         f"-> fix the number or mark [not in source]")

    for v in L2_MUST_APPEAR:
        if norm(v) not in art:
            fails.append(f"L2 completeness: source value missing from artifact: {v!r}")

    for label, sides in CONTRADICTIONS:
        missing = [s for s in sides if norm(s) not in art]
        if missing:
            fails.append(f"L2 contradiction {label}: artifact silently resolved it; missing side(s): {missing}")

    for anchor in L3_STRUCTURE:
        if norm(anchor) not in art:
            fails.append(f"L3 structure: mandatory component missing: {anchor!r}")

    total = len(L1_CLAIMS) * 2 + len(L2_MUST_APPEAR) + len(CONTRADICTIONS) + len(L3_STRUCTURE)
    if not total:
        print("FATAL: audit not customized — empty claim lists prove nothing (audit theater)."); return 2

    print(f"{total - len(fails)}/{total} checks pass")
    if fails:
        print("\n".join("FAIL  " + f for f in fails))
        return 1
    print("AUDIT CLEAN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
