# Statistics and probability / آمار و احتمال

The 93 bilingual lessons span seven core chapters, eight supplements and three software labs, with 332 quizzes, 279 review cards, 40 plots, 26 charts and 224 glossary entries. The descriptive lab pairs a synthetic worked example with a field exercise using 20 observations collected by the reader.

See the [editorial review record](review/AUDIT-02.md) and [release checklist](RELEASE-CHECKLIST.md). Run `python scripts/lmdkit.py check courses/statistics-and-probability` to validate the source.

## Section-level source map

| Lesson | Reference |
|---|---|
| Statistics, data science and ML | [OpenStax §1.1](https://openstax.org/books/introductory-statistics-2e/pages/1-1-definitions-of-statistics-probability-and-key-terms), [Berkeley Stat 210A](https://www.stat.berkeley.edu/~wfithian/courses/stat210a/introduction.html), [Google ML](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) |
| Population and sample | OpenStax §1.1 |
| Variables | [§1.2](https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling), [§1.3](https://openstax.org/books/introductory-statistics-2e/pages/1-3-frequency-frequency-tables-and-levels-of-measurement) |
| Sampling and bias | §1.2 (unequal inclusion probabilities qualified in original explanation) |
| Tables and graphs | §1.3, [§2.1](https://openstax.org/books/introductory-statistics-2e/pages/2-1-stem-and-leaf-graphs-stemplots-line-graphs-and-bar-graphs), [§2.2](https://openstax.org/books/introductory-statistics-2e/pages/2-2-histograms-frequency-polygons-and-time-series-graphs) |
| Center | [§2.5](https://openstax.org/books/introductory-statistics-2e/pages/2-5-measures-of-the-center-of-the-data) |
| Spread and quartiles | [§2.3](https://openstax.org/books/introductory-statistics-2e/pages/2-3-measures-of-the-location-of-the-data), [§2.7](https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data) |
| 20-observation lab | Original synthetic dataset applying chapters 1–2 |

Quartiles explicitly use the median-of-halves convention; do not assume all software quantile methods agree. This is not an official university syllabus.

## Lab acceptance

Report data provenance and units; counts [2,11,6,1]; mean 13.5; median 13; mode 12; Q1=11, Q3=15.5, IQR=4.5; sample variance 255/19; SD about 3.6635. No population inference from the synthetic records. Use a standard-library verification, and explain an independent exercise without relying on the plot. A live-site check has not yet been performed.

## Chapter 2 — Probability and Bayes

Six original lessons: [LMD chapter](chapters/02-probability-and-bayes.lmd). References: [OpenStax Chapter 3](https://openstax.org/books/introductory-statistics-2e/pages/3-introduction) and [MIT 18.05 Spring 2022 readings 1b, 2 and 3](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/readings/). Map: sample space → OpenStax §§3.1, 3.3 / MIT readings 1b–2; counting → MIT reading 1b; conditional probability → OpenStax §§3.1, 3.3–3.4 / MIT reading 3; independence → OpenStax §3.2 / MIT reading 3; total probability and Bayes → MIT reading 3. References verified at course reading index / section heading level; examples independently authored. No calculus is needed in this finite-event chapter. Numeric answer keys checked independently with exact rational arithmetic and combinatorics. In the Bayes example, expected counts are model expectations, not real measurements. Full CMS and widget render checks are pending because the course is not registered or synced.

## Chapter 3 — Random variables and distributions

Seven original [LMD lessons](chapters/03-random-variables.lmd). Source map: [OpenStax chapter 4](https://openstax.org/books/introductory-statistics-2e/pages/4-introduction) (§4.1 discrete law, §4.3 binomial, §4.6 Poisson), chapters 5–6 (uniform and normal); [MIT 18.05 reading index](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/readings/) readings 4a and 5b (discrete and continuous random variables). Checked publicly indexed section titles and reading index; original derivations and examples, not reproduced exercises. PMF is reserved for discrete probability and PDF for continuous density. Three bar charts show actual discrete values rather than interpolated probabilities; four plot widgets explore continuous parameters or densities. Normal CDF calculations use Python standard-library NormalDist in regression tests. General integration is marked as a calculus extension; geometric and hypergeometric are previews, not full coverage. Review of live rendering and independent subject-matter sign-off remain pending.

## Chapter 4 — Expectation and covariance

Six original [LMD lessons](chapters/04-expectation-and-covariance.lmd). References for editorial checking: [OpenStax §4.2](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation), [chapter 7](https://openstax.org/books/introductory-statistics-2e/pages/7-introduction), chapter 12 (correlation), and [MIT 18.05 reading index](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/readings/) for joint laws, covariance, LLN and CLT. These are reference pointers; fresh section-level external verification and independent scientific review remain pending. Examples and derivations independently authored. Finite-variance WLLN is justified by Chebyshev, classical iid CLT is stated rather than proved; there is no universal sample-size threshold. Distinguish population SD from sampling SE, zero covariance from independence, and finite-population variance denominator conventions. Numeric examples are checked by standard-library rational arithmetic and exhaustive enumeration of all simple random pairs from a finite population. Four plot widgets and two joint/mass charts; live rendering not yet verified.

## Chapter 5 — Estimation and confidence intervals

Six original [LMD lessons](chapters/05-estimation-and-confidence-intervals.lmd). Public section pages and reading indexes checked: [Penn State STAT 415 Lesson 2](https://online.stat.psu.edu/stat415/Lesson02) for point estimation, bias and MSE; [MIT 18.05 Reading 10b](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class10-prep-b_pdf/) for MLE; [OpenStax chapter 8](https://openstax.org/books/introductory-statistics-2e/pages/8-introduction) and [§8.2](https://openstax.org/books/introductory-statistics-2e/pages/8-2-a-single-population-mean-using-the-student-t-distribution) for t intervals; [NIST Wilson interval](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) for proportion intervals; [MIT Reading 24](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class24-prep_pdf/) and [Penn State STAT 500 §11.1](https://online.stat.psu.edu/stat500/Lesson11) for bootstrap. Reference indexes/HTML sections, not a complete textbook or independent peer review. Original examples emphasize repeated-sampling coverage, MLE boundary cases, bias/MSE versus consistency, Wilson versus Wald, and exact enumeration versus Monte Carlo bootstrap. Derivative proof marked calculus extension. Python 3 standard-library reproducible lab uses synthetic Chapter 1 values and fixed seed, not empirical inference. Numeric examples checked by regression tests; actual website rendering and independent scientific review still pending.

## Chapter 6 — Hypothesis tests and effect sizes

Seven original [LMD lessons](chapters/06-hypothesis-testing.lmd). References checked through publicly available pages and indexed descriptions: [OpenStax chapter 9](https://openstax.org/books/introductory-statistics-2e/pages/9-introduction) and [chapter 10](https://openstax.org/books/introductory-statistics-2e/pages/10-introduction); [Penn State STAT 415 Lesson 9](https://online.stat.psu.edu/stat415/Lesson09) and [Lesson 10](https://online.stat.psu.edu/stat415/Lesson10) for nulls, errors and power; [ASA 2016](https://doi.org/10.1080/00031305.2016.1154108) for interpretation and reporting of p-values; [NIST two-sample t-test](https://itl.nist.gov/div898/handbook/eda/section3/eda353.htm) for Welch; [Lakens 2013](https://doi.org/10.3389/fpsyg.2013.00863) for effect sizes; [R p.adjust](https://search.r-project.org/R/refmans/stats/help/p.adjust.html) for multiplicity; [SciPy permutation test](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html) and [paired-test caution](https://pmc.ncbi.nlm.nih.gov/articles/PMC10275333/) for exchangeability and assumptions. Original examples emphasize exact binomial tails, one-sided known-variance power, paired vs independent designs, Welch, effect size, Holm and Bonferroni, and appropriate reporting. Three plots and four charts; all examples synthetic. Standard-library sign-test lab and regression tests verify arithmetic. No claim of independent peer review or actual visual rendering. Chapter 7 is now drafted.

## Chapter 7 — Regression and modeling

Six original [LMD lessons](chapters/07-regression-and-modeling.lmd). References: [OpenStax Ch. 12](https://openstax.org/books/introductory-statistics-2e/pages/12-introduction), [§12.3 regression](https://openstax.org/books/introductory-statistics-2e/pages/12-3-the-regression-equation), [§12.4 model assumptions](https://openstax.org/books/introductory-statistics-2e/pages/12-4-testing-the-significance-of-the-correlation-coefficient), [Penn State STAT 501 Lesson 4](https://online.stat.psu.edu/stat501/Lesson04), [Lesson 11](https://online.stat.psu.edu/stat501/Lesson11), [NIST regression diagnostics](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/regrdiag.htm), [scikit-learn leakage guidance](https://scikit-learn.org/stable/common_pitfalls). Public HTML and section descriptions checked; other STAT 501 lesson pointers need exact section verification in final audit. Three plots and three charts. Independent synthetic training/test data; report limits, do not treat as empirical evidence. See [capstone rubric](labs/README.md), [CSV](labs/regression-synthetic.csv), [standalone Python](labs/regression_capstone.py). The chapter introduces simple regression, not full multiple regression, ANOVA, or a full statistical software course.

## Internal editorial review and assessment supplements

[Audit 01](review/AUDIT-01.md), [Audit 02](review/AUDIT-02.md), [lesson-level source inventory](review/SOURCE-MAP.md), [assessment pack](assessments/README.md), [formula sheet FA](review/FORMULAS.fa.md) / [EN](review/FORMULAS.en.md). The 77 assessment items are standalone practice alongside the 244 in-lesson quizzes. Both language versions provide separate questions and worked keys.

## Chapter 8 — Applied inference supplement

Six bilingual [LMD lessons](chapters/08-supplement-applied-inference.lmd), original synthetic examples, 24 quiz blocks and 18 review cards per locale, six charts, 17 new glossary terms. Explicit prerequisites link to unchanged core lessons. The core capstone and original 50-item assessment pack retain their scope; the supplement has a separate computational lab and self-check. Sources: [SciPy goodness of fit](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chisquare.html), [Penn State categorical tests](https://online.stat.psu.edu/stat500/Lesson08), [NIST ANOVA](https://www.itl.nist.gov/div898/handbook/ppc/section2/ppc231.htm), [SciPy rank tests](https://docs.scipy.org/doc/scipy/reference/stats.html), [Penn State multiple regression](https://online.stat.psu.edu/stat501/Lesson05), [multicollinearity](https://online.stat.psu.edu/stat501/Lesson12), [NIST experimental design](https://itl.nist.gov/div898/handbook/pri/section3/pri3.htm). Public reference pages and indexed descriptions checked; not exhaustive external peer review. [Lab](labs/applied-inference.md). No promotion to courses/ or CMS publication.

## Chapter 9 — Distributions and extended models

Five original bilingual [lessons](chapters/09-supplement-probability-models.lmd) with 20 quiz blocks, 15 review cards per locale, three plots and two charts. References: [STAT 414 discrete](https://online.stat.psu.edu/stat414/Lesson07), [geometric](https://online.stat.psu.edu/stat414/Lesson11), [NIST exponential](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3667.htm), [gamma](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366b.htm), [chi-square](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3666.htm), [beta](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366h.htm), [STAT 415 Bayesian methods](https://online.stat.psu.edu/stat415/), [STAT 504 binary logistic](https://online.stat.psu.edu/stat504/Lesson06), [STAT 502 factorial ANOVA](https://online.stat.psu.edu/stat502/Lesson05). HTML sections and indexed descriptions checked; independent review and full claim audit pending. Examples are synthetic. [Software lab](labs/probability_models.py) and [supplemental assessments](assessments/README.md) are available.

## Chapter 10 — Longitudinal data and missingness

Four bilingual [lessons](chapters/10-supplement-longitudinal-and-missing.lmd), 16 quiz blocks, 12 cards per locale, one plot and three charts. [Repeated-measures guidance](https://www.jci.org/articles/view/171058), [sphericity review](https://pubmed.ncbi.nlm.nih.gov/28726257/), [statsmodels mixed models](https://www.statsmodels.org/stable/mixed_linear.html), [Columbia missing data](https://www.publichealth.columbia.edu/research/population-health-methods/missing-data-and-multiple-imputation), [MI tutorial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8499698/). Reference pages checked; no independent peer review. Focus on assumptions, unit dependence, random intercept covariance, MAR/MNAR and scalar pooling. [Lab](labs/longitudinal-missing.md) demonstrates exact arithmetic, not fitted mixed models or performed MI. Supplemental assessment pack covers chapters 8–10. All examples synthetic.

## Cross-software laboratory

The [software lab guide](labs/software/README.md) provides shared Python, R and SPSS examples with reference answers, plus synthetic mixed-model and outcome-imputation labs in Python. Dedicated CI verifies Python and R execution. Licensed SPSS execution remains pending.


## Chapters 11–13 — Mathematical inference and engineering statistics

| Chapter | Main topics |
| --- | --- |
| [11. Mathematical statistical inference](chapters/11-mathematical-inference.lmd) | Moments, sufficiency, Fisher information and the Cramér–Rao bound, Neyman–Pearson and likelihood-ratio tests, delta method and Wald inference |
| [12. Engineering statistics](chapters/12-engineering-statistics.lmd) | Measurement systems, continuous and attribute control charts, capability, fractional factorial designs, Weibull and censoring |
| [13. Inference for engineering decisions](chapters/13-inference-for-engineering-decisions.lmd) | Variance inference, TOST, tolerance limits and an integrated furnace case study |

Start Chapter 11 after estimation and testing. Basic differentiation and first-order Taylor expansion are used there. Chapter 12 draws on distributions, inference and experimental design. Chapter 13 uses selected lessons from Chapter 12. The examples use synthetic data, with worked calculations and answer feedback in both languages.

References for Chapters 11 and 13 include [STAT 415](https://online.stat.psu.edu/stat415/), its [Neyman–Pearson lesson](https://online.stat.psu.edu/stat415/lesson/26/26.1), [NIST on variance inference](https://itl.nist.gov/div898/handbook/eda/section3/eda358.htm), [NIST on tolerance limits](https://itl.nist.gov/div898/handbook/prc/section2/prc264.htm) and [Lakens et al. on equivalence](https://doi.org/10.1177/2515245918770963). Chapter 12 follows the topical coverage of the [NIST engineering handbook](https://www.itl.nist.gov/div898/handbook/), including [individuals charts](https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm), [proportions charts](https://itl.nist.gov/div898/handbook/pmc/section3/pmc332.htm), [process capability](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm), [fractional factorial designs](https://itl.nist.gov/div898/handbook/pri/section3/pri334.htm) and [Weibull reliability](https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm).


## Chapters 14–15 — Cognitive research and measurement

| Chapter | Main topics |
| --- | --- |
| [14. Cognitive research analysis](chapters/14-cognitive-research-and-statistical-output.lmd) | Test selection by design, rank and binary associations, partial and semipartial correlation, McNemar and multiway tables |
| [15. Multivariate methods and measurement reliability](chapters/15-multivariate-methods-and-measurement.lmd) | Repeated and mixed factorial contrasts, ANCOVA, MANOVA and MANCOVA, exploratory factor analysis versus PCA, alpha and omega |

Use Chapter 14 after the hypothesis testing and association chapters. Read Chapter 15 after factorial ANOVA and repeated measures. The [source coverage review](review/COGNITIVE-STATISTICS-COVERAGE.md) maps the additions to the supplied references.


## Chapters 16–18 — Software laboratories

Choose a tool after studying the statistical method. Each chapter depends only on the relevant theory and its own earlier practical lessons. The [software guide](labs/software/README.md) provides the scripts, data and reference values.

| Chapter | Tool | Practical work |
| --- | --- | --- |
| [16](chapters/16-spss-laboratory.lmd) | SPSS | Data entry and descriptives, reading independent and paired t output, crosstabs, ANOVA and regression |
| [17](chapters/17-python-laboratory.lmd) | Python | NumPy data checks, SciPy inference, statsmodels regression and held-out evaluation |
| [18](chapters/18-r-laboratory.lmd) | Base R | Data checks, t tests and chi-square, ANOVA and regression using model formulas |
