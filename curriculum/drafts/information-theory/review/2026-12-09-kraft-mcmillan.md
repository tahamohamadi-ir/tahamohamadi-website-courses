# Continuation / Information Theory — chapter 05 lesson 02
Date: 2026-12-09
Base lesson commit: 21efe28a75e0a1ced7c81b02983059dc616f84bc; branch: author/information-theory-source-coding-01; PR #48.
Lesson: prefix-codes-and-kraft-mcmillan; 55 min; FA/EN; 7 steps per language, 7 quizzes, 6 cards, one original tree diagram, variable-length Kraft-sum activity, external standard-library Python lab.
Source register:
- Stanford EE274 Data Compression, section 1.3, Kraft Inequality & converse and Prefix-tree construction correctness: https://stanforddatacompressionclass.github.io/notes/lossless_iid/kraft_ineq_and_optimality.html — HTML text inspected, 2026-12-09.
- Stanford EE376A/STATS376A, Tsachy Weissman, lecture 6, 2018-01-25, section 2, printed p. 2: https://web.stanford.edu/class/ee376a/files/lecture_6.pdf — extracted text inspected; page screenshot attempted but inaccessible. No image reproduced.
- MIT 6.441 §6.2 further reading, not full-text inspected this session. D-ary extension and examples independently derived.
Self-review: finite nonempty alphabet, positive lengths, tree counting, converse via greedy allocation, McMillan n-th-root argument, feasibility vs actual assignment, binary and ternary examples checked analytically. No probabilities needed for inequality. Quiz answer types and ranges, JSON fence parsing, 7 FA/EN steps, box order and all fence/card IDs checked programmatically before commit.
Coverage: chapter 05 has two authored draft lessons; earlier chapters 1–4 remain unreconciled; no promotion into courses/. Native renderer, repository-wide validation/build, independent review, CI, CMS dry run and publication pending. External Python lab is not native CMS integration.
Next: shannon-coding-and-entropy-bound — lengths ceil(-log2 p), lower bound from KL/Kraft, positive-probability support, degenerate source and block coding; distinguish Huffman optimality.
No operational settings changed.

## Observed lab runtime
Python 3 execution succeeded for the exact Git blob c6734591646573c3ca0a4a96e5cf3322306bb261 (matched via git hash-object). Five explicit construction cases, ambiguous code counterexample, six invalid input cases, and 680 exhaustive small length cases (D=2,3; 1–4 lengths; length 1–4) passed. This checks implementation, not a substitute for proof.
