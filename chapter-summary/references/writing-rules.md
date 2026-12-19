# Writing rules for the summary

Based on `Reading Lab/CLAUDE.md` ("Chapter summaries") as of 2026-12-19, plus rules learned
from real runs ("Source defects", "Other kinds of content", the lead-in check under "Before
sending"). That section was removed from the Reading Lab file on 2026-12-19, so this file is
now the only copy. Where a project
`CLAUDE.md` in context says something different on the same point, follow the project file.
Rules that only this file has still apply.

The reader opens the file weeks later, without the book, and reads it as a lighter version of
the book that goes straight to the insights. The reader knows the standard vocabulary of the
book's field. Every rule below serves that reader.

## Voice

The default voice is the book's. State the content directly.

- Do not write "sách nói", "theo sách", "theo tác giả", "ví dụ của sách", "con số của sách". A
  reader who meets them in every bullet loses what the author is saying.
- Name the author only in three cases: the sentence is a personal judgement or a forecast that
  could be mistaken for settled fact (once per bullet); it sits next to an "ngoài sách" note and
  the two voices must be told apart; or it ends a bullet by flagging a real gap ("Sách không đưa
  cách sửa cho điểm này").
- Nothing stands between the reader and the author's point: no attribution, no comment on the
  author's wording, no gloss of a word the reader knows, no recap of an earlier chapter.

## Sentences and bullets

- Full sentences. One topic per bullet and one idea per sentence. No semicolon chains, no arrow
  chains, no list inside a parenthesis standing in for an explanation. If a bullet needs a
  problem, a fix and a limit, split it into labelled sub-bullets.
- Write the full summary to the `.md` file. A brevity output style applies to the chat reply,
  not to the file.
- Do not shorten a sentence if it then needs the book to be understood. Length is not a goal;
  clarity is.
- Give the reason with the claim. "X is not enough for Y" must say why.

## Bold lead-ins

Start every bullet with a short bold lead-in, then the explanation. Reading only the bold
lead-ins of a section should give a quick summary of it.

- A label is optional: a lead-in that only states the point is enough.
- A lead-in that makes a claim keeps the author's hedge.
- Use bold for lead-ins only. Labelled sub-bullets take an italic label instead.

A lead-in can take any of these forms:

| Form | Example |
|---|---|
| a claim | `**Value investor đang đứng ngược momentum.**` |
| a definition | `**Run frequency là tần suất chạy model.**` |
| a label with the point after a colon | `**Lợi thế thứ nhất: ít đối thủ.**` |
| a bare label | `**Theory.**` |
| a pointer to an example | `**Ví dụ: correlation.**` |
| a question | `**Có thật sự khác growth không?**` |
| a count of what follows | `**Bốn trường phái.**` |

## Terms

- Define only the concepts the chapter itself introduces or uses in a special sense. Those
  definitions are part of the chapter's content.
- Do not gloss the standard vocabulary of the field. In a finance or ML book that means words
  such as backtest, overfit, out-of-sample, random forest, PCA, eigenvalue, Sharpe ratio. A term
  the book treats as known stays unexplained, and a definition that comes a little after the
  first use is fine.
- An abbreviation gets its long form once, in passing: "MDI (mean decrease impurity)". No
  separate sentence "X viết tắt của Y".
- A concept from an earlier chapter gets its name and a bare pointer, "(Chapter N)". Do not
  retell what that chapter said. Keep one clause of recap only when the present argument cannot
  be followed without it.
- Keep technical terms in English, one term per concept. Add a Vietnamese gloss only for a term
  the chapter introduces.
- Do not translate the author's figures of speech word for word ("grinder", "low-hanging fruit",
  "deck of cards"). Say what they mean.

## Fidelity to the book

- Keep the author's hedges. "Likely", "about 20", "perhaps" must not become flat claims. Hedges
  include the author's judgements: "does not necessarily bode well" must not become "a bad sign".
- A hedge is one word inside the sentence ("nhiều khả năng", "có thể", "khoảng"). Do not comment
  on it ("sách dùng chữ likely, không nói là chắc chắn") and do not put the author's English
  word in parentheses after it ("có thể (may)").
- Strength runs both ways. An absolute or a forecast ("always", "will dominate") stays as strong
  as the author wrote it. A forecast or a personal judgement is attributed to the author, once in
  the bullet; a plain statement of method is not. Do not add a strength word (rất, chỉ,
  luôn) that the book's sentence does not have. SKILL.md step 2 has the searches for this.
- Keep each number attached to its example: which figure, which case, which period.
- Tell the book's example in full: what the numbers are, what is done with them, and what it
  shows. No examples compressed into a parenthesis.
- Add an "ngoài sách" note only when it gives a reason or a mechanism the insight needs and the
  book leaves out. No notes for standard definitions, obvious arithmetic, or a restatement of
  the point. Put the note at the end of the bullet or in a labelled sub-bullet, never in the
  middle of the book's point.
- Mark anything that is not from the book as "ngoài sách" (outside the book): a reason you
  added, arithmetic you worked out, a general formula the book does not print, your own reading
  of a figure. One way of marking per file, stated in the scope notes. The files so far mark it
  inline, at the end of the bullet, or with a † on added definitions.
- Follow the book's order, in the unit of division the scope notes declare. If the user said
  "part" and you read it as the book's sections, say so in the scope notes.

## Other kinds of content

These rules were written on technical books. The two promises hold for any book: the summary
says what the book says at the strength the book says it, and everything else is marked. What
"strength" and "example" mean changes with the kind of chapter:

| Kind of chapter | Keep apart | The "worked example" to tell in full |
|---|---|---|
| technical, methods | the author's claim, its hedge, the number and what it measures | the calculation or experiment, with its numbers |
| argument | the claim, the reasons given, the evidence, the objections the author answers | the case or thought experiment the argument rests on |
| narrative, history, biography | what happened, when, who said it, and the author's reading of it | the episode, in order, with its dates and names |
| fiction | what happens on the page, and what it means (your reading is "ngoài sách") | the scene, with who is present and what changes |
| how-to, programming | the step, its precondition, and what it produces | the procedure or the listing, with its input and output |

The first row has been used on many chapters and the second on one (an opening chapter that
argues a case and lays out the book). The others are starting points.

- **Code.** A listing the chapter's reasoning depends on is shown, not only named: a fenced code
  block with its language, the lines that matter, and the book's listing number. Say what was
  cut. A listing the text only mentions can stay a mention.
- **Notation.** When a chapter leans on symbols, or uses one word in several senses, list them
  once near the top and say at each use which sense is meant.
- **Quotations.** A sentence worth keeping in the author's words is quoted exactly, in the
  book's language, with its page or section. Everything else is paraphrase.
- **Who is speaking.** When the author reports someone else's view, the bullet says whose view it
  is. A view the author reports and then rejects must not read as the author's.

## Source defects

Extracted text loses things. Before trusting a number:

- Recompute every worked example. A lost minus sign shows up as arithmetic that does not close
  (in one chapter the text read "10%" where the example only works with −10%).
- Check a cross-reference to another chapter against that chapter's title.
- When the text is clearly a typo or a lost character, write the corrected reading and say in the
  bullet that the source text reads differently.
- A figure, table or listing the text refers to but the extraction lacks: read it from the PDF
  page. If it cannot be read, say in the scope notes that it was not summarised.

## With figures and diagrams

- Use the same terms and the same numbering in the summary, the figures and the chapter map.
- Refer to a figure from the bullet it illustrates ("vẽ lại ở Hình 3").

## Before sending

Re-read each bullet as a reader without the book. Rewrite any bullet that needs a second read.
Then read only the bold lead-ins of each section: if they do not add up to a summary of the
section, the lead-ins are labels where they should be points. Last, read each section straight
through: where attribution, a gloss or a recap stands between the reader and what the author is
saying, cut it.

This is the writer's own check. SKILL.md step 5 then gives the same re-read to a reviewer who has
not seen the book (`cold-read.md`).
