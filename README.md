# my-claude-skills

Agent skills for Claude. Each top-level directory is one skill, containing a
`SKILL.md` plus whatever references, scripts and assets it needs.

| Skill | What it makes | Written for |
|---|---|---|
| [`interactive-learning-artifact`](interactive-learning-artifact/) (v6) | Interactive HTML lesson from one chapter/section/paper | Claude Code |
| [`chapter-summary`](chapter-summary/) | Section-by-section study note (Markdown → HTML page) with figures and a mermaid concept map | Claude Code |
| [`book-flashcards`](book-flashcards/) | Per-chapter Anki deck (`cards.csv` → `.apkg`) from a technical book PDF | claude.ai (Cowork) |
| [`english-vocab`](english-vocab/) | Workflow for an English vocabulary notebook (look up, save, quiz, rebuild Anki deck) | claude.ai (Cowork) |
| [`drive-inbox-triage`](drive-inbox-triage/) | Weekly tidy-up of a PARA-organised Google Drive inbox | Claude Code (macOS) |

## Skills

### `interactive-learning-artifact` (v6)

Turns a bounded scope of a source text — a chapter of a book, a section of a
paper — into a single interactive HTML lesson. The artifact is "a teacher using
the book as the syllabus": the book's content retold in plain spoken language,
widgets that let the reader manipulate the mechanism, and labelled supplement
blocks that go beyond the book. The book-voice layer is audited to say nothing
wrong (every number traced to a source sentence, every hedge at the right
strength); completeness lives in a reference layer.

v6 adds, over v5.2: a "Tóm lại" summary at the end of every unit, a Key
concepts block at the end of every part, and a generated "Ôn nhanh" review
page (replacing v5's collapsed "Tóm tắt nhanh"). The repo's previous version
was an older, claude.ai-targeted build.

```
interactive-learning-artifact/
├── SKILL.md                     # pipeline: Stages 0, 1, 2, 2b, 3, 4, 4b, 4c, 5
├── references/                  # read at the stage that names them
│   ├── orchestration.md  build.md  interaction-patterns.md  formulas.md
│   ├── writing-notes.md  form-retrofit.md  cold-read.md  lessons.md
├── assets/                      # outline template, structure.css, svgkit.js,
│   ├── run-shell/               #   page shell (shell.css, helpers.js)
│   └── examples/                #   worked diagram/widget examples (HTML + PNG)
└── scripts/
    ├── audit_template.py        # Stage 4  — text/provenance audit (blocking)
    ├── visual_audit.js          # Stage 4b — SVG layout audit (blocking)
    ├── screenshot.py            # Stage 4b — light/dark, desktop/375 px screenshots
    ├── extract_units.py         # Stage 4c — input for the cold read
    ├── extract_pdf.py  transcription.py  assemble.py  collect_keys.py
    └── apply_form_plan.py  figure_stats.py  map_guard.py
```

The audit scripts are gates: the skill forbids delivering an artifact while
one fails or has not been run.

### `chapter-summary`

Writes a section-by-section insight summary of ONE chapter as a Markdown study
note (bold lead-in bullets, the author's hedges kept, anything not from the
book marked), with figures, tables, formulas and one big-picture mermaid map,
then builds it into an HTML page with `scripts/build_html.py` and publishes it
as an artifact.

### `book-flashcards`

Builds or extends an Anki deck per chapter from a technical book PDF: one card
= one idea, plain English, inline SVG diagrams where a picture beats text,
LaTeX/MathJax formulas. `cards.csv` is the source of truth;
`assets/build_content_apkg.py` builds the `.apkg` with stable GUIDs so edits
keep review progress. Lint and preview run before every build.

### `english-vocab`

A workflow over a connected folder named "English Vocab" that holds
`vocab.csv`, `chunks.csv`, `phrasal.csv`, `patterns.csv`, `vocab-log.md` and
`build_apkg.py`. **Those files are not in this repo** — the skill expects the
folder to exist and be connected. The skill is instructions only (no scripts).

### `drive-inbox-triage`

Empties `00_Inbox` of a Google Drive (mounted by Google Drive for desktop
under `~/Library/CloudStorage/GoogleDrive-*/My Drive`) into PARA folders,
re-homes strays at the root, and sweeps Finder-tagged `To Delete` files into
`_to_revive`. The rules live in the Drive's own `README.md`, and moves go
through `_restructure/exec_plan.py` and `find_to_delete.sh` on the Drive —
**none of those are in this repo**. Instructions only.

## Install

**Claude Code**, user-level (available in every project):

```sh
git clone https://github.com/<you>/my-claude-skills.git
ln -s "$PWD/my-claude-skills/<skill>" ~/.claude/skills/
```

A symlink keeps the skill in sync with `git pull`. Use `cp -R` instead if you'd
rather pin a copy. For a single project, link into `<project>/.claude/skills/`.
`interactive-learning-artifact` and `chapter-summary` call their own scripts at
`~/.claude/skills/<skill>/scripts/…`, so install them under that exact name.

Claude Code reads only the `description` field of each `SKILL.md` at startup and
loads the body when the skill fires, so the frontmatter description is what
determines whether it triggers.

**claude.ai** — upload a `.skill` bundle, which is just the skill directory
zipped:

```sh
cd <skill> && zip -r ../<skill>.skill . && cd ..
```

## Dependencies

**interactive-learning-artifact**
- `audit_template.py`, `transcription.py`, `assemble.py`, `collect_keys.py`,
  `extract_units.py`, `apply_form_plan.py`: Python 3 stdlib.
- `screenshot.py`, `figure_stats.py`, `map_guard.py`: Playwright + Chromium
  (+ Pillow for screenshots). `extract_pdf.py`: PyMuPDF.
- `visual_audit.js`: Node + `jsdom`.
- The SKILL.md expects these in a tools venv at `~/.local/share/ila-tools/`
  (`venv/bin/python` and `node/node_modules`). Set that up once, e.g.:

  ```sh
  uv venv ~/.local/share/ila-tools/venv
  uv pip install --python ~/.local/share/ila-tools/venv playwright pillow pymupdf
  ~/.local/share/ila-tools/venv/bin/python -m playwright install chromium
  npm install --prefix ~/.local/share/ila-tools/node jsdom
  ```
- `pdftotext -layout` (Poppler) to extract PDF sources.

**chapter-summary** — `build_html.py` declares its deps inline
(`markdown-it-py`, `mdit-py-plugins`); run it with `uv run`. `figkit.py` is
stdlib only.

**book-flashcards** — `build_content_apkg.py` needs `genanki`;
`preview_diagrams.py` uses Playwright for PNGs; `pdftotext` for extraction.

**english-vocab** — the folder's own `build_apkg.py` needs `genanki`.

## Portability notes

- `interactive-learning-artifact` was moved to Claude Code in v6 (it points at
  `~/.claude/skills/…` and a local tools venv). `references/build.md` still
  says to read the `frontend-design` skill, which exists in Claude Code only as
  a plugin.
- `book-flashcards` and `english-vocab` were written for claude.ai Cowork: they
  use `device_bash`, `device_stage_files`, `device_commit_files`,
  `SendUserMessage` and a mounted folder under `$HOME/mnt/`. Under Claude Code
  those steps need a local equivalent (plain Bash on the folder's real path).
