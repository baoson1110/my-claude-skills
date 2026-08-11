# my-claude-skills

Agent skills for Claude. Each top-level directory is one skill, containing a
`SKILL.md` plus whatever references and scripts it needs.

## Skills

### `interactive-learning-artifact`

Turns a bounded scope of a source text — chapters of a book, sections of a
paper — into a single interactive HTML artifact for studying. The pipeline runs
end to end without checkpoints and enforces three guarantees:

- **Completeness within scope** — omission is treated as a defect, including
  every member of every named enumeration.
- **Provenance** — every quantitative claim greps back to a source sentence via
  a blocking audit script, not via self-report.
- **Readable presentation** — verification apparatus stays out of the reading
  line, and generated SVG is gated by a layout checker.

```
interactive-learning-artifact/
├── SKILL.md                            # the pipeline: Stages 0–5
├── references/
│   └── interaction-patterns.md         # rendering budget + component specs (read at Stage 2)
└── scripts/
    ├── audit_template.py               # Stage 4  — text/provenance audit (blocking)
    └── visual_audit.js                 # Stage 4b — SVG layout audit (blocking)
```

Both audit scripts are gates: the skill forbids delivering an artifact while
either one fails or has not been run.

## Install

**Claude Code**, user-level (available in every project):

```sh
git clone https://github.com/<you>/my-claude-skills.git
ln -s "$PWD/my-claude-skills/interactive-learning-artifact" ~/.claude/skills/
```

A symlink keeps the skill in sync with `git pull`. Use `cp -R` instead if you'd
rather pin a copy. For a single project, link into `<project>/.claude/skills/`.

Claude Code reads only the `description` field of each `SKILL.md` at startup and
loads the body when the skill fires, so the frontmatter description is what
determines whether it triggers.

**claude.ai** — upload a `.skill` bundle, which is just the skill directory
zipped:

```sh
cd interactive-learning-artifact && zip -r ../interactive-learning-artifact.skill . && cd ..
```

## Dependencies

`scripts/audit_template.py` needs Python 3 only (stdlib).

`scripts/visual_audit.js` needs Node and `jsdom`, installed in the working
directory where you run the audit:

```sh
npm install jsdom
node visual_audit.js artifact.html
```

`pdftotext -layout` (from Poppler) is used at Stage 0 to extract PDF sources.

## Portability note

`interactive-learning-artifact/SKILL.md` was authored for the claude.ai runtime
and its Stage 0/3/5 instructions name facilities that exist there but not in
Claude Code — `present_files`, an outputs directory, and the `frontend-design`
and pdf-reading skills. Under Claude Code those steps need a local equivalent
(write the HTML to a path, or publish it with the Artifact tool).
