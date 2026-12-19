---
name: chapter-summary
description: Write a section-by-section insight summary of ONE book chapter (or paper) as a Markdown study note, with visuals of any form (figures, illustrations, tables, formulas where the chapter has them) and a big-picture mermaid concept map, then build it into an HTML page and publish it as an artifact. Written to fit any kind of book (technical, argument, narrative); run so far on technical books only. Use whenever the user asks to summarize a chapter, e.g. "tóm tắt chapter 5", "tóm tắt insights của từng part/section", "summarize chapter N of this book", "vẽ mermaid diagram big picture cho chapter", "chapter summary như chapter 3", or asks to add figures/diagrams/formulas to an existing chapter summary. This is the reading-notes format (bold lead-in bullets, the author's hedges kept, everything not from the book marked). It is not the interactive lesson (interactive-learning-artifact), not a wiki page (wiki-ingest), and not a whole-book summary.
---

# Chapter summary

Turn one chapter into a study note that a reader can open weeks later, without the book, and
still follow. The note has three layers that say the same things in the same terms:

1. **Text**: insights per section, as bullets that each start with a bold lead-in.
2. **Visuals**: placed where a picture, a table or an equation explains better than prose. The
   form is open: a chart, a diagram, a drawing, an illustration, an interactive figure.
3. **Chapter map**: one mermaid diagram at the end that shows how the ideas connect. Every map
   shares one format; what goes in it follows the chapter.

The rules fix two things for every kind of book: say only what the book says at the strength it
says it, and mark everything that is not from the book. Structure, visuals and the map's content
adapt to the chapter. The skill has been run on technical books only (quant finance, machine
learning). Where a rule's examples are technical, carry the principle over, not the example.

The `.md` file is the single source. The HTML page is generated from it and never edited by hand.

```
<book folder>/…/chN-summary/
├── chN_summary.md      the source: text, formulas, figure references, mermaid
├── make_figures.py     this chapter's figures as code (only if it draws SVGs by code)
├── figures/            SVG files (generated or hand-written) and raster images
└── chN_summary.html    generated, published as the artifact
```

## The rules

Three reference files hold the style rules. Read each one before the step that uses it. They are
short, and the output is judged against them line by line.

- `references/writing-rules.md` before writing the text.
- `references/figures.md` before planning or making any visual, table or formula.
- `references/diagram-rules.md` before drawing the chapter map.

They started as a copy of the Reading Lab `CLAUDE.md` and have grown with lessons from real
runs. Since 2026-12-19 that file keeps only its figures-and-formulas section, so these files
are the only copy of the writing rules and the map rules. When a project `CLAUDE.md` in
context says something different on the same point, the project file wins. Rules that only
the skill has still apply.

Language: write the summary in Vietnamese with technical terms kept in English, unless the user
asks for another language. Figure text and the chapter map are in English.

## Workflow

### 1. Find the source and fix the scope

- Look for extracted text before touching a PDF: `source.txt`, `_source/book.txt`,
  `.qa_index/*.txt`, a folder of `.md` files. If there is only a PDF or EPUB, extract it to text
  in the scratchpad (`pdftotext -layout`, or `uv run --with pypdf`).
- Find where the chapter starts and ends, and note the file and line range. It goes in the note's
  header so a claim can be traced later.
- Extracted text drops pictures. When the chapter refers to a figure, table or listing whose
  content is not in the text, open that page of the PDF and read it there. If it still cannot be
  read, name it in the scope notes as not summarised. Do not skip it silently.
- Decide what is left out and say so in the scope notes: exercises, bibliographic notes and
  reference lists are usually not summarised. An endnote goes where the text cites it.
- Check the chapter number against its title. Editions renumber chapters: a request for
  "chapter 2: Alpha Models" turned out to be Chapter 3 of the edition on disk. When they
  disagree, go by the title and say so in the scope notes.
- Follow the folder convention the book already uses for outputs (for example
  `Claude outputs/chN-summary/`). If there is none, create `chN-summary/` in the book folder.
  If a summary for this chapter already exists, extend it; copy it to the scratchpad first.

### 2. Read the whole chapter, plan the visuals, then write the text

Read every line of the chapter's range, in chunks if it is long. A summary written from the
headings and the first paragraphs loses exactly the hedges and worked examples this format is for.

While reading, plan the visuals as `references/figures.md` describes ("Planning the visuals"):
for each idea a picture would carry, the form, where its content comes from, and how it will be
made. Do this before writing, so the text can lean on the pictures instead of describing what
they would show.

Choose the unit the summary is divided by, and say which in the scope notes:

- The book numbers its sections: one heading per numbered section and subsection, in the book's
  order.
- The book has only unnumbered subheads: one heading per subhead, with the book's wording.
- The chapter runs without subheads (an essay, a story): divide it at its own turns, such as the
  steps of the argument, the scenes or the periods, and say that the division is yours.
- Sections may be grouped into parts that match the topics of the chapter map, as long as each
  part names the sections it covers and the book's order is kept.

Write the `.md` following `references/writing-rules.md`. Skeleton:

```markdown
<!-- artifact-title: Alpha Models Chapter Summary -->
<!-- artifact-search: One or two generic sentences on what the page is and what it contains. No personal names, no project names. -->
# <Book>, Chapter N: <Chapter title>

Nguồn: `<path to source text>`, dòng A–B (<author>, <edition>), gồm <what the range covers>.

Ghi chú về phạm vi:

- <chapter number/title mismatch, if any>
- <the unit of division; how "part" was read; that the book's order is followed>
- <what is left out: exercises, references; any figure that could not be read>
- <which of the book's figures are pictures; that every figure here is redrawn, and what the caption classes mean>
- <how glosses and "ngoài sách" are marked>

<Optional, when the chapter leans on symbols or uses a word in several senses:>
**Ký hiệu và thuật ngữ dùng xuyên suốt.**

- <symbol or term, what it means, and which sense each use in this file has>

## Insights theo từng section

### <Opening, before the first numbered section>

- **Lead-in.** Explanation…

### N.1 <Section title>

#### N.1.1 <Subsection title>

## Mermaid diagram: big picture của Chapter N

**Cách đọc:**
```

Every unit chosen above gets its own heading, in the book's order. Every `##`, `###` and `####`
heading becomes an entry in the page's section list, so keep headings short. The map's section
is the last `##` in the file.

The page styles and lists headings down to `####` only: a `#####` heading gets no style and no
entry in the section list. When the book numbers four levels deep (1.3.1.1), put N.x.y at `###`
beside N.x and N.x.y.z at `####`, and say so in the scope notes.

Then do a claim-strength pass, as three searches. Strength gets lost in a first draft even when
the rule is known, and it gets lost in both directions.

1. **Hedges in the book.** In a test run "tend to suffer most" became a flat claim and "can lead
   to" became "sẽ". Search the chapter's text for hedge words and check, hit by hit, that the
   bullet covering that sentence carries the same strength. For a book in English the words are:
   may, might, can, could, perhaps, tend, likely, probably, often, generally, usually, about,
   roughly, somewhat, arguably, some, most, "not necessarily", "I believe".
2. **Absolutes and forecasts in the book.** A chapter that argues in the first person states
   much of its case flat. Search for: always, never, every, all, only, none, must, will, "I am
   aware of". Such a sentence keeps its full strength. When it is a forecast or a personal
   judgement, attribute it to the author once in the bullet ("tác giả dự báo"), because without
   the attribution a forecast reads as a fact. A plain statement of method needs no attribution
   (`writing-rules.md`, "Voice"). Softening it is the same error as hardening a hedge.
3. **Strength words in the summary.** Search the `.md` itself for words that add strength: rất,
   chỉ, luôn, mọi, tất cả, không bao giờ, sẽ, phải, chắc chắn. Check each against the book's
   sentence. In one run a bullet gained a "rất" and another a "chỉ" that the book does not have.

For a book in another language, search its equivalents. In a narrative or an argument, also
check who each statement belongs to: the author, a person the author quotes, or a character.

### 3. Make the visuals

Follow `references/figures.md`. Make what the plan from step 2 lists. Then go through the
finished text once more: add a visual where a reader has to hold several numbers, a shape or a
set of relations in their head, and drop a planned one the text made unnecessary.

### 4. Draw the chapter map

Follow `references/diagram-rules.md`. Draw it last, from the finished text, so its terms and
section numbers match.

### 5. Cold read

The re-read "as a reader without the book" cannot be done by the writer, who has just read the
chapter and fills every gap without noticing. Hand it to a reviewer who has never seen the book.
Follow `references/cold-read.md`:

- Start one fresh subagent (not a fork, which would have the chapter in its context) with the
  brief from that file. It reads only the `.md`, writes its findings to the scratchpad and edits
  nothing.
- Check each finding against the file, then fix as "Acting on the findings" says. Every fix goes
  back to the source text. What the book does not say is marked "ngoài sách" or left out.
- One reviewer, one pass, before the build, so the fixes are in the page.

Run it whenever this run wrote or rewrote the text. When the run only added figures or only drew
the map, skip it and say so in the report.

### 6. Build the page

```bash
uv run ~/.claude/skills/chapter-summary/scripts/build_html.py "<path>/chN_summary.md"
```

This redraws the SVGs (if the folder has `make_figures.py`), inlines SVG files, raster images and
`html figure` blocks, renders formulas with KaTeX and diagrams with Mermaid, and writes
`chN_summary.html` next to the `.md`. Rebuild after every edit to the `.md` or to
`make_figures.py`.

It writes nothing and stops when:

- the figure counts in the page and the `.md` differ;
- an image or an `html figure` has no caption, or an image is not alone in its paragraph;
- a `$` was left unparsed (the message quotes the text around it);
- the existing `.html` holds more figures than the new build. That page is probably ahead of the
  `.md`: some older chapters have figures that exist only in the HTML. Bring them into the `.md`
  first. Pass `--force` after the build command only when the drop is intended.

### 7. Render and check

A build that passes says nothing about how the page looks. Open it and look at every figure.

To preview in the in-app browser, the page has to be served over http: a `file://` page cannot
be inspected. Copy the `.html` to a folder in the scratchpad. Copy the session's
`.claude/launch.json` to the scratchpad as a backup, add a temporary entry that serves the
folder with `python3 -m http.server <port>`, and start it with `preview_start`. When done, stop
the server, copy the backup over the file and confirm with `cmp`. Editing the entry back out by
hand tends to change the file's formatting.

Two things make screenshots lie:

- The page scrolls smoothly, so a screenshot right after `scrollIntoView()` catches it
  mid-scroll. Scroll with `window.scrollTo({top: …, behavior: 'instant'})`.
- The "desktop" preset only follows the pane's current width, which can be 350px. Set an
  explicit 1280×800 for the desktop pass.

Check, in this order:

1. **Counts**: no `.katex-error` elements, every `pre.mermaid` contains an `<svg>`, no
   horizontal page scroll.
2. **Each figure, by eye**, scrolling to it and taking a screenshot. Look for labels that sit on
   lines or on each other, text cut off, and text too small to read. Operate an interactive
   figure once and check the console for errors.
3. **Dark mode**: set the colour scheme, then reload. Mermaid picks its theme when it renders, so
   switching without a reload shows a stale diagram. Look at the chapter map and one SVG.
4. **Phone width (375px)**: every figure fits the width, and tables are not squeezed to one
   word per line. Wide left-to-right mermaid chains and side-by-side chart panels become
   unreadable here; make them vertical.
5. **Chapter map**: subgraph titles fully visible, arrows visible in both themes.

Fix problems in the `.md` or in `make_figures.py`, never in the `.html`, then rebuild and look
again at what you changed.

Then write the test line as the last bullet under `**Cách đọc:**`: which versions rendered it
(the build script pins KaTeX and Mermaid versions; read them from it), in which browser, and
what was looked at. Claim only what was actually checked. "Viewed each SVG on desktop; at 375px
they fit but the line-chart text is small" is a good test line. If nothing could be rendered,
the line says so.

### 8. Publish

The page is the user's own study note and artifacts start private, so publish without asking,
unless the user said not to.

- Read the artifact tool's `guide` (topic `pages`) once per session before the first publish.
- Publish the `.html` with `publish_files`, served as `index.html`, with the title from the
  `artifact-title` comment and the icon `book`.
- To update, republish to the same `slug` with `base_version` from the last result. Find an
  earlier artifact for this chapter with `list_artifacts` before creating a second one.
- Open the published link once and look at a formula, an SVG figure and the chapter map. The
  artifact page runs under a content-security policy that a local preview does not have. A
  raster image and an `html figure` holding an inline SVG, a formula and a script were checked
  once on a published test page (Chrome, desktop width, light theme): the image showed, the
  formula rendered and the script ran. If the page has an interactive figure, operate it once
  on the published page too. The in-app browser is usually not signed in to claude.ai; use the
  Chrome extension if it is available. If the published page could not be opened, say so in the
  report.

### 9. Report

Keep the chat reply short; the detail is in the file. Give:

- the artifact link and the path of the `.md`;
- what was added (counts of figures, tables, formulas) and which items are "ngoài sách";
- the cold read: the reader line used, the findings per severity, how many were fixed, and
  which were left open;
- where it was checked, and what was not checked or still looks weak;
- the rebuild command.

## When the request is only part of this

- **"Tóm tắt" with no mention of visuals**: still do all three layers. The user asked for this
  skill's format; figures and the map are part of it.
- **"Chỉ cần file md" / no HTML**: stop after step 5, but still render the mermaid blocks once
  (any Mermaid 11 renderer) and say where. Use no `html figure` blocks: they only work in the
  built page.
- **Add figures to an existing summary**: read the chapter, make the visual plan from step 2,
  then do step 3. Keep the existing text; change a bullet only to refer to its new figure or to
  put its arithmetic in LaTeX. If the chapter's `.html` already has figures the `.md` lacks,
  bring those into the `.md` first.
- **Only the diagram**: do step 1, read the chapter, then step 4. The map still needs the whole
  chapter read.
