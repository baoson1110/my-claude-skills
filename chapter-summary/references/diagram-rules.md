# Rules for the chapter map (big-picture mermaid diagram)

Based on `Reading Lab/CLAUDE.md` ("Chapter summary mermaid diagrams") as of 2026-12-09, plus
rules learned from real runs. On 2026-12-09 the rules were sorted into three groups after a
cross-check against the eleven maps written so far (five chapters of Inside the Black Box, three
of Advances in Financial Machine Learning, three of Recommender Systems):

1. **Shared format**: what makes every diagram look like one family. Required.
2. **Fidelity**: the same promises the text makes. Required.
3. **Content and structure**: what goes in the map and in what order. Guidance. The chapter
   decides.

Where a project `CLAUDE.md` in context says something different on the same point, follow the
project file. The Reading Lab file was trimmed the same day to hold only the shared format and
the fidelity rules. That section was removed from it on 2026-12-19, so this file is now the
only copy.

The map answers one question: how do the chapter's ideas connect? One small isolated box per
fact, in a flat graph, does not show connections, so do not draw that.

## 1. Shared format (required)

All eleven maps follow these, so a reader who has seen one map can read the next.

- `flowchart TD` with one `subgraph` per topic, titled `① Topic (lookup)`. The lookup is where
  the topic sits in the book: section numbers where the book has them ("3.2.1", "7.1–7.2"),
  otherwise a heading, a page range, or "opening".
- A node holds several related facts on separate lines with `<br/>`, three lines at most. A line
  is about 45 characters. Mermaid wraps longer lines, and a three-line node then renders as six.
- Shapes: `{{ }}` for a hub, the idea that links the topics, placed outside the subgraphs.
  `([ ])` for a conclusion. Plain boxes for everything else. A map can have more than one hub or
  conclusion.
- Edges: label the ones that cross subgraphs with a short verb phrase, about four words at most.
  Solid for main relations, dotted for weaker ones. Chains inside a subgraph can stay unlabelled.
- Every subgraph connects to at least one other subgraph.
- Colour with these three classes and no others, pastel fills and `color:#000`:

```
classDef key fill:#ffe9a8,stroke:#c98a00,stroke-width:2px,color:#000
classDef trap fill:#ffd6d6,stroke:#c0392b,color:#000
classDef win fill:#d4f5d4,stroke:#2e8b57,stroke-width:2px,color:#000
```

  | Class | Means | In a technical chapter | In other kinds of chapter |
  |---|---|---|---|
  | `key` | an idea the rest hangs on | the framing formula, the hub | the thesis, the turning point |
  | `trap` | what goes wrong or stands in the way | a pitfall, a bias, a risk | an objection, a conflict, an open problem |
  | `win` | what resolves or concludes | a fix, a result, the takeaway | a reply, an outcome, the conclusion |

  Most nodes carry no class. Do not colour a node to use up a class.
- Text in English, in the same terms as the summary.
- Size ceiling: seven subgraphs and about 30 nodes. There is no minimum: a short chapter may need
  three subgraphs.

A small mermaid figure inside the text (see `figures.md`) uses the same three classes when it
needs colour, and the same shapes. Do not define a private class for one figure.

## 2. Fidelity (required)

- Keep the author's level of certainty. Hedges such as "likely" or "about 20" must not become
  flat claims, in node text and in edge labels alike ("tends to give smoother returns", not
  "gives smoother returns"). Every number stays attached to what it measures.
- Separate the book from everything else. A result from a supplementary experiment, or your own
  judgement, is marked "outside the book" inside the node. An edge you inferred is labelled as
  inferred ("diversify (inferred)"). When marking it in the diagram would crowd the node, list
  it under `**Cách đọc:**` instead. One of the two is required.
- Write "(Ch N)" in a node when the idea depends on another chapter.
- Use the same terms and the same numbering as the text.

## 3. Content and structure (guidance)

The chapter's own logic sets the flow, top to bottom. Pick the arc the chapter actually has:

| Kind of chapter | An arc that fits |
|---|---|
| methods, technical | motivation → main problem → methods → evidence → conclusion |
| argument (essay, philosophy, business) | thesis → reasons → objections → replies → what follows |
| narrative, history, biography | setting → events in order → turning points → consequences |
| survey, taxonomy | organising question → families → how they differ → how to choose |
| how-to, procedure | goal → preconditions → steps → failure modes → result |
| fiction | situation → who wants what → conflicts → turns → where it ends |

The first row has been used on many chapters and the second on one (an opening chapter that
argues a case and lays out the book, so its arc was mixed). The others are starting points, not
tested templates. A chapter that mixes kinds gets a mixed arc.

- Split topics by what each one is about for the reader, not by the table of contents. A
  subgraph title can be a question ("Can data alone find alpha?"), a claim ("Bagging averages
  away variance, rarely bias") or a plain label. The maps so far use all three.
- Most maps open with the "why" and end with a takeaway node. Use that when the chapter has one.
- In a chapter built as problems and their solutions, a reader who sees a `trap` wants to know
  what the book does about it. There, a `trap` the book resolves gets an edge to what resolves
  it. When the book's answer is a condition of use and not another idea (a flat cost model is
  acceptable only when trade size barely changes), write it in the node as "fix: …". When the
  book leaves it open, write "no fix given" in the node. In other chapters a `trap` (an
  objection, a conflict) needs none of this. In no chapter invent an edge or a fix.
- `+` / `−` pro-con lines and formulas inside a node are available, not expected.
- Write a procedure as an arrow chain inside one node
  ("fit → OOS score → permute → score loss"), not one box per step.

## Keeping the layout readable

Mermaid places the boxes; these choices decide whether the result is a map or a tangle.

- Avoid edges that point back up: reverse their direction and reword the label instead.
- Give the takeaway node an incoming edge from the last subgraph. Without one it floats to the
  middle of the diagram.
- Keep cross-subgraph edges few: one or two per topic, mostly to the next topic down. Each long
  edge that skips over a subgraph pushes the others apart, and the map grows to several screens.
- When an edge label lands on a subgraph title, lengthen that edge (`--->` in place of `-->`).
- When nodes come out too narrow or too wide, set the wrap width on the first line of the block:
  `%%{init: {"flowchart": {"wrappingWidth": 420}}}%%`. Four of the eleven maps needed it, with
  values from 320 to 560.
- Parallel branches inside a subgraph widen the map. In one run (Mermaid 11.4.1) a map whose
  subgraphs each held two or three branches rendered 3,203px wide, as a diagonal staircase.
  Redrawn with one chain per subgraph and two branches leaving the hub, it was about 1,050px
  wide and 3,600px tall.
- An edge that enters a subgraph at its first node runs through the subgraph's title. End the
  edge at the subgraph id instead (`B3 -- "book's answer" --> T3`): it stops at the subgraph's
  border and its label sits in the gap above. Tested on that one map.
- The website renders the map with Mermaid 12.4.1 (`look: 'neo'`), not the 11.4.1 that
  build_html.py pins. There, subgraphs joined by edges that end at a subgraph id drift further
  right one after another, and the map grows wide. Add an invisible link from the last node of
  each subgraph on the main chain to the first node of the next one (`A3 ~~~ B1`). Under
  `**Cách đọc:**`, say that `~~~` only arranges the layout and is not drawn. Tested on two maps
  (ITBB ch8 and ch5): in 12 the main chain became one column (ch5 went from 1,114px to 760px
  wide). In 11, ch8 stayed one column and ch5's layout did not change. A side branch, such as a
  subgraph reached by a dotted edge, stays beside the column.
- The `~~~` links are not enough when cross edges skip subgraphs or fan out. ITBB ch1 had a hub
  with an edge to each of three lesson subgraphs, a dotted edge from ② to ⑤, and an edge from
  each lesson into the takeaway. It made a staircase in both versions. To get one column, the
  hub led to the first lesson only, and the lessons became a chain in section order
  (`D2 --->|"lesson 2"| S5`). The dotted edge became a "(②)" note inside the node it pointed
  to. Only the last lesson fed the takeaway. Result: the subgraphs lined up exactly in 11 and
  drifted about 6px each in 12. A chain of parallel items is not from the book. Say under
  `**Cách đọc:**` that those arrows show section order only, and mark the arrangement as outside
  the book. It trades the parallel structure for a straight map; on ch1 the user chose the
  column.
- A subgraph title is laid out 200px wide whatever `wrappingWidth` is (tested at 200 and 700),
  which is 20 to 25 characters a line. This is an observation, not a limit: a title may run to
  two lines. Look at where it breaks after rendering, and reword it if the lookup is split. In
  the same run a `([ ])` node wrapped at about 53 characters with `wrappingWidth` 420.
- Do not write "~" for "about" in a node: in the page font it reads as a minus sign.

## In the .md

- The map goes in the last `## ` section of the file, under
  `## Mermaid diagram: big picture của Chapter N`, with one line saying what the lookup in each
  subgraph title refers to. The position is a hard rule: the website import splits off the last
  `## ` section as the map page and fails when it holds no mermaid block.
- Do not put an italic caption paragraph directly under the map's code block. The build script
  treats the one uncaptioned mermaid block as the chapter map and shows it wide, in a scroll box.
- After it, add `**Cách đọc:**` with 2–3 bullets: the colour legend (what `key`, `trap` and `win`
  mean in this chapter), the nodes that link the most topics, and the test line (see SKILL.md,
  "Render and check").

## Checks

- Count nodes and subgraphs against the size ceiling.
- In a problem-and-solution chapter, every `trap` node: an outgoing edge to what resolves it, or
  "fix: …" or "no fix given" in the node.
- Everything not from the book is marked in its node or listed under `**Cách đọc:**`.
- Render it and look at it, first whole (it is wider than its scroll box, so shrink the SVG to
  the box width from the browser's JS console for one screenshot), then subgraph by subgraph at
  normal size. Say where it was tested (for example "Mermaid 11.4.1, in-app
  browser"). If it could not be rendered, say so.
