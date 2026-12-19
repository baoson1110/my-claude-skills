# Formula card examples (MathJax, from the DLRS deck)

Real cards showing each formula-card pattern. Fields are shown exactly as they sit
in `cards.csv` (one backslash). In the generator script they were written as raw
strings, e.g. `r"\[\hat r_{ui}=q_i^{\mathsf T}p_u\]"`.

Rules these cards follow (see SKILL.md → Công thức):
- `\( \)` inline, `\[ \]` display; never `$`.
- One formula per card. Symbols defined right after the formula, with `\( \)` around each symbol.
- The back says *why* the formula has that shape, not only *what* it is.
- Front states the situation so the card stands alone ("user vectors i and j", "top-n similar users S").

## Pattern A — "write the formula" (front asks, back = display formula + symbols + why)

### dlrs-ch02-010 · `qa` — 2.2.2 User Similarity Calculation, p.16

**Front:**
```
Write the <b>cosine similarity</b> between user vectors \(i\) and \(j\) and state its geometric meaning.
```
**Back:**
```
\[\text{sim}(i,j)=\cos(i,j)=\frac{i\cdot j}{\lVert i\rVert\,\lVert j\rVert}\] It measures the <b>angle</b> between the two user vectors: the smaller the angle, the greater the cosine and the more similar the users.
```
*Why:* Shortest possible: one display formula, one sentence of geometric meaning. `\lVert \rVert` for norms, `\text{sim}` for a word in math mode.

### dlrs-ch02-029 · `qa` — 2.3.1 Principle of Matrix Factorization Algorithm, p.22

**Front:**
```
Write the MF estimate of user \(u\)'s score for item \(i\).
```
**Back:**
```
\[\hat r_{ui}=q_i^{\mathsf T}p_u\] where \(p_u\) is user \(u\)'s row in \(U\) and \(q_i\) is item \(i\)'s column in \(V\). At recommendation time, take the inner product of the user's vector with every item vector and sort.
```
*Why:* Front names the quantity precisely ("user u's score for item i"); back defines both symbols and adds the operational consequence (inner product with every item, then sort). `^{\mathsf T}` is the deck's transpose.

### dlrs-ch02-033 · `qa` — 2.3.2 Solving Matrix Factorization, p.23

**Front:**
```
Write the <b>objective function</b> for solving MF with gradient descent, without and with regularization.
```
**Back:**
```
Minimize the squared gap between observed ratings and the latent inner product: \[\min_{q^*,p^*}\sum_{(u,i)\in K}\left(r_{ui}-q_i^{\mathsf T}p_u\right)^2\] and, to curb overfitting, \[\min_{q^*,p^*}\sum_{(u,i)\in K}\left(r_{ui}-q_i^{\mathsf T}p_u\right)^2+\lambda\left(\lVert q_i\rVert^2+\lVert p_u\rVert^2\right)\] where \(K\) is the set of observed ratings.
```
*Why:* Two related formulas (without/with regularization) are legitimately one card because the second is the first plus one term — a *comparison*, not two facts. Anything more would be split.

### dlrs-ch02-034 · `qa` — 2.3.2 Solving Matrix Factorization, p.25

**Front:**
```
Give the gradient-descent <b>update rules</b> for \(q_i\) and \(p_u\) in regularized MF.
```
**Back:**
```
Partial derivatives: \(\partial/\partial q_i = -2(r_{ui}-q_i^{\mathsf T}p_u)p_u+2\lambda q_i\), similarly for \(p_u\). Moving against the gradient with learning rate \(\gamma\): \[q_i\leftarrow q_i+\gamma\left[(r_{ui}-q_i^{\mathsf T}p_u)\,p_u-\lambda q_i\right]\] \[p_u\leftarrow p_u+\gamma\left[(r_{ui}-q_i^{\mathsf T}p_u)\,q_i-\lambda p_u\right]\] Stop when iterations exceed the limit \(n\) or the loss falls below threshold \(\theta\).
```
*Why:* Update rules: the derivative is given inline, the two rules as two `\[ \]` blocks, each on its own line. Stopping criteria in prose. No `\begin{aligned}`.


## Pattern B — "the formula is the question" (a variant / a term is asked about)

### dlrs-ch02-012 · `qa` — 2.2.2 User Similarity Calculation, p.17

**Front:**
```
A third similarity variant replaces \(\bar R_i\) in the Pearson formula with \(\bar R_p\). What is \(\bar R_p\) and what bias does this remove?
```
**Back:**
```
\(\bar R_p\) is the <b>average of all ratings for item \(p\)</b>. Subtracting it corrects for <b>item scoring bias</b> (some items are rated systematically higher) instead of user bias: \[\text{sim}(i,j)=\frac{\sum_p (R_{i,p}-\bar R_p)(R_{j,p}-\bar R_p)}{\sqrt{\sum_p (R_{i,p}-\bar R_p)^2}\sqrt{\sum_p (R_{j,p}-\bar R_p)^2}}\] In theory any reasonable vector-similarity definition can be used; improving the definition is one way researchers fix CF's shortcomings.
```
*Why:* Front already contains inline math (`\(\bar R_i\)`, `\(\bar R_p\)`) so the reviewer knows exactly which symbol changed; back shows the full variant and names the bias it removes.

### dlrs-ch02-039 · `qa` — 2.3.3 Eliminating the Scoring Bias, p.25-26

**Front:**
```
Different users use different rating scales and different item categories have different average scores. How does MF <b>eliminate scoring bias</b>?
```
**Back:**
```
Add bias terms: \[\hat r_{ui}=\mu+b_i+b_u+q_i^{\mathsf T}p_u\] \(\mu\) = global bias constant; \(b_i\) = item bias (e.g. mean of all ratings item \(i\) received); \(b_u\) = user bias (e.g. mean of all ratings user \(u\) gave). The latent vectors then reflect users' &ldquo;true&rdquo; attitude differences rather than scale differences, avoiding biased recommendations.
```
*Why:* Situation first (different scales, different category averages), then the bias-term formula, then each new symbol with a concrete example (mean of item's ratings). This is the *why* form of a formula card.


## Pattern C — the same formula in two neighbouring cards (fine: different ideas)

### dlrs-ch02-011 · `qa` — 2.2.2 User Similarity Calculation, p.16-17

**Front:**
```
How does the <b>Pearson correlation coefficient</b> improve on cosine similarity for user similarity, and what is its formula?
```
**Back:**
```
It <b>reduces user rating bias</b> by correcting each rating with that user's average score: \[\text{sim}(i,j)=\frac{\sum_{p\in P}(R_{i,p}-\bar R_i)(R_{j,p}-\bar R_j)}{\sqrt{\sum_{p\in P}(R_{i,p}-\bar R_i)^2}\sqrt{\sum_{p\in P}(R_{j,p}-\bar R_j)^2}}\] where \(R_{i,p}\) is user \(i\)'s rating of item \(p\), \(\bar R_i\) the user's mean rating and \(P\) the item set.
```
*Why:* Pearson: the *improvement over cosine* is the idea, the formula is evidence. Note the long fraction is display math; the symbol definitions after it are inline.

### dlrs-ch02-040 · `qa` — 2.3.3 Eliminating the Scoring Bias, p.26

**Front:**
```
How does the MF objective change once user and item <b>bias terms</b> are added?
```
**Back:**
```
\[\min_{q^*,p^*,b^*}\sum_{(u,i)\in K}\left(r_{ui}-\mu-b_u-b_i-p_u^{\mathsf T}q_i\right)^2+\lambda\left(\lVert p_u\rVert^2+\lVert q_i\rVert^2+b_u^2+b_i^2\right)\] The biases are regularized too, and new gradient formulas are obtained by differentiating this objective.
```
*Why:* Objective with biases: one card for the objective, the previous card for the estimate — one idea each, both point to the same section.


## Pattern D — formula + diagram on one card (picture for intuition, MathJax for precision)

### dlrs-ch05-053 · `qa` — 5.4.3.3 Mixture-of-Experts, p.167

**Front:**
```
Write the <b>Mixture-of-Experts</b> formulation and explain soft parameter sharing.
```
**Back:**
```
<svg viewBox="0 0 560 200" width="100%" style="max-width:560px;font-family:sans-serif;font-size:12px"><defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="currentColor"/></marker></defs><text x="90" y="15" text-anchor="middle" fill="currentColor" font-weight="bold">(a) Shared-bottom</text><rect x="30" y="140" width="120" height="30" rx="5" fill="#9e9e9e" fill-opacity="0.3" stroke="currentColor"/><text x="90.0" y="159.0" text-anchor="middle" fill="currentColor">shared f(x)</text><line x1="90" y1="140" x2="50" y2="95" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="20" y="60" width="60" height="34" rx="5" fill="#42a5f5" fill-opacity="0.35" stroke="currentColor"/><text x="50.0" y="81.0" text-anchor="middle" fill="currentColor" font-size="11px">tower h&#8321;</text><line x1="90" y1="140" x2="120" y2="95" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="90" y="60" width="60" height="34" rx="5" fill="#42a5f5" fill-opacity="0.35" stroke="currentColor"/><text x="120.0" y="81.0" text-anchor="middle" fill="currentColor" font-size="11px">tower h&#8322;</text><text x="280" y="15" text-anchor="middle" fill="currentColor" font-weight="bold">(b) One-gate MoE</text><rect x="215" y="140" width="40" height="30" rx="5" fill="#9e9e9e" fill-opacity="0.3" stroke="currentColor"/><text x="235.0" y="159.0" text-anchor="middle" fill="currentColor" font-size="11px">E1</text><line x1="235" y1="140" x2="280" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="260" y="140" width="40" height="30" rx="5" fill="#9e9e9e" fill-opacity="0.3" stroke="currentColor"/><text x="280.0" y="159.0" text-anchor="middle" fill="currentColor" font-size="11px">E2</text><line x1="280" y1="140" x2="280" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="305" y="140" width="40" height="30" rx="5" fill="#9e9e9e" fill-opacity="0.3" stroke="currentColor"/><text x="325.0" y="159.0" text-anchor="middle" fill="currentColor" font-size="11px">E3</text><line x1="325" y1="140" x2="280" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="345" y="140" width="40" height="30" rx="5" fill="#ffb300" fill-opacity="0.5" stroke="currentColor"/><text x="365.0" y="159.0" text-anchor="middle" fill="currentColor" font-size="11px">gate</text><line x1="365" y1="140" x2="290" y2="100" stroke="#ffb300" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#ar)"/><line x1="280" y1="95" x2="250" y2="70" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="230" y="40" width="40" height="30" rx="5" fill="#42a5f5" fill-opacity="0.35" stroke="currentColor"/><text x="250.0" y="59.0" text-anchor="middle" fill="currentColor" font-size="11px">h&#8321;</text><line x1="280" y1="95" x2="310" y2="70" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="290" y="40" width="40" height="30" rx="5" fill="#42a5f5" fill-opacity="0.35" stroke="currentColor"/><text x="310.0" y="59.0" text-anchor="middle" fill="currentColor" font-size="11px">h&#8322;</text><text x="470" y="15" text-anchor="middle" fill="currentColor" font-weight="bold">(c) MMoE</text><rect x="405" y="140" width="40" height="30" rx="5" fill="#9e9e9e" fill-opacity="0.3" stroke="currentColor"/><text x="425.0" y="159.0" text-anchor="middle" fill="currentColor" font-size="11px">E1</text><line x1="425" y1="140" x2="445" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><line x1="425" y1="140" x2="495" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="450" y="140" width="40" height="30" rx="5" fill="#9e9e9e" fill-opacity="0.3" stroke="currentColor"/><text x="470.0" y="159.0" text-anchor="middle" fill="currentColor" font-size="11px">E2</text><line x1="470" y1="140" x2="445" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><line x1="470" y1="140" x2="495" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="495" y="140" width="40" height="30" rx="5" fill="#9e9e9e" fill-opacity="0.3" stroke="currentColor"/><text x="515.0" y="159.0" text-anchor="middle" fill="currentColor" font-size="11px">E3</text><line x1="515" y1="140" x2="445" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><line x1="515" y1="140" x2="495" y2="100" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="400" y="175" width="45" height="20" rx="5" fill="#ffb300" fill-opacity="0.5" stroke="currentColor"/><text x="422.5" y="189.0" text-anchor="middle" fill="currentColor" font-size="10px">gate&#8321;</text><rect x="495" y="175" width="45" height="20" rx="5" fill="#ffb300" fill-opacity="0.5" stroke="currentColor"/><text x="517.5" y="189.0" text-anchor="middle" fill="currentColor" font-size="10px">gate&#8322;</text><line x1="440" y1="100" x2="440" y2="70" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><line x1="500" y1="100" x2="500" y2="70" stroke="currentColor" stroke-width="1.5" marker-end="url(#ar)"/><rect x="420" y="40" width="40" height="30" rx="5" fill="#42a5f5" fill-opacity="0.35" stroke="currentColor"/><text x="440.0" y="59.0" text-anchor="middle" fill="currentColor" font-size="11px">h&#8321;</text><rect x="480" y="40" width="40" height="30" rx="5" fill="#42a5f5" fill-opacity="0.35" stroke="currentColor"/><text x="500.0" y="59.0" text-anchor="middle" fill="currentColor" font-size="11px">h&#8322;</text></svg> \[y_k=h_k(f^k(x)),\qquad f^k(x)=\sum_{i=1}^{n}g(x)_i\,f_i(x),\qquad g(x)=\text{Softmax}(W_g x)\] \(n\) expert feed-forward networks \(f_i\) replace the shared bottom; a <b>gating network</b> \(g\) outputs a distribution over experts and the weighted sum is fed to each tower. MoE is like an ensemble of independent models &mdash; <b>soft</b> sharing for less correlated tasks.
```
*Why:* The SVG (see svg-examples.md) shows Shared-bottom / MoE / MMoE; the MathJax block right after it gives the exact MoE formulation. The formula is *outside* the SVG. `\qquad` separates the three parts of one definition on one line; if it wrapped badly on a phone, split into three `\[ \]`.


## Pattern E — cloze with math inside

### dlrs-ch05-015 · `cloze` — 5.1.3.1 Continuous Features, p.149-150

**Front:**
```
Processing <b>continuous features</b> (age, play time, historical CTR): (1) {{c1::normalization}} to [0,1] or zero-mean/unit-variance; (2) {{c2::discretization}} into quantile buckets to prevent overfitting from uneven distributions; (3) adding {{c3::nonlinear function transforms}} such as \(x^a\), \(\log_a x\), \(\log\frac{x}{1-x}\) alongside the raw feature.
```
**Back:**
```
(cloze — no back)
```
*Why:* Math appears only in the non-cloze part here. If you cloze a term that contains braces, e.g. `{{c1::\sigma}}`, make sure no `}}` occurs before the closer: write `_{\text{ESPN}} }` with a space. `scripts/lint_cards.py` flags the early-close case.


## Anti-patterns seen in this deck (fix when touching those cards)

- `dlrs-ch05-090` — a 120-character inline `\( \)` formula in the middle of a sentence: unreadable on a phone. Make it a `\[ \]` block or split the card by loop step.
- `dlrs-ch05-086` — `>` and `<` inside formulas. `>` is harmless, but `<` followed by a letter (`x<y`) starts an HTML tag and eats the rest of the field. Use `\lt`, `\gt`, `\le`, `\ge`.
- A formula written inside SVG `<text>` never renders (MathJax does not enter SVG). Put it under the SVG or use unicode (σ, Σ, ·, ×, ₁).
