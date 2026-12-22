# Use of AI systems

This paper was produced with substantial participation of three AI systems, at the request and under the
direction of the author. None of them is listed as an author.

## Gemini (Google)

- Proposed the central argument of Theorem 2 in version 2.0.0: use the equality conditions that an optimal
  strategy of the stronger player must satisfy against the weaker player's exact optimal strategy. This
  settles Conjecture 1 of version 1.0.0 and extends the result to the boundary of Ω.

## ChatGPT (OpenAI)

- Version 2.0.0: independently rebuilt and checked Gemini's argument; proposed the solution at nb = 1 for
  unequal values, with value 1/H and finite-support strategies; reviewed a complete draft of the paper,
  rederived Proposition 4 and Remark 1, and reran the package.
- Version 1.0.0: contributed the mean-preserving approximation and the per-realization budget compensation
  used for the joint distributions, the example n = 3, b = 11/20, the use of majorization, and the
  uniform-perturbation route to Lemma A.7; reviewed the intermediate results and two complete drafts.

## Claude (Anthropic)

- Version 1.0.0: identified the research question in a literature search, generalized and wrote out the
  proofs, wrote the code and drafted the paper.
- Version 2.0.0: rebuilt the proof of Theorem 2 from the lemmas and tested it at the boundary cases;
  extended the solution at nb = 1 to the budgets above it (Theorem 3 for b up to 2/(2n−1), Proposition 4,
  Corollary 5); added Remark 1 on other tie rules; revised the region results and the comparative statics;
  checked the literature; wrote the code, figures and text of this version. The equal-value case of
  Proposition 4 has the step structure of Roberson (2006, Theorem 5); the extension is to unequal values and
  to the left endpoints of the steps under split ties.

All three systems contributed to the mathematics. Their checks of one another's work are technical checks,
not independent peer review.

## The author

Dawei Liu initiated and directed the project, decided at each stage how to proceed, including the decision
to keep Proposition 4 and Remark 1, and takes responsibility for its content.

## Status

The paper has not been peer reviewed. The verification scripts check finitely many points; the results
rest on the proofs.
