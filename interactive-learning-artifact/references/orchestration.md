# Orchestration — multi-writer builds (added after the ITBB ch 4 v5 run)

When parts are written by separate writer subagents, give each writer the same contract.

**Shared shell.** `assets/run-shell/shell.css` (house theme + structure.css mapped to the shell variables) and `assets/run-shell/helpers.js` (el, css, rng, normal, fmt, frame, path, label, predict). Writers do not redefine them; every widget is wrapped in its own IIFE.

**Writer outputs** (letter K per writer, files in `parts/`):
- `K.html` — fragment: part openers + unit sections per build.md's markup contract, **every unit ending with its `<aside class="usum">`** and **each part's last unit followed by its `<aside class="keys" id="keysN">`** (v6), written last from the writer's own shipped body, never from the outline. Fixes that touch a unit also update its summary and, if a term changed, its part's keys block.
- `K.js` — widget and predict code.
- `K_report.json` — keys: L1_CLAIMS {label: [artifact_frag, source_frag]}, L2_MUST_APPEAR [...], HEDGES {label: [source_frag, artifact_frag]}, PREDICT_GUARDS {pN: [...]}, NO_PREDICT [...], SUPP_VERIFY {sN-x: "kind: how verified, with numbers"}, OUTLINE_TOPICS [...], ENUMERATIONS {...}, DEFERRED {...}, CONTRADICTIONS [[label, [side, side]]], NOTES [html...], COVERAGE [{item, tier, anchor|reason, line}].
- After the cold read: `K_coldread.json` {uN: ["finding -> fixed: … | -> kept: …"], "cross": [...], "supp": [...]}.

**Assembly.** `python3 scripts/assemble.py artifact.html` (expects `shell.css`, `helpers.js` and `parts/` next to it; edit the part order list). Then `python3 <skill>/scripts/collect_keys.py artifact.html` builds `#keys-all` from the `aside.keys` and `aside.usum` blocks. Merge the reports into the audit's CUSTOMIZE blocks; the ch 4 run loaded them from a merged JSON.

**Conventions the run had to invent** (now fixed here): part heading `<span class="sec">Phần N · §x</span><br>Question`; an epigraph goes under the part heading, never before a unit's predict; a single-unit part may omit its part map; display headings in title case, printed form in Notes.
