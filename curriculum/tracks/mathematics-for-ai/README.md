# Mathematics for AI / ریاضیات برای هوش مصنوعی

Canonical course order: [learning path](../../learning-paths/mathematics-for-ai.json). [Track metadata](track.json). A cross-course index, not a duplicate course or a claim of publication.

## Prerequisite-complete route / ترتیب مطالعه

| Stage | Course slug | Catalog prerequisite | Authoring state at base f8dba1a |
|---|---|---|---|
| 1 | mathematical-prerequisites | None (diagnostic entry recommended) | Chapters 1–6 drafted (release gates pending) |
| 2 | discrete-mathematics | None (diagnostic entry recommended) | authored |
| 3 | elementary-linear-algebra | None (diagnostic entry recommended) | authored |
| 4 | calculus | None (diagnostic entry recommended) | authored |
| 5 | statistics-and-probability | None (diagnostic entry recommended) | authored |
| 6 | numerical-methods | elementary-linear-algebra, calculus | chapters 1–7 drafted; independent review pending |
| 7 | mathematical-optimization | elementary-linear-algebra, calculus | planned |
| 8 | information-theory | statistics-and-probability | planned |
| 9 | stochastic-processes | statistics-and-probability, elementary-linear-algebra | planned |
| 10 | spatial-geometry-and-transformations | elementary-linear-algebra | planned |

Discrete Mathematics is already in main and catalog (67 authored lessons at prior audit), so the obsolete pending-PR entry is removed; public release is still a separate check. Numerical methods is placed before optimization for practical numerical literacy; the catalog does not impose that additional dependency. The four authored core courses retain their IDs and catalog prerequisites. Geometry is a specialization, not a prerequisite for all AI learners. A learner with verified algebra skills can skip the bridge; this ordered path is not a mandatory prerequisite graph for every independent course.

## Coverage and ownership

| Foundation area | Existing lesson-level starting points | Remaining work / owner |
|---|---|---|
| Algebra and notation | mathematical-prerequisites/ch1–ch6 (38 draft lessons); elementary-linear-algebra/number-fields | Full bridge QA and release gates; avoid duplicate advanced teaching |
| Discrete foundations | discrete-mathematics/propositions-and-connectives, ordinary-induction, graph-models, asymptotic-notation | Verify public release and scientific review |
| Linear algebra and analytic geometry | elementary-linear-algebra/bases-coordinates-dimension, eigenvalues-eigenvectors, singular-value-decomposition, principal-component-analysis | Audit geometric prerequisites and interactive gaps |
| Calculus and matrix calculus | calculus/gradient-directional-derivative, jacobian-and-linearization, hessian-and-second-order, gradient-descent-and-backprop; elementary-linear-algebra/ai-jacobians-backprop | Matrix derivative conventions, shape-aware exercises and chain rule coverage audit; calculus owns extensions |
| Probability and inference | statistics-and-probability/joint-and-marginal, bayes-rule, likelihood, moments-and-sufficiency | Audit inference and continuous probability; reuse for entropy and processes |
| Numerical computation | elementary-linear-algebra/pivoting-and-iterative-solvers; calculus/numerical-integration | Numerical methods draft after bridge; explicit conditioning, rounding, stability |
| Optimization | calculus/lagrange-multipliers, gradient-descent-and-backprop; elementary-linear-algebra/simplex-slack-dual | Separate planned optimization course: objectives, convexity, convergence, KKT, stochastic methods |
| Information and stochastic models | statistics-and-probability/expectation; elementary-linear-algebra/stochastic-matrices-and-markov | Author entropy, KL, mutual information, Markov processes, HMM and MDP under their own courses |
| Spatial specialization | elementary-linear-algebra/transition-and-affine-transformations | Frames, rotations, SO(3), SE(3), calibration |

Existing lesson pointers were verified in the prior inventory on main 85f1d5d; source-level audit remains open. Compare to [Mathematics for Machine Learning](https://mml-book.github.io/) Part I TOC (directly inspected 2026-12-07); this is a topic-level mapping, not a claim of full book coverage. The user-supplied roadmap PDF was referenced historically; it was not re-read here. Additional numerical/discrete/information/stochastic/robotics areas are editorial extensions.

## Delivery sequence

1. [Mathematical prerequisites draft](../../drafts/mathematical-prerequisites/README.md): 38 lessons in all six chapters; diagnostic, exam, rubric and capstone authored. Next: full-draft QA and release gates.
2. Audit existing four math courses against lesson-level requirements, repair actual gaps without renaming slugs.
3. Author numerical methods (floating point and error first) and optimization (objectives and constraints first). Both require linear algebra and calculus. Python is optional for understanding proofs; executable labs may require Python.
4. Author information theory (information and discrete entropy first), stochastic processes (processes and finite-dimensional distributions first), then spatial geometry (coordinates and frames first); verify sources before each batch.
5. Promote complete reviewed drafts only through approved release gates; verify both public locales. Frontend path UI is a separate task, not created by this JSON.

No operational settings, CMS data, catalog status or published course source modified in this batch.


## Numerical methods continuation
Six original bilingual lessons in chapter 1; [draft](../../drafts/numerical-methods/README.md). Bridge [structural audit](../../drafts/mathematical-prerequisites/review/FULL-DRAFT-STRUCTURAL-AUDIT.md) complete at parent, release gates open. Next chapter 2 problem-conditioning-and-sensitivity.

Numerical Methods ch2 authored: six lessons (12 cumulative); next ch3 linear-systems-elimination-and-lu.

Numerical Methods ch3 authored: eight lessons (20 cumulative); next ch4 root-finding-brackets-and-bisection.

Numerical Methods ch4 authored: eight lessons (28 cumulative); next ch5 interpolation-nodes-and-lagrange-polynomials.

Numerical Methods ch5 authored: eight lessons (36 cumulative); next ch6 initial-value-problems-and-one-step-methods.

Numerical Methods ch6 authored: eight lessons (44 cumulative); next ch7 stable-softmax-and-logsumexp.

Numerical Methods all seven chapters authored (53 lessons); structural audit and final assessment registered. Next planned authoring: Mathematical Optimization ch1; no promotion yet.

Mathematical Optimization ch1 authored: [draft](../../drafts/mathematical-optimization/README.md), seven bilingual lessons. Next ch2 convex-sets-and-convex-combinations. Prior drafts' release gates remain open.

Mathematical Optimization ch2 authored: eight lessons (15 cumulative). Next ch3 gradient-descent-and-descent-lemma. Draft release gates remain open.

Mathematical Optimization ch3 authored: eight lessons (23 cumulative). Next ch4 equality-constraints-and-lagrange-multipliers. Prior release gates remain open.

Chapter 3 acceleration supplement added after existing ch3 commit: 24 cumulative optimization lessons. Next remains equality-constraints-and-lagrange-multipliers.

Mathematical Optimization ch4 authored: nine lessons (33 cumulative). Next ch5 stochastic-gradient-and-minibatch-estimation. Draft release gates remain open.

Mathematical Optimization ch5 authored: ten lessons (43 cumulative). Next ch6 empirical-risk-minimization-and-regularization. Draft release gates remain open.

Mathematical Optimization ch6 authored: nine lessons, 52 cumulative across all six chapters. Structural audit recorded. Next planned course Information Theory. All release gates remain open.

Information Theory ch1 authored: six bilingual lessons, 325 minutes. Next ch2 joint-distributions-and-joint-entropy. Draft release gates open.

Information Theory ch2 authored: seven lessons, 375 min (13 cumulative). Next ch3 cross-entropy-and-model-mismatch. Draft release gates open.

Information Theory ch3 authored: eight lessons, 455 min (21 cumulative). Next ch4 mutual-information-and-equivalent-identities. Draft release gates open.

Information Theory ch4 authored: eight lessons, 465 min (29 cumulative). Next ch5 source-codes-and-unique-decodability. Draft release gates open.
