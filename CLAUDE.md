# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A collection of agent skills, not an application. There is no build, no test
suite, and no dependency manifest at the root. Each top-level directory is one
self-contained skill: a `SKILL.md` with YAML frontmatter (`name`,
`description`), plus optional `references/` and `scripts/` subdirectories.

Consequence for editing: **the directory layout is load-bearing.** `SKILL.md`
addresses its own supporting files by relative path (`references/…`,
`scripts/…`). Moving or renaming a file breaks the skill silently — nothing
validates these paths at load time.

## Skill authoring constraints

- The frontmatter `description` is the entire routing signal. Claude Code loads
  only the description at startup and reads the body on invoke, so a description
  that omits trigger phrasing means the skill never fires. Edit it deliberately.
- `references/` files are progressive disclosure: loaded only when the `SKILL.md`
  body tells the agent to read them at a specific stage. Keep them addressed
  from the body rather than assuming they're in context.
- `scripts/` files are meant to be copied into a working directory and run, not
  imported. `audit_template.py` ships with deliberately empty `CUSTOMIZE` blocks
  and a placeholder `SCOPE_LINES = (0, 0)` that makes it exit 2 until filled in.
  Note that its "audit theater" guard (exit 2 when the check count is zero) is
  only reachable if `L3_STRUCTURE` is also emptied — the default structural
  anchors (7 in v6) keep the count above zero, so an uncustomized-but-scoped
  run reports L3 failures rather than refusing to run.
- `interactive-learning-artifact` and `chapter-summary` reference their own
  scripts by absolute install path (`~/.claude/skills/<dir>/…`). Renaming a
  skill directory means updating that path and the frontmatter `name` too.

## Verifying the audit scripts

There is no CI. To exercise a script, run it against a real artifact in a
scratch directory:

```sh
python3 interactive-learning-artifact/scripts/audit_template.py   # expects source.txt + artifact.html in CWD
npm install jsdom
node interactive-learning-artifact/scripts/visual_audit.js artifact.html
```

Both exit 0 for clean, 1 for findings, 2 for a configuration or crash error.
`visual_audit.js` executes the artifact's own scripts under jsdom with
`runScripts: "dangerously"` and audits after an 800 ms settle timeout, so it sees
JS-generated SVG — only run it on artifacts you trust.

Its geometry is approximate by design: glyph widths are estimated, and elements
carrying a `transform` attribute are **skipped and counted as unverified**. When
editing anything that generates SVG for these artifacts, set plain `x`/`y`/`x1`
attributes rather than CSS transforms, or the layout gate silently checks
nothing.

## Packaging for claude.ai

A `.skill` file is a zip of the skill directory (with the directory itself as
the archive root). Bundles are gitignored — regenerate rather than commit:

```sh
cd <skill-dir> && zip -r ../<skill-dir>.skill . && cd ..
```

## Known portability gaps

- `interactive-learning-artifact` (v6) targets Claude Code and a local tools
  venv at `~/.local/share/ila-tools/`. `references/build.md` still tells the
  agent to read the `frontend-design` skill (a plugin in Claude Code).
- `book-flashcards` and `english-vocab` were written for claude.ai Cowork
  (`device_bash`, `device_*_files`, `SendUserMessage`, a folder mounted under
  `$HOME/mnt/`). `english-vocab` also depends on CSVs and a `build_apkg.py`
  that live in the user's "English Vocab" folder, not in this repo.

Don't "fix" these unprompted; they are the author's content and each skill's
intended runtime is deliberate.
